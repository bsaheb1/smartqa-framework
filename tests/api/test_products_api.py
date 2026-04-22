import pytest
import requests

# Using JSONPlaceholder — a free public REST API for practice
BASE_URL = "https://jsonplaceholder.typicode.com"


class TestProductsAPI:
    """
    API test suite using JSONPlaceholder (free public REST API).
    Demonstrates GET, POST, PUT, DELETE patterns used in real API testing.
    """

    def test_get_all_products_returns_200(self):
        """TC-API-001 - GET /posts returns 200 with data."""
        response = requests.get(f"{BASE_URL}/posts")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0

    def test_get_single_product_returns_correct_id(self):
        """TC-API-002 - GET /posts/1 returns correct resource."""
        response = requests.get(f"{BASE_URL}/posts/1")

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == 1
        assert "title" in data
        assert "body" in data

    def test_get_nonexistent_product_returns_404(self):
        """TC-API-003 - GET /posts/99999 returns 404."""
        response = requests.get(f"{BASE_URL}/posts/99999")

        assert response.status_code == 404

    def test_create_product_returns_201(self):
        """TC-API-004 - POST /posts creates a resource."""
        payload = {
            "title": "SmartQA Test Product",
            "body": "Created by automated test suite",
            "userId": 1
        }
        response = requests.post(f"{BASE_URL}/posts", json=payload)

        assert response.status_code == 201
        data = response.json()
        assert data["title"] == payload["title"]
        assert "id" in data

    def test_update_product_returns_200(self):
        """TC-API-005 - PUT /posts/1 updates a resource."""
        payload = {
            "id": 1,
            "title": "Updated Title",
            "body": "Updated body content",
            "userId": 1
        }
        response = requests.put(f"{BASE_URL}/posts/1", json=payload)

        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Updated Title"

    def test_delete_product_returns_200(self):
        """TC-API-006 - DELETE /posts/1 removes resource."""
        response = requests.delete(f"{BASE_URL}/posts/1")

        assert response.status_code == 200

    def test_response_time_is_acceptable(self):
        """TC-API-007 - API response time under 2 seconds (performance check)."""
        response = requests.get(f"{BASE_URL}/posts")

        assert response.elapsed.total_seconds() < 2.0, \
            f"Response too slow: {response.elapsed.total_seconds():.2f}s"

    def test_content_type_is_json(self):
        """TC-API-008 - Response Content-Type is application/json."""
        response = requests.get(f"{BASE_URL}/posts/1")

        assert "application/json" in response.headers.get("Content-Type", "")
