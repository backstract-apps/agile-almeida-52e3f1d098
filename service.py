from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_table_states_id(db: Session, id: int):

    query = db.query(models.TableStates)
    query = query.filter(and_(models.TableStates.id == id))

    table_states_one = query.first()

    table_states_one = (
        (
            table_states_one.to_dict()
            if hasattr(table_states_one, "to_dict")
            else vars(table_states_one)
        )
        if table_states_one
        else table_states_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_states_one": table_states_one},
    }
    return res


async def get_table_country(db: Session):

    query = db.query(models.TableCountry)

    table_country_all = query.all()
    table_country_all = (
        [new_data.to_dict() for new_data in table_country_all]
        if table_country_all
        else table_country_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_country_all": table_country_all},
    }
    return res


async def get_table_states(db: Session):

    query = db.query(models.TableStates)

    table_states_all = query.all()
    table_states_all = (
        [new_data.to_dict() for new_data in table_states_all]
        if table_states_all
        else table_states_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_states_all": table_states_all},
    }
    return res


async def delete_table_country_id(db: Session, id: int):

    query = db.query(models.TableCountry)
    query = query.filter(and_(models.TableCountry.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        table_country_deleted = record_to_delete.to_dict()
    else:
        table_country_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_country_deleted": table_country_deleted},
    }
    return res


async def post_table_states(db: Session, raw_data: schemas.PostTableStates):
    country_id: int = raw_data.country_id
    state_name: str = raw_data.state_name

    record_to_be_added = {"country_id": country_id, "state_name": state_name}
    new_table_states = models.TableStates(**record_to_be_added)
    db.add(new_table_states)
    db.commit()
    db.refresh(new_table_states)
    table_states_inserted_record = new_table_states.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_states_inserted_record": table_states_inserted_record},
    }
    return res


async def delete_table_states_id(db: Session, id: int):

    query = db.query(models.TableStates)
    query = query.filter(and_(models.TableStates.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        table_states_deleted = record_to_delete.to_dict()
    else:
        table_states_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_states_deleted": table_states_deleted},
    }
    return res


async def get_table_country_id(db: Session, id: int):

    query = db.query(models.TableCountry)
    query = query.filter(and_(models.TableCountry.id == id))

    table_country_one = query.first()

    table_country_one = (
        (
            table_country_one.to_dict()
            if hasattr(table_country_one, "to_dict")
            else vars(table_country_one)
        )
        if table_country_one
        else table_country_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_country_one": table_country_one},
    }
    return res


async def put_table_states_id(db: Session, raw_data: schemas.PutTableStatesId):
    id: int = raw_data.id
    country_id: int = raw_data.country_id
    state_name: str = raw_data.state_name

    query = db.query(models.TableStates)
    query = query.filter(and_(models.TableStates.id == id))
    table_states_edited_record = query.first()

    if table_states_edited_record:
        for key, value in {
            "id": id,
            "country_id": country_id,
            "state_name": state_name,
        }.items():
            setattr(table_states_edited_record, key, value)

        db.commit()

        db.refresh(table_states_edited_record)

        table_states_edited_record = (
            table_states_edited_record.to_dict()
            if hasattr(table_states_edited_record, "to_dict")
            else vars(table_states_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_states_edited_record": table_states_edited_record},
    }
    return res


async def put_table_country_id(db: Session, raw_data: schemas.PutTableCountryId):
    id: int = raw_data.id
    country: str = raw_data.country

    query = db.query(models.TableCountry)
    query = query.filter(and_(models.TableCountry.id == id))
    table_country_edited_record = query.first()

    if table_country_edited_record:
        for key, value in {"id": id, "country": country}.items():
            setattr(table_country_edited_record, key, value)

        db.commit()

        db.refresh(table_country_edited_record)

        table_country_edited_record = (
            table_country_edited_record.to_dict()
            if hasattr(table_country_edited_record, "to_dict")
            else vars(table_country_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_country_edited_record": table_country_edited_record},
    }
    return res


async def post_table_country(db: Session, raw_data: schemas.PostTableCountry):
    country: str = raw_data.country

    record_to_be_added = {"country": country}
    new_table_country = models.TableCountry(**record_to_be_added)
    db.add(new_table_country)
    db.commit()
    db.refresh(new_table_country)
    table_country_inserted_record = new_table_country.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_country_inserted_record": table_country_inserted_record},
    }
    return res
