from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database.database import engine
from app.models import models, river
from app.routers import dam, dam_user, dam_admin

models.Base.metadata.create_all(bind=engine)
river.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Dam & River Monitoring API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(dam.router)
app.include_router(dam_user.router)
app.include_router(dam_admin.router)

@app.get("/")
def root():
    return {"status": "Backend Running Successfully"}
