"""
Pytest-BDD step definitions for a login and checkout flow driven by Playwright.

This module embeds the Gherkin feature text, writes it to a temporary
.feature file, and binds it via `scenarios()`. Step definitions use
fixture injection (page, base_url, credentials, cart_context) to drive
a Playwright `page` fixture (provided by the `pytest-playwright` plugin)
through a login + checkout journey.
"""

import tempfile
from pathlib import Path

import pytest
from pytest_bdd import given, when, then, parsers, scenarios

FEATURE_TEXT = """
Feature: Login and checkout flow

  Scenario: Successful login and checkout
    Given the user is on the login page
    When the user logs in with valid credentials
    Then the user should be redirected to the dashboard
    When the user adds a product to the cart
    And proceeds to checkout
    And completes the payment
    Then the order confirmation should be displayed
"""

# Persist the feature text to disk so pytest-bdd can discover scenarios from it.
_feature_dir = Path(tempfile.gettempdir())
_feature_path = _feature_dir / "login_checkout.feature"
_feature_path.write_text(FEATURE_TEXT)

scenarios(str(_feature_path))


@pytest.fixture
def base_url():
    return "https://example-shop.test"


@pytest.fixture
def credentials():
    return {"username": "standard_user", "password": "secret_sauce"}


@pytest.fixture
def cart_context():
    # Shared mutable state passed between steps within a scenario.
    return {}


@given("the user is on the login page")
def go_to_login(page, base_url):
    page.goto(f"{base_url}/login")


@when("the user logs in with valid credentials")
def perform_login(page, credentials):
