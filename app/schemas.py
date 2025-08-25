# app/schemas.py
from typing import Annotated, Optional
from pydantic import BaseModel, Field, ConfigDict
from pydantic.types import StringConstraints, conint
from app.db import Base, engine, get_db
from app import models, schemas, crud

# Tipos validados (Pydantic v2)
PlateStr = Annotated[
    str,
    StringConstraints(strip_whitespace=True, to_upper=True, min_length=5, max_length=10),
]
BrandStr = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=2, max_length=50),
]
OwnerStr = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=3, max_length=100),
]
ModelYearInt = conint(ge=1900, le=2100)

class VehicleBase(BaseModel):
    plate: PlateStr = Field(description="Placa del vehículo, ej: ABC123")
    brand: BrandStr
    model_year: ModelYearInt
    owner_name: OwnerStr

class VehicleCreate(VehicleBase):
    pass

class VehicleUpdate(BaseModel):
    brand: Optional[BrandStr] = None
    model_year: Optional[ModelYearInt] = None
    owner_name: Optional[OwnerStr] = None

class VehicleOut(VehicleBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
