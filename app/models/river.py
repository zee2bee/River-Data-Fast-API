from sqlalchemy import Column, Integer, String, Float, Date
from app.database.database import Base

class RiverData(Base):
    __tablename__ = "river_data"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(String, nullable=False)

    # Indus at Tarbela
    indus_level = Column(Float)
    indus_inflow = Column(Float)
    indus_outflow = Column(Float)

    # Kabul inflow
    kabul_inflow = Column(Float)

    # Jehlum at Mangla
    jhelum_level = Column(Float)
    jhelum_inflow = Column(Float)
    jhelum_outflow = Column(Float)

    # Chenab at Marala
    chenab_inflow = Column(Float)

    # System inflows
    system_current_year = Column(Float)
    system_last_year = Column(Float)
    system_10years_avg = Column(Float)
