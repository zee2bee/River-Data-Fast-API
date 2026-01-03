from app.routers import river
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database.database import engine, Base
from app.routers.river import router as river_router
from app.models.river import RiverData

app = FastAPI(
    title="River inflow & outflow Monitoring API",
    
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)
Base.metadata.create_all(bind=engine)
app.include_router(river_router)


@app.get("/")
def root():
    return {"status": "Backend Running Successfully"}