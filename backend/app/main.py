
from fastapi import FastAPI
from .database import engine, Base
from . import models
from .routers import workers
from .routers import actions

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SoloFactory AI - Secure Action Gateway",
    description="AI Worker Identity and Access Control System",
    version="1.0.0"
)

app.include_router(workers.router)
app.include_router(actions.router)

@app.get("/")
def home():
    return {
        "message": "SoloFactory AI Security Backend is running",
        "status": "success"
    }
