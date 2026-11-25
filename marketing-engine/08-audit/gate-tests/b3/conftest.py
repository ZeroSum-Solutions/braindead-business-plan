"""Make the closed-Plane refusal test set its own temporary carrier state."""
import pytest


@pytest.fixture(autouse=True)
def closed_plane_fixture(request, monkeypatch):
    case = request.instance
    if case is None or request.node.name != "test_plane_comment_carrier_is_closed":
        return
    setup = case.setUp

    def set_up():
        setup()
        case.people["carriers"]["plane_comment"].update(enabled=False, reason="Closed-carrier test fixture")
        case.write_people()

    monkeypatch.setattr(case, "setUp", set_up)
