import pytest
from security.rbac import is_authorized


@pytest.mark.parametrize("role", ["Member", "Manager", "Admin"])
def test_all_roles_can_access_own_profile(role):
    assert is_authorized(role, "GET", "/profile")


def test_member_cannot_access_reports():
    assert not is_authorized("Member", "GET", "/reports")


def test_manager_can_access_reports():
    assert is_authorized("Manager", "GET", "/reports")


def test_only_admin_can_list_users():
    assert not is_authorized("Manager", "GET", "/users")
    assert is_authorized("Admin", "GET", "/users")


def test_only_admin_can_delete_user():
    assert not is_authorized("Member", "DELETE", "/users/42")
    assert not is_authorized("Manager", "DELETE", "/users/42")
    assert is_authorized("Admin", "DELETE", "/users/42")


def test_unknown_role_is_denied():
    assert not is_authorized("Guest", "GET", "/profile")


def test_unknown_endpoint_is_denied_by_default():
    assert not is_authorized("Admin", "GET", "/internal/secrets")


def test_wrong_http_method_is_denied():
    assert not is_authorized("Manager", "DELETE", "/reports")
