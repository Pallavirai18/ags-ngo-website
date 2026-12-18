import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, engine
from . import models  # noqa: F401 - registers SQLAlchemy models
from .routers.contact import router as contact_router
from .routers.admin import router as admin_router
from .routers.donation import router as donation_router

# Create the contact_messages table for local development.
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Atulya Gramoday Sangathan API", version="0.2.0")


origins = [
    item.strip()
    for item in os.getenv(
        "FRONTEND_ORIGINS",
        "http://127.0.0.1:5500,http://localhost:5500,http://127.0.0.1:5501,http://localhost:5501,http://127.0.0.1:5505,http://localhost:5505",
    ).split(",")
    if item.strip()
]


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

app.include_router(contact_router)
app.include_router(admin_router)
app.include_router(donation_router)

@app.get("/")
def root():
    return {
        "organization": "Atulya Gramoday Sangathan",
        "api": "running",
        "docs": "/docs",
    }

@app.get("/health")
def health():
    return {"status": "ok"}
