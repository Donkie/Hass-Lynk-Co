"""Run from repo root: python -m tests.test_expected_state_monitor (or pytest)."""
from datetime import datetime, timedelta

from custom_components.lynkco.expected_state_monitor import ExpectedStateMonitor


def data(engine="ENGINE_OFF", locks="DOOR_LOCKS_STATUS_UNLOCKED", climate=False):
    return {
        "vehicle_shadow": {"bvs": {"engineStatus": engine}, "vls": {"doorLocksStatus": locks}},
        "vehicle_record": {"climate": {"preClimateActive": climate}},
    }


def test_expected_states():
    m = ExpectedStateMonitor()
    now = datetime.now()
    m.expected_states = {"engine_on": now, "locked": now, "climate_on": now}
    assert not m.check_and_update_states(data())  # nothing reached yet
    assert len(m.expected_states) == 3
    assert not m.check_and_update_states(data(locks="DOOR_LOCKS_STATUS_SAFE_LOCKED"))
    assert "locked" not in m.expected_states
    assert m.check_and_update_states(data(engine="ENGINE_RUNNING", climate=True))

    m.expected_states = {"engine_off": now, "unlocked": now, "climate_off": now}
    assert m.check_and_update_states(data())

    # Missing data never counts as reached; times out after 3 min instead.
    m.expected_states = {"unlocked": now}
    assert not m.check_and_update_states({})
    assert not m.check_and_update_states(None)
    m.expected_states = {"unlocked": now - timedelta(minutes=4)}
    assert m.check_and_update_states({})


if __name__ == "__main__":
    test_expected_states()
    print("ok")
