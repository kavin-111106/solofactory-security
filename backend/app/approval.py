
# Actions that require human approval
SENSITIVE_ACTIONS = [
    "email.send",
    "repository.write",
    "payment.process",
    "customer.delete"
]


def requires_human_approval(action: str) -> bool:
    return action in SENSITIVE_ACTIONS


def process_approval(action: str, approved: bool):
    if not requires_human_approval(action):
        return {
            "status": "approved",
            "message": "Human approval is not required"
        }

    if approved:
        return {
            "status": "approved",
            "message": "Action approved by human"
        }

    return {
        "status": "rejected",
        "message": "Action rejected by human"
    }
