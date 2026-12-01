from fastapi.testclient import TestClient
from marketing_ai import api

def test_global_limit(monkeypatch):
    monkeypatch.setattr(api, "_limit", 2)
    api._recent.clear()
    try:
        with TestClient(api.app) as client:
            for _ in range(2):
                assert client.post("/agents/content/run", json={"topic":"Bread","audience":"Bakers"}).status_code == 200
            response = client.post("/agents/content/run", json={}, headers={"X-Forwarded-For":"1.2.3.4"})
            assert response.status_code == 429
            assert response.headers["Retry-After"] == "60"
            assert client.get("/health").status_code == 200
    finally:
        api._recent.clear()
