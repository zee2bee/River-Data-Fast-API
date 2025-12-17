from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database.database import engine
from app.models import models

# Routers
from app.routers import dam_user, dam_admin


# =========================
# Database tables create
# =========================
models.Base.metadata.create_all(bind=engine)


# =========================
# FastAPI app init
# =========================
app = FastAPI(
    title="Dam Data Management API",
    description="Backend API for managing river and dam data (Mobile + Web)",
    version="1.0.0"
)


# =========================
# CORS Middleware
# =========================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],          # abhi Flutter + React dono allow
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =========================
# Routers include
# =========================
app.include_router(dam_user.router)   # Mobile + Web USER
app.include_router(dam_admin.router)  # Web ADMIN only


# =========================
# Root route
# =========================
@app.get("/")
def root():
    return {
        "message": "Welcome to the Dam Data Management API",
        "status": "Backend is running successfully"
    }
