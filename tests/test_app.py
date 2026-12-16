"""Tests for the public HTTP responses."""

import pytest
from app import create_app


@pytest.fixture()
def client():
    """Return an isolated Flask test client."""
    application = create_app()
    application.config.update(TESTING=True)
    with application.test_client() as test_client:
        yield test_client


def test_health(client):
    """Verify readiness and its HTTP status."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_index(client):
    """Verify service name, version and state."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_json() == {
        "service": "devops-ci-app",
        "version": "1.1.0-vasilevskaya",
        "status": "running",
    }
