from fastapi import HTTPException
import pytest

from src.app import activities, signup_for_activity


def test_signup_new_student():
    name = "UnitTest Club"
    activities.setdefault(name, {
        "description": "Unit test activity",
        "schedule": "Now",
        "max_participants": 5,
        "participants": []
    })

    resp = signup_for_activity(name, "alice@example.com")
    assert "Signed up alice@example.com" in resp["message"]
    assert "alice@example.com" in activities[name]["participants"]


def test_signup_duplicate_raises():
    name = "UnitTest Duplicate Club"
    activities.setdefault(name, {
        "description": "Unit test activity dup",
        "schedule": "Now",
        "max_participants": 5,
        "participants": ["bob@example.com"]
    })

    with pytest.raises(HTTPException) as exc:
        signup_for_activity(name, "bob@example.com")

    assert exc.value.status_code == 400
