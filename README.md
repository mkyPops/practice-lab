# practice-lab

A personal, continuously-growing collection of small, working code across languages and domains — algorithms, backend patterns, QA/test-automation helpers, and infrastructure snippets.

## Why this exists

Most of my day-to-day engineering work happens in private client repositories (SQA engineering, freelance contracts), so none of it shows up on a public profile. This repo is where I keep learning in the open: real, working code across languages and topics I use or want to get sharper at.

## How it's generated

New entries are proposed by a small automation I built and maintain — it's part of the portfolio too, not something hidden behind it:

1. `topics/queue.yaml` lists concrete things to build next (e.g. "Go: bounded worker pool").
2. `scripts/generate_and_commit.py` picks the next pending item, asks the Claude API to draft it, writes it to the right folder, and updates the index below.
3. `.github/workflows/practice-generator.yml` runs that script on a schedule via GitHub Actions.
4. Every commit message names exactly what was added. No filler, no repeats — each queue item runs once.

I review new entries as they land and expand the ones worth building on further.

## Index

<!-- AUTO-GENERATED-INDEX-START -->
- [LRU cache implementation](data-structures/python/lru_cache.py) — A fixed-capacity LRU cache using an OrderedDict, with get/put in O(1).
- [bounded worker pool](backend/go/worker_pool.go) — A worker pool with a fixed goroutine count pulling jobs from a channel, with graceful shutdown via context cancellation.
- [debounce and throttle utilities](algorithms/typescript/debounce_throttle.ts) — Generic, typed debounce() and throttle() higher-order functions.
- [DRF nested serializer with validation](backend/python/drf_nested_serializer.py) — A Django REST Framework serializer handling nested writes and field-level validation.
- [Playwright page object for a login flow](qa-automation/typescript/login_page_object.ts) — A Page Object Model class wrapping a login form, using explicit waits and locator best practices.
- [binary search: first and last occurrence](algorithms/cpp/binary_search_variants.cpp) — Lower-bound and upper-bound style binary search over a sorted vector.
- [Redis caching decorator](backend/python/redis_cache_decorator.py) — A decorator that caches function results in Redis with a TTL and a hashed cache key.
- [Postman pre-request auth token script](qa-automation/javascript/postman_pretest_auth.js) — Pre-request script that fetches/refreshes a bearer token and injects it into the outgoing request.
- [generic array-backed stack with dynamic resizing](data-structures/java/BoundedStack.java) — A generic Stack<T> backed by an array that doubles capacity when full and halves it when sparsely used.
- [trie (prefix tree) implementation](data-structures/python/trie.py) — A Trie supporting insert, search, and startsWith prefix lookups.
- [union-find with path compression](data-structures/go/union_find.go) — A Disjoint Set Union structure with path compression and union by rank.
- [binary search tree with in-order traversal](data-structures/typescript/binary_search_tree.ts) — A BST supporting insert, search, and an in-order traversal that returns sorted keys.
- [merge sort implementation](algorithms/cpp/merge_sort.cpp) — A stable merge sort over a vector, with the merge step split out for clarity.
- [generic min-heap](data-structures/java/MinHeap.java) — A generic MinHeap<T extends Comparable<T>> backed by an array, with sift-up/sift-down.
- [graph BFS and DFS traversal](algorithms/python/graph_traversal.py) — Breadth-first and depth-first traversal over a graph represented as an adjacency list.
- [quicksort with median-of-three pivot](algorithms/cpp/quicksort.cpp) — An in-place quicksort using median-of-three pivot selection to avoid worst-case behavior on sorted input.
- [singly linked list](data-structures/typescript/linked_list.ts) — A singly linked list with append, prepend, delete, and reverse operations.
- [memoization utility](algorithms/javascript/memoize.js) — A generic memoize() higher-order function caching results by argument signature.
- [token bucket rate limiter](backend/go/rate_limiter.go) — A rate limiter using the token bucket algorithm, safe for concurrent use.
- [JWT authentication middleware for Django](backend/python/django_jwt_middleware.py) — Middleware that validates a bearer JWT on incoming requests and attaches the user to the request.
- [custom Django management command](backend/python/django_management_command.py) — A management command that accepts arguments and performs a bulk data operation with progress output.
- [Celery task with retry and backoff](backend/python/celery_retry_task.py) — A Celery task that retries transient failures with exponential backoff and a max retry cap.
- [circuit breaker decorator](backend/python/circuit_breaker.py) — A decorator implementing the circuit breaker pattern to stop calling a failing dependency temporarily.
- [HTTP client with exponential backoff](backend/python/backoff_http_client.py) — A requests-based HTTP client wrapper that retries failed calls with exponential backoff and jitter.
- [readiness and liveness health endpoints](backend/go/health_endpoint.go) — An HTTP server exposing /healthz and /readyz endpoints for container orchestration checks.
- [Playwright fixture for authenticated sessions](qa-automation/typescript/playwright_auth_fixture.ts) — A custom Playwright fixture that logs in once and reuses the authenticated browser context across tests.
- [Postman test script validating a JSON schema](qa-automation/javascript/postman_schema_test.js) — A test script that validates a response body against a JSON schema before asserting on fields.
- [test data factory](qa-automation/typescript/test_data_factory.ts) — A typed factory using Faker to generate realistic test fixtures for common QA scenarios.
- [docker-compose validator](backend/go/docker_compose_validator.go) — A tool that parses a docker-compose.yml and checks that required services and ports are declared.
- [bloom filter implementation](data-structures/python/bloom_filter.py) — A space-efficient probabilistic data structure using multiple hash functions to test set membership.
- [semaphore for goroutine concurrency control](backend/go/semaphore.go) — A semaphore primitive using a buffered channel to limit concurrent goroutine execution.
- [typed event emitter](algorithms/typescript/event_emitter.ts) — A generic, strongly-typed EventEmitter supporting on, off, once, and emit with typed payloads.
- [sliding window maximum](algorithms/python/sliding_window.py) — Find the maximum value in every sliding window of size k using a deque for O(n) time complexity.
- [AVL self-balancing binary search tree](data-structures/cpp/avl_tree.cpp) — An AVL tree with insert and search, performing left/right rotations to maintain balance after every insert.
- [thread-safe counter with AtomicLong](backend/java/ThreadSafeCounter.java) — A thread-safe counter using AtomicLong, with increment, decrement, reset, and compare-and-swap operations.
- [consistent hashing ring](backend/python/consistent_hashing.py) — A consistent hashing ring for distributing keys across nodes with minimal remapping when nodes are added or removed.
- [pipeline pattern with channels](backend/go/pipeline_pattern.go) — A multi-stage data processing pipeline using Go channels, where each stage transforms data and passes it downstream.
- [simple observable pattern](algorithms/typescript/observable.ts) — A minimal Observable implementation with subscribe, map, filter, and unsubscribe support.
- [two sum and three sum algorithms](algorithms/python/two_sum_variants.py) — Two Sum using a hash map in O(n), and Three Sum using sorting plus two pointers in O(n2).
- [Dijkstra shortest path algorithm](algorithms/cpp/dijkstra.cpp) — Dijkstra's algorithm using a priority queue over an adjacency list graph representation.
- [practical decorator patterns](backend/python/decorator_patterns.py) — A set of reusable decorators: retry, timer, rate_limit, and singleton, each with real-world usage examples.
- [structured JSON logger](backend/go/json_logger.go) — A lightweight structured logger that writes JSON lines with level, timestamp, message, and arbitrary fields.
- [Playwright API testing client](qa-automation/typescript/playwright_api_client.ts) — A typed wrapper around Playwright's APIRequestContext for REST API testing with built-in response validation helpers.
- [deep clone utility](algorithms/javascript/deep_clone.js) — A deep clone function handling nested objects, arrays, dates, maps, sets, and circular references.
- [segment tree for range queries](data-structures/python/segment_tree.py) — A segment tree supporting range sum queries and point updates in O(log n).
- [producer-consumer with BlockingQueue](backend/java/ProducerConsumer.java) — A producer-consumer implementation using a LinkedBlockingQueue, with multiple producers and consumers running concurrently.
- [custom DRF cursor pagination](backend/python/drf_custom_pagination.py) — A cursor-based pagination class for Django REST Framework that encodes the position as an opaque token.
- [graceful HTTP server shutdown](backend/go/graceful_shutdown.go) — An HTTP server that catches OS signals and performs a graceful shutdown with a configurable drain timeout.
- [async retry with exponential backoff](algorithms/typescript/retry.ts) — A generic async retry utility with configurable attempts, exponential backoff, jitter, and an abort condition.
- [topological sort with cycle detection](algorithms/python/topological_sort.py) — Topological sort using Kahn's algorithm, returning a sorted order or raising an error if a cycle is detected.
- [KMP and Rabin-Karp string search](algorithms/cpp/string_algorithms.cpp) — KMP pattern matching with failure function construction, and Rabin-Karp rolling hash search.
- [reusable pytest fixtures for API testing](qa-automation/python/pytest_fixtures.py) — A conftest.py with session-scoped fixtures for a test client, auth token, and database cleanup.
- [composable HTTP middleware chain](backend/go/middleware_chain.go) — A middleware chaining utility for net/http with logging, recovery, and request-ID injection middleware included.
- [finite state machine](algorithms/typescript/state_machine.ts) — A typed finite state machine with defined states, transitions, guard conditions, and entry/exit hooks.
- [heap-based algorithms](algorithms/python/heap_algorithms.py) — K largest elements, merge K sorted lists, and the median of a data stream, all using Python's heapq module.
- [LRU cache with LinkedHashMap](data-structures/java/LRUCache.java) — A generic LRU cache backed by a LinkedHashMap in access order, with O(1) get and put.
- [CLI tool with argparse and subcommands](backend/python/cli_tool.py) — A multi-subcommand CLI tool using argparse, with a config file loader, coloured output, and error handling.
- [environment-aware config loader](backend/go/config_loader.go) — A config loader that merges a YAML file with environment variable overrides, with validation and typed accessors.
- [Playwright visual regression test helper](qa-automation/typescript/playwright_visual_diff.ts) — A helper wrapping Playwright's screenshot comparison with configurable thresholds and annotated diff output on failure.
- [bloom filter implementation](data-structures/python/bloom_filter.py) — A space-efficient probabilistic data structure using multiple hash functions to test set membership.
- [semaphore for goroutine concurrency control](backend/go/semaphore.go) — A semaphore primitive using a buffered channel to limit concurrent goroutine execution.
- [typed event emitter](algorithms/typescript/event_emitter.ts) — A generic, strongly-typed EventEmitter supporting on, off, once, and emit with typed payloads.
- [sliding window maximum](algorithms/python/sliding_window.py) — Find the maximum value in every sliding window of size k using a deque for O(n) time complexity.
- [AVL self-balancing binary search tree](data-structures/cpp/avl_tree.cpp) — An AVL tree with insert and search, performing left/right rotations to maintain balance after every insert.
- [thread-safe counter with AtomicLong](backend/java/ThreadSafeCounter.java) — A thread-safe counter using AtomicLong, with increment, decrement, reset, and compare-and-swap operations.
- [consistent hashing ring](backend/python/consistent_hashing.py) — A consistent hashing ring for distributing keys across nodes with minimal remapping when nodes are added or removed.
- [pipeline pattern with channels](backend/go/pipeline_pattern.go) — A multi-stage data processing pipeline using Go channels, where each stage transforms data and passes it downstream.
- [simple observable pattern](algorithms/typescript/observable.ts) — A minimal Observable implementation with subscribe, map, filter, and unsubscribe support.
- [two sum and three sum algorithms](algorithms/python/two_sum_variants.py) — Two Sum using a hash map in O(n), and Three Sum using sorting plus two pointers in O(n2).
- [Dijkstra shortest path algorithm](algorithms/cpp/dijkstra.cpp) — Dijkstra's algorithm using a priority queue over an adjacency list graph representation.
- [practical decorator patterns](backend/python/decorator_patterns.py) — A set of reusable decorators: retry, timer, rate_limit, and singleton, each with real-world usage examples.
- [structured JSON logger](backend/go/json_logger.go) — A lightweight structured logger that writes JSON lines with level, timestamp, message, and arbitrary fields.
- [Playwright API testing client](qa-automation/typescript/playwright_api_client.ts) — A typed wrapper around Playwright's APIRequestContext for REST API testing with built-in response validation helpers.
- [deep clone utility](algorithms/javascript/deep_clone.js) — A deep clone function handling nested objects, arrays, dates, maps, sets, and circular references.
- [segment tree for range queries](data-structures/python/segment_tree.py) — A segment tree supporting range sum queries and point updates in O(log n).
- [producer-consumer with BlockingQueue](backend/java/ProducerConsumer.java) — A producer-consumer implementation using a LinkedBlockingQueue, with multiple producers and consumers running concurrently.
- [custom DRF cursor pagination](backend/python/drf_custom_pagination.py) — A cursor-based pagination class for Django REST Framework that encodes the position as an opaque token.
- [graceful HTTP server shutdown](backend/go/graceful_shutdown.go) — An HTTP server that catches OS signals and performs a graceful shutdown with a configurable drain timeout.
- [async retry with exponential backoff](algorithms/typescript/retry.ts) — A generic async retry utility with configurable attempts, exponential backoff, jitter, and an abort condition.
- [topological sort with cycle detection](algorithms/python/topological_sort.py) — Topological sort using Kahn's algorithm, returning a sorted order or raising an error if a cycle is detected.
- [KMP and Rabin-Karp string search](algorithms/cpp/string_algorithms.cpp) — KMP pattern matching with failure function construction, and Rabin-Karp rolling hash search.
- [reusable pytest fixtures for API testing](qa-automation/python/pytest_fixtures.py) — A conftest.py with session-scoped fixtures for a test client, auth token, and database cleanup.
- [composable HTTP middleware chain](backend/go/middleware_chain.go) — A middleware chaining utility for net/http with logging, recovery, and request-ID injection middleware included.
- [finite state machine](algorithms/typescript/state_machine.ts) — A typed finite state machine with defined states, transitions, guard conditions, and entry/exit hooks.
- [heap-based algorithms](algorithms/python/heap_algorithms.py) — K largest elements, merge K sorted lists, and the median of a data stream, all using Python's heapq module.
- [LRU cache with LinkedHashMap](data-structures/java/LRUCache.java) — A generic LRU cache backed by a LinkedHashMap in access order, with O(1) get and put.
- [CLI tool with argparse and subcommands](backend/python/cli_tool.py) — A multi-subcommand CLI tool using argparse, with a config file loader, coloured output, and error handling.
- [environment-aware config loader](backend/go/config_loader.go) — A config loader that merges a YAML file with environment variable overrides, with validation and typed accessors.
- [Playwright visual regression test helper](qa-automation/typescript/playwright_visual_diff.ts) — A helper wrapping Playwright's screenshot comparison with configurable thresholds and annotated diff output on failure.
- [Redis pub/sub message broker](backend/python/redis_pub_sub.py) — A publisher and subscriber using Redis channels with connection pooling and error recovery on disconnect.
- [minimal gRPC server](backend/go/grpc_server.go) — A gRPC server with a simple service definition, unary RPC handler, and graceful shutdown.
- [request validation with Zod](backend/typescript/zod_validation.ts) — Reusable Zod schemas for API request bodies with typed error messages and safe parse helpers.
- [FastAPI JWT authentication dependency](backend/python/fastapi_auth.py) — A FastAPI dependency that validates a JWT bearer token and injects the current user into route handlers.
- [observer pattern implementation](algorithms/java/ObserverPattern.java) — A generic Observer pattern with typed events, multiple subscribers, and unsubscribe support.
- [smart pointer patterns](algorithms/cpp/smart_pointer_demo.cpp) — Demonstration of unique_ptr, shared_ptr, and weak_ptr with ownership transfer and cycle prevention.
- [Playwright BDD step definitions](qa-automation/python/playwright_bdd_steps.py) — Pytest-BDD step definitions for a login and checkout flow using Playwright with fixture injection.
- [circuit breaker for HTTP calls](backend/go/circuit_breaker.go) — A circuit breaker wrapping an HTTP client with configurable failure threshold, timeout, and half-open retry.
- [lightweight API mock server](qa-automation/typescript/api_mock_server.ts) — A minimal Express mock server for QA testing that records requests and returns configurable fixture responses.
- [composable data transformation pipeline](algorithms/python/data_pipeline.py) — A pipeline builder where each stage is a pure function and stages chain together with a simple compose helper.
- [generic connection pool](backend/java/ConnectionPool.java) — A bounded blocking connection pool with acquire timeout, release, and health-check eviction of stale connections.
- [thread pool with task queue](backend/cpp/thread_pool.cpp) — A fixed-size thread pool pulling tasks from a queue with graceful shutdown and join on destruction.
- [async GraphQL client](backend/python/graphql_client.py) — An async GraphQL client using httpx with query batching, variable injection, and structured error parsing.
- [in-process task scheduler](backend/go/task_scheduler.go) — A cron-style in-process scheduler supporting one-shot and recurring tasks with context-based cancellation.
- [typed OpenAPI client wrapper](backend/typescript/openapi_client.ts) — A typed fetch wrapper with per-operation request and response validation and structured error handling.
- [property-based tests with Hypothesis](qa-automation/python/hypothesis_tests.py) — Property-based tests for a sorting function, a parser, and a data transformer using Hypothesis strategies.
- [retry template with backoff policy](backend/java/RetryTemplate.java) — A generic retry template executing a callable with configurable attempts, exponential backoff, and exception filters.
- [in-process event bus](backend/go/event_bus.go) — A typed event bus with subscribe, publish, and unsubscribe using goroutines for async fan-out delivery.
- [feature flag client](backend/typescript/feature_flags.ts) — A simple feature flag client with local config, percentage rollout, and per-user override support.
- [async task queue with asyncio](backend/python/async_task_queue.py) — An async task queue using asyncio.Queue with worker coroutines, backpressure, and graceful drain on shutdown.
- [fixed-size memory pool allocator](data-structures/cpp/memory_pool.cpp) — A memory pool pre-allocating fixed-size blocks to avoid heap fragmentation for high-frequency allocations.
- [Locust load test script](qa-automation/python/locust_load_test.py) — A Locust load test for a REST API with realistic user behaviour, ramp-up, and custom response time assertions.
- [Prometheus metrics collector](backend/go/metrics_collector.go) — A Prometheus metrics setup exposing request count, latency histogram, and in-flight gauge via an HTTP endpoint.
- [Playwright network interception helper](qa-automation/typescript/playwright_network_intercept.ts) — A helper that stubs API calls in Playwright tests with fixture responses and asserts on call count and payload.
- [Django signals for audit logging](backend/python/django_signals.py) — Django post_save and post_delete signal handlers that write an audit log entry for any registered model.
- [simple event store](backend/java/EventStore.java) — An append-only in-memory event store with replay, snapshot, and aggregate reconstitution support.
- [zero-downtime deployment helper](backend/go/zero_downtime_deploy.go) — A server that accepts new connections on a fresh listener while draining old connections for seamless redeployment.
- [custom Playwright test reporter](qa-automation/typescript/custom_playwright_reporter.ts) — A custom Playwright reporter outputting a structured JSON summary with pass/fail counts and failed test details.
- [database schema migration validator](qa-automation/python/schema_migration_validator.py) — A script that connects to two database environments and diffs their schemas to catch missing columns or indexes.
<!-- AUTO-GENERATED-INDEX-END -->

## Layout

- `algorithms/<language>/...`
- `data-structures/<language>/...`
- `backend/<language>/...`
- `qa-automation/<language>/...`
- `scripts/` — the generator itself
- `topics/queue.yaml` — what's queued up next
