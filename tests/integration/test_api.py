"""Integration tests for API endpoints"""

from fastapi.testclient import TestClient


def test_health_check(client: TestClient):
    """Test health check endpoint"""
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_list_users(client: TestClient):
    """Test list users endpoint"""
    response = client.get("/api/v1/users/")
    assert response.status_code == 200
