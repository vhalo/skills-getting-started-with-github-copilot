import copy
import pytest

from src import app as app_module


@pytest.fixture(autouse=True)
def reset_activities():
    """Fixture que restaura el estado global `activities` después de cada test."""
    original = copy.deepcopy(app_module.activities)
    yield
    app_module.activities.clear()
    app_module.activities.update(copy.deepcopy(original))
