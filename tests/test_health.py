import requests


def test_health_endpoint_returns_200(app_url):
    response = requests.get(f"{app_url}/health", timeout=5)
    assert response.status_code == 200


def test_health_endpoint_returns_json_ok(app_url):
    response = requests.get(f"{app_url}/health", timeout=5)
    payload = response.json()
    assert payload.get("status") == "ok"
