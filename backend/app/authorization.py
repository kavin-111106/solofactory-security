
from fastapi import HTTPException


# Permissions assigned to each role
ROLE_PERMISSIONS = {
    "Sales": [
        "customer.read",
        "customer.update"
    ],
    "Marketing": [
        "customer.read",
        "email.draft"
    ],
    "Engineering": [
        "repository.read",
        "repository.write"
    ],
    "Founder": [
    "customer.read",
    "customer.update",
    "email.draft",
    "email.send",
    "repository.read",
    "repository.write"
    ]
}


def check_role_permission(worker, required_permission: str):
    allowed_permissions = ROLE_PERMISSIONS.get(worker.role, [])

    if required_permission not in allowed_permissions:
        raise HTTPException(
            status_code=403,
            detail="Role does not have permission for this action"
        )

    if required_permission not in (worker.permissions or []):
        raise HTTPException(
            status_code=403,
            detail="Worker does not have this assigned permission"
        )

    return True
