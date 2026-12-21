
from fastapi import HTTPException


def check_resource_access(
    worker,
    resource_owner_id: str,
    resource_sensitivity: str
):
    # Workers can access resources they own
    if worker.worker_id == resource_owner_id:
        return True

    # Only Founder can access confidential resources
    if resource_sensitivity == "confidential":
        if worker.role != "Founder":
            raise HTTPException(
                status_code=403,
                detail="Access denied: confidential resource"
            )

    # Internal resources are available to active workers
    if resource_sensitivity == "internal":
        return True

    # Public resources are available to active workers
    if resource_sensitivity == "public":
        return True

    raise HTTPException(
        status_code=403,
        detail="Access denied by security policy"
    )
