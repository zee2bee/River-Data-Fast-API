from app.routers import river
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database.database import engine
from app.models import models, river
from app.routers.river import router as river_router

models.Base.metadata.create_all(bind=engine)
river.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="River inflow & outflow Monitoring API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(river_router)


@app.get("/")
def root():
    return {"status": "Backend Running Successfully"}
