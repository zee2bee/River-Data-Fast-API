from sqlalchemy import Column, Integer, String, Float
from app.database.database import Base


class RiverData(Base):
    __tablename__ = "river_data"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(String, nullable=False)
    river_name = Column(String, nullable=False)

    inflow = Column(Float, nullable=True)
    outflow = Column(Float, nullable=True)
    water_level = Column(Float, nullable=True)
    current_year = Column(Float, nullable=True)
    last_year = Column(Float, nullable=True)
    avg_10_years = Column(Float, nullable=True)
