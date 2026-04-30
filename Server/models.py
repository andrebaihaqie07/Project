from sqlalchemy import Column, Integer, String, Text
from database import Base


class ContohTable(Base):
    __tablename__ = "universe_overview"

    galaxy_name = Column(String(100), primary_key=True)
    star_name = Column(String(100), primary_key=True)
    planet_name = Column(String(100), primary_key=True)
    moon_name = Column(String(100), primary_key=True)
