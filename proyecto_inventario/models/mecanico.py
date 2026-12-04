# models/mecanico.py
from sqlalchemy import Column, Integer, String, Boolean, Float
from core.database import Base
from sqlalchemy.orm import relationship


class Mecanico(Base):
    __tablename__ = "mecanicos"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    documento = Column(String(15), unique=True, index=True, nullable=False)
    nombre_completo = Column(String(100), nullable=False)
    especialidad = Column(String(50))
    activo = Column(Boolean, default=True)
    telefono = Column(String(15), nullable=True)
    tarifa_hora = Column(Float, default=25000.0)
    tarifa_dia = Column(Float, default=100000.0)

    ordenes = relationship("Orden", back_populates="mecanico") # back_populates crea el puente bidireccional