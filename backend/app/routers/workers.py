
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Worker
from ..schemas import WorkerCreate, WorkerResponse
from ..authentication import hash_password
from ..authentication import verify_password, create_access_token
router = APIRouter(prefix="/workers", tags=["Workers"])


@router.post("/register", response_model=WorkerResponse)
def register_worker(
    worker: WorkerCreate,
    db: Session = Depends(get_db)
):
    # Check whether worker ID already exists
    existing_worker = db.query(Worker).filter(
        Worker.worker_id == worker.worker_id
    ).first()

    if existing_worker:
        raise HTTPException(
            status_code=400,
            detail="Worker ID already exists"
        )

    # Create new worker
    new_worker = Worker(
        worker_id=worker.worker_id,
        name=worker.name,
        role=worker.role,
        hashed_password=hash_password(worker.password),
        permissions=worker.permissions
    )

    db.add(new_worker)
    db.commit()
    db.refresh(new_worker)

    return new_worker


from ..authentication import verify_password, create_access_token



from fastapi.security import OAuth2PasswordRequestForm


@router.post("/login")
def login_worker(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    worker = db.query(Worker).filter(
        Worker.worker_id == form_data.username
    ).first()

    if not worker:
        raise HTTPException(
            status_code=401,
            detail="Invalid worker ID or password"
        )

    if not worker.is_active:
        raise HTTPException(
            status_code=403,
            detail="Worker account is inactive"
        )

    if not verify_password(
        form_data.password,
        worker.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid worker ID or password"
        )

    token = create_access_token(worker.worker_id)

    return {
        "access_token": token,
        "token_type": "bearer"
    }
