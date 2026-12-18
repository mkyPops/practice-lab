"""
Locust load test for a REST API that simulates realistic user behaviour
(browsing, searching, viewing details, occasional writes) with weighted
tasks, randomized think-time between requests, and custom assertions on
response latency in addition to standard HTTP status checks.

Run with: locust -f locustfile.py --host https://api.example.com
Ramp-up is controlled via CLI flags, e.g.:
  locust -f locustfile.py --host https://api.example.com \
      --users 200 --spawn-rate 10 --run-time 10m
"""

import random

from locust import HttpUser, task, between, events

# Latency budgets (seconds) per endpoint category - used for custom assertions
# beyond plain HTTP status codes.
LATENCY_BUDGETS = {
    "list": 0.5,
    "detail": 0.3,
    "search": 0.8,
    "write": 1.0,
}


def _check_latency(response, budget_key):
    """Mark a response as failed if it exceeds its latency budget, even
    though the HTTP status code itself was a success."""
    budget = LATENCY_BUDGETS[budget_key]
    if response.elapsed.total_seconds() > budget:
        response.failure(
            f"Response time {response.elapsed.total_seconds():.3f}s "
            f"exceeded {budget_key} budget of {budget}s"
        )


class ApiUser(HttpUser):
    # Simulated user "think time" between actions, mimicking real usage.
    wait_time = between(1, 5)

    def on_start(self):
        # Simulate login once per simulated user session.
        resp = self.client.post(
            "/auth/login",
            json={"username": "loadtest", "password": "loadtest123"},
        )
        self.token = resp.json().get("token", "") if resp.ok else ""

    @property
    def headers(self):
        return {"Authorization": f"Bearer {self.token}"} if self.token else {}

    @task(5)
    def browse_product_list(self):
        with self.client.get(
            "/products", headers=self.headers, catch_response=True
        ) as response:
            if response.ok:
                _check_latency(response, "list")

    @task(3)
    def view_product_detail(self):
        product_id = random.randint(1, 1000)
        with self.client.get(
            f"/products/{product_id}",
            headers=self.headers,
            name="/products/[id]",
            catch_response=True,
        ) as response:
            if response.status_code == 404:
                response.success()  # missing product is expected, not a failure
            elif response.ok:
                _check_latency(response, "detail")

    @task(2)
    def search_products(self):
        query = random.choice(["shoes", "laptop", "coffee", "book", "camera"])
        with self.client.get(
            "/products/search",
            params={"q": query},
            headers=self.headers,
            catch_response=True,
        ) as response:
            if response.ok:
                _check_latency(response, "search")

    @task(1)
    def add_item_to_cart(self):
        payload = {"product_id": random.randint(1, 1000), "quantity": 1}
        with self.client.post(
            "/cart/items",
            json=payload,
            headers=self.headers,
            catch_response=True,
        ) as response:
            if response.ok:
                _check_latency(response, "write")
            elif response.status_code == 401:
                response.failure("Unauthorized - session token may have expired")


@events.quitting.add_listener
def _enforce_quality_gate(environment, **kwargs):
    # Fail the whole test run (non-zero exit code) if error rate is too high,
    # useful for CI pipelines gating deployments on load test results.
    stats = environment.runner.stats.total
    if stats.num_requests > 0 and stats.fail_ratio > 0.01:
        environment.process_exit_code = 1
