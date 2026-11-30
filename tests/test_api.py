"""API integration tests."""
from fastapi.testclient import TestClient
from proptech_agent.api import app

client = TestClient(app)

def test_health():
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"

def test_underwrite_api_endpoint():
    payload = {
        "property": {
            "id": "API-TEST-1",
            "title": "Suburban Triplex",
            "address": "120 Elm St, Austin, TX",
            "asking_price": 450000.0,
            "square_feet": 3100.0,
            "units": 3,
            "current_gross_monthly_rent": 4200.0,
            "estimated_rehab_cost": 15000.0
        },
        "comps": []
    }
    resp = client.post("/api/v1/underwrite", json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert data["property_id"] == "API-TEST-1"
    assert "financials" in data
    assert data["financials"]["deal_score"] > 0
    assert data["recommendation"] in ["BUY", "COUNTER_OFFER", "PASS"]
