from .grants import INHERITS, ROLE_PERMISSIONS


def expand_roles(roles) -> set:
    """The roles plus every role they inherit, transitively."""
    expanded = set()
    pending = list(roles)
    while pending:
        role = pending.pop()
        if role in expanded:
            continue
        expanded.add(role)
        pending.extend(INHERITS.get(role, ()))
    return expanded


def permissions_for(roles) -> set:
    permissions = set()
    for role in expand_roles(roles):
        permissions |= ROLE_PERMISSIONS.get(role, set())
    return permissions


def allowed(roles, permission: str) -> bool:
    return permission in permissions_for(roles)
