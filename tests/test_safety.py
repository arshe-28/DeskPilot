import pytest
from app.safety import validate_plan

def test_accepts_valid_click():
    assert validate_plan({"actions":[{"type":"click","x":10,"y":20}]},100,100)==[{"type":"click","x":10,"y":20}]

def test_rejects_out_of_bounds_click():
    with pytest.raises(ValueError):
        validate_plan({"actions":[{"type":"click","x":101,"y":20}]},100,100)

def test_rejects_unknown_action():
    with pytest.raises(ValueError):
        validate_plan({"actions":[{"type":"run_shell","command":"whoami"}]},100,100)

def test_rejects_unapproved_key():
    with pytest.raises(ValueError):
        validate_plan({"actions":[{"type":"press","key":"f12"}]},100,100)
