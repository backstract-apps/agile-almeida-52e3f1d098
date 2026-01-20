from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class TableStates(BaseModel):
    country_id: Optional[int]=None
    state_name: Optional[str]=None


class ReadTableStates(BaseModel):
    country_id: Optional[int]=None
    state_name: Optional[str]=None
    class Config:
        from_attributes = True


class TableCountry(BaseModel):
    country: Optional[str]=None


class ReadTableCountry(BaseModel):
    country: Optional[str]=None
    class Config:
        from_attributes = True




class PostTableStates(BaseModel):
    country_id: Optional[int]=None
    state_name: Optional[str]=None

    class Config:
        from_attributes = True



class PutTableStatesId(BaseModel):
    id: int = Field(...)
    country_id: Optional[int]=None
    state_name: Optional[str]=None

    class Config:
        from_attributes = True



class PutTableCountryId(BaseModel):
    id: int = Field(...)
    country: Optional[str]=None

    class Config:
        from_attributes = True



class PostTableCountry(BaseModel):
    country: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTableStatesIdQueryParams(BaseModel):
    """Query parameter validation for get_table_states_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTableCountryIdQueryParams(BaseModel):
    """Query parameter validation for delete_table_country_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTableStatesIdQueryParams(BaseModel):
    """Query parameter validation for delete_table_states_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTableCountryIdQueryParams(BaseModel):
    """Query parameter validation for get_table_country_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
