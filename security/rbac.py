"""Role-based access control rules for the Activity 6 security review."""

ROLES = {"Member", "Manager", "Admin"}

ENDPOINT_RULES = (
    ("GET", r"^/profile$", {"Member", "Manager", "Admin"}),
    ("GET", r"^/reports$", {"Manager", "Admin"}),
    ("POST", r"^/reports$", {"Manager", "Admin"}),
    ("GET", r"^/users$", {"Admin"}),
    ("DELETE", r"^/users/[0-9]+$", {"Admin"}),
    ("GET", r"^/audit-logs$", {"Admin"}),
)


def is_authorized(role: str, method: str, path: str) -> bool:
    """Return whether a known role may call the given method and path."""
    import re

    if role not in ROLES:
        return False

    normalized_method = method.upper()
    normalized_path = "/" + path.strip("/")

    for allowed_method, route_pattern, allowed_roles in ENDPOINT_RULES:
        if normalized_method == allowed_method and re.fullmatch(route_pattern, normalized_path):
            return role in allowed_roles

    return False  # Deny unknown routes and methods by default.
