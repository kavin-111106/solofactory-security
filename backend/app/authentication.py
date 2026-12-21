import bcrypt
from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError
import os
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")

if not SECRET_KEY:
    raise ValueError("SECRET_KEY is missing. Check your .env file.")

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def hash_password(password: str) -> str:
    return bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")


def verify_password(password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed_password.encode("utf-8")
    )


def create_access_token(worker_id: str):
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload = {
        "sub": worker_id,
        "exp": expire
    }

    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def verify_access_token(token: str):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        return payload.get("sub")
    except JWTError:
        return None

from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from .database import get_db
from .models import Worker

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/workers/login")


def get_current_worker(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    worker_id = verify_access_token(token)

    if worker_id is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    worker = db.query(Worker).filter(
        Worker.worker_id == worker_id
    ).first()

    if worker is None or not worker.is_active:
        raise HTTPException(
            status_code=401,
            detail="Worker not found or inactive"
        )

    return worker
