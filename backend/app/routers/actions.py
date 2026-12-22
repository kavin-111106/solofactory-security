
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from uuid import uuid4

from ..authentication import get_current_worker
from ..audit import record_audit, get_audit_logs
from ..database import get_db
from ..models import Worker
from ..secure_gateway import validate_action
from ..approval import requires_human_approval

router = APIRouter(prefix="/actions", tags=["Secure Action Gateway"])


# Demo resources with server-controlled attributes
RESOURCES = {
    "customer-001": {
        "owner_id": "WORKER001",
        "sensitivity": "internal"
    },
    "finance-001": {
        "owner_id": "FOUNDER001",
        "sensitivity": "confidential"
    }
}


# Allowed action-to-permission mappings
ACTION_PERMISSIONS = {
    "customer.read": "customer.read",
    "customer.update": "customer.update",
    "email.draft": "email.draft",
    "email.send": "email.send",
    "repository.read": "repository.read",
    "repository.write": "repository.write"
}


# Temporary in-memory approval storage
pending_actions = {}


class ActionRequest(BaseModel):
    action: str
    resource_id: str


class ApprovalDecision(BaseModel):
    approved: bool


@router.post("/execute")
def execute_action(
    request: ActionRequest,
    worker: Worker = Depends(get_current_worker)
):
    permission = ACTION_PERMISSIONS.get(request.action)

    if permission is None:
        record_audit(
            worker.worker_id,
            request.action,
            "REJECTED",
            "Unknown action"
        )
        raise HTTPException(
            status_code=400,
            detail="Unknown action"
        )

    resource = RESOURCES.get(request.resource_id)

    if resource is None:
        record_audit(
            worker.worker_id,
            request.action,
            "REJECTED",
            "Resource not found"
        )
        raise HTTPException(
            status_code=404,
            detail="Resource not found"
        )

    try:
        validate_action(
            worker,
            permission,
            resource["owner_id"],
            resource["sensitivity"]
        )
    except HTTPException as exc:
        record_audit(
            worker.worker_id,
            request.action,
            "DENIED",
            exc.detail
        )
        raise

    # Sensitive actions require human approval.
    if requires_human_approval(request.action):

        approval_id = str(uuid4())

        pending_actions[approval_id] = {
            "worker_id": worker.worker_id,
            "action": request.action,
            "resource_id": request.resource_id,
            "status": "PENDING_APPROVAL"
        }

        record_audit(
            worker.worker_id,
            request.action,
            "PENDING_APPROVAL",
            f"Approval ID: {approval_id}"
        )

        return {
            "status": "pending_approval",
            "approval_id": approval_id,
            "message": "Human approval is required before execution"
        }

    # Simulated normal action.
    record_audit(
        worker.worker_id,
        request.action,
        "EXECUTED",
        request.resource_id
    )

    return {
        "status": "success",
        "message": "Security checks passed. Simulated action executed."
    }


@router.post("/approvals/{approval_id}/decision")
def decide_approval(
    approval_id: str,
    decision: ApprovalDecision,
    approver: Worker = Depends(get_current_worker),
    db: Session = Depends(get_db)
):
    # Only Founder Workers can approve or reject actions.
    if approver.role != "Founder":
        raise HTTPException(
            status_code=403,
            detail="Only Founder Workers can approve actions"
        )

    pending = pending_actions.get(approval_id)

    if pending is None:
        raise HTTPException(
            status_code=404,
            detail="Approval request not found"
        )

    if pending["status"] != "PENDING_APPROVAL":
        raise HTTPException(
            status_code=400,
            detail="Approval request has already been processed"
        )

    # Prevent a Worker from approving their own action.
    if approver.worker_id == pending["worker_id"]:
        raise HTTPException(
            status_code=403,
            detail="Workers cannot approve their own actions"
        )

    if not decision.approved:
        pending["status"] = "REJECTED"

        record_audit(
            approver.worker_id,
            pending["action"],
            "APPROVAL_REJECTED",
            f"Approval ID: {approval_id}"
        )

        return {
            "status": "rejected",
            "message": "Action rejected by Founder"
        }

    # Recheck the original requesting Worker's account.
    requesting_worker = db.query(Worker).filter(
        Worker.worker_id == pending["worker_id"]
    ).first()

    if requesting_worker is None or not requesting_worker.is_active:
        raise HTTPException(
            status_code=403,
            detail="Original requesting Worker is unavailable or inactive"
        )

    # Revalidate permissions and resource access before execution.
    permission = ACTION_PERMISSIONS.get(pending["action"])
    resource = RESOURCES.get(pending["resource_id"])

    if permission is None or resource is None:
        raise HTTPException(
            status_code=403,
            detail="Action or resource is no longer available"
        )

    validate_action(
        requesting_worker,
        permission,
        resource["owner_id"],
        resource["sensitivity"]
    )

    # Simulated execution after approval.
    pending["status"] = "APPROVED"

    record_audit(
        approver.worker_id,
        pending["action"],
        "APPROVED",
        f"Approval ID: {approval_id}"
    )

    record_audit(
        requesting_worker.worker_id,
        pending["action"],
        "EXECUTED",
        f"Executed after approval: {approval_id}"
    )

    return {
        "status": "approved",
        "message": "Approval successful. Simulated action executed."
    }


@router.get("/audit-logs")
def view_audit_logs(
    worker: Worker = Depends(get_current_worker)
):
    return {
        "worker_id": worker.worker_id,
        "audit_logs": [
            log for log in get_audit_logs()
            if log["worker_id"] == worker.worker_id
        ]
    }
