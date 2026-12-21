
from .authorization import check_role_permission
from .policy_engine import check_resource_access


def validate_action(
    worker,
    required_permission: str,
    resource_owner_id: str,
    resource_sensitivity: str
):
    # Check RBAC permissions
    check_role_permission(worker, required_permission)

    # Check ABAC resource access
    check_resource_access(
        worker,
        resource_owner_id,
        resource_sensitivity
    )

    return {
        "authorized": True,
        "message": "Action passed all security checks"
    }
