from fastapi.testclient import TestClient

from src.app import app, activities

client = TestClient(app)


def test_get_activities():
    r = client.get("/activities")
    assert r.status_code == 200
    assert isinstance(r.json(), dict)


def test_signup_endpoint():
    name = "IntegrationClub"
    activities.setdefault(name, {
        "description": "Integration test",
        "schedule": "Soon",
        "max_participants": 5,
        "participants": []
    })

    r = client.post(f"/activities/{name}/signup", params={"email": "carla@example.com"})
    assert r.status_code == 200
    assert "Signed up carla@example.com" in r.json().get("message", "")

    # Duplicate signup returns 400
    r2 = client.post(f"/activities/{name}/signup", params={"email": "carla@example.com"})
    assert r2.status_code == 400
