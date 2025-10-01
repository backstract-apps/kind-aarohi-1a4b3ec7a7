from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_persons(db: Session):

    query = db.query(models.Persons)

    persons_all = query.all()
    persons_all = (
        [new_data.to_dict() for new_data in persons_all] if persons_all else persons_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"persons_all": persons_all},
    }
    return res


async def get_persons_id(db: Session, id: int):

    query = db.query(models.Persons)
    query = query.filter(and_(models.Persons.id == id))

    persons_one = query.first()

    persons_one = (
        (
            persons_one.to_dict()
            if hasattr(persons_one, "to_dict")
            else vars(persons_one)
        )
        if persons_one
        else persons_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"persons_one": persons_one},
    }
    return res


async def post_persons(db: Session, raw_data: schemas.PostPersons):
    name: str = raw_data.name
    age: int = raw_data.age
    is_student: int = raw_data.is_student
    gpa: str = raw_data.gpa

    record_to_be_added = {
        "age": age,
        "gpa": gpa,
        "name": name,
        "is_student": is_student,
    }
    new_persons = models.Persons(**record_to_be_added)
    db.add(new_persons)
    db.commit()
    db.refresh(new_persons)
    persons_inserted_record = new_persons.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"persons_inserted_record": persons_inserted_record},
    }
    return res


async def put_persons_id(db: Session, raw_data: schemas.PutPersonsId):
    id: int = raw_data.id
    name: str = raw_data.name
    age: int = raw_data.age
    is_student: int = raw_data.is_student
    gpa: str = raw_data.gpa

    query = db.query(models.Persons)
    query = query.filter(and_(models.Persons.id == id))
    persons_edited_record = query.first()

    if persons_edited_record:
        for key, value in {
            "id": id,
            "age": age,
            "gpa": gpa,
            "name": name,
            "is_student": is_student,
        }.items():
            setattr(persons_edited_record, key, value)

        db.commit()
        db.refresh(persons_edited_record)

        persons_edited_record = (
            persons_edited_record.to_dict()
            if hasattr(persons_edited_record, "to_dict")
            else vars(persons_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"persons_edited_record": persons_edited_record},
    }
    return res


async def delete_persons_id(db: Session, id: int):

    query = db.query(models.Persons)
    query = query.filter(and_(models.Persons.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        persons_deleted = record_to_delete.to_dict()
    else:
        persons_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"persons_deleted": persons_deleted},
    }
    return res


async def get_addresses(db: Session):

    query = db.query(models.Addresses)

    addresses_all = query.all()
    addresses_all = (
        [new_data.to_dict() for new_data in addresses_all]
        if addresses_all
        else addresses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"addresses_all": addresses_all},
    }
    return res


async def get_addresses_id(db: Session, id: int):

    query = db.query(models.Addresses)
    query = query.filter(and_(models.Addresses.id == id))

    addresses_one = query.first()

    addresses_one = (
        (
            addresses_one.to_dict()
            if hasattr(addresses_one, "to_dict")
            else vars(addresses_one)
        )
        if addresses_one
        else addresses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"addresses_one": addresses_one},
    }
    return res


async def put_addresses_id(db: Session, raw_data: schemas.PutAddressesId):
    id: int = raw_data.id
    person_id: int = raw_data.person_id
    street: str = raw_data.street
    city: str = raw_data.city

    query = db.query(models.Addresses)
    query = query.filter(and_(models.Addresses.id == id))
    addresses_edited_record = query.first()

    if addresses_edited_record:
        for key, value in {
            "id": id,
            "city": city,
            "street": street,
            "person_id": person_id,
        }.items():
            setattr(addresses_edited_record, key, value)

        db.commit()
        db.refresh(addresses_edited_record)

        addresses_edited_record = (
            addresses_edited_record.to_dict()
            if hasattr(addresses_edited_record, "to_dict")
            else vars(addresses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"addresses_edited_record": addresses_edited_record},
    }
    return res


async def post_addresses(db: Session, raw_data: schemas.PostAddresses):
    person_id: int = raw_data.person_id
    street: str = raw_data.street
    city: str = raw_data.city

    record_to_be_added = {"city": city, "street": street, "person_id": person_id}
    new_addresses = models.Addresses(**record_to_be_added)
    db.add(new_addresses)
    db.commit()
    db.refresh(new_addresses)
    addresses_inserted_record = new_addresses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"addresses_inserted_record": addresses_inserted_record},
    }
    return res


async def delete_addresses_id(db: Session, id: int):

    query = db.query(models.Addresses)
    query = query.filter(and_(models.Addresses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        addresses_deleted = record_to_delete.to_dict()
    else:
        addresses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"addresses_deleted": addresses_deleted},
    }
    return res


async def get_courses_id(db: Session, id: int):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))

    courses_one = query.first()

    courses_one = (
        (
            courses_one.to_dict()
            if hasattr(courses_one, "to_dict")
            else vars(courses_one)
        )
        if courses_one
        else courses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_one": courses_one},
    }
    return res


async def delete_courses_id(db: Session, id: int):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        courses_deleted = record_to_delete.to_dict()
    else:
        courses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_deleted": courses_deleted},
    }
    return res


async def get_courses(db: Session):

    query = db.query(models.Courses)

    courses_all = query.all()
    courses_all = (
        [new_data.to_dict() for new_data in courses_all] if courses_all else courses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_all": courses_all},
    }
    return res


async def post_courses(db: Session, raw_data: schemas.PostCourses):
    name: str = raw_data.name

    record_to_be_added = {"name": name}
    new_courses = models.Courses(**record_to_be_added)
    db.add(new_courses)
    db.commit()
    db.refresh(new_courses)
    courses_inserted_record = new_courses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_inserted_record": courses_inserted_record},
    }
    return res


async def put_courses_id(db: Session, raw_data: schemas.PutCoursesId):
    id: int = raw_data.id
    name: str = raw_data.name

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))
    courses_edited_record = query.first()

    if courses_edited_record:
        for key, value in {"id": id, "name": name}.items():
            setattr(courses_edited_record, key, value)

        db.commit()
        db.refresh(courses_edited_record)

        courses_edited_record = (
            courses_edited_record.to_dict()
            if hasattr(courses_edited_record, "to_dict")
            else vars(courses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_edited_record": courses_edited_record},
    }
    return res


async def get_person_courses_id(db: Session, id: int):

    query = db.query(models.PersonCourses)
    query = query.filter(and_(models.PersonCourses.id == id))

    person_courses_one = query.first()

    person_courses_one = (
        (
            person_courses_one.to_dict()
            if hasattr(person_courses_one, "to_dict")
            else vars(person_courses_one)
        )
        if person_courses_one
        else person_courses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"person_courses_one": person_courses_one},
    }
    return res


async def put_person_courses_id(db: Session, raw_data: schemas.PutPersonCoursesId):
    id: int = raw_data.id
    person_id: int = raw_data.person_id
    course_id: int = raw_data.course_id

    query = db.query(models.PersonCourses)
    query = query.filter(and_(models.PersonCourses.id == id))
    person_courses_edited_record = query.first()

    if person_courses_edited_record:
        for key, value in {
            "id": id,
            "course_id": course_id,
            "person_id": person_id,
        }.items():
            setattr(person_courses_edited_record, key, value)

        db.commit()
        db.refresh(person_courses_edited_record)

        person_courses_edited_record = (
            person_courses_edited_record.to_dict()
            if hasattr(person_courses_edited_record, "to_dict")
            else vars(person_courses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"person_courses_edited_record": person_courses_edited_record},
    }
    return res


async def get_person_courses(db: Session):

    query = db.query(models.PersonCourses)

    person_courses_all = query.all()
    person_courses_all = (
        [new_data.to_dict() for new_data in person_courses_all]
        if person_courses_all
        else person_courses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"person_courses_all": person_courses_all},
    }
    return res


async def post_person_courses(db: Session, raw_data: schemas.PostPersonCourses):
    person_id: int = raw_data.person_id
    course_id: int = raw_data.course_id

    record_to_be_added = {"course_id": course_id, "person_id": person_id}
    new_person_courses = models.PersonCourses(**record_to_be_added)
    db.add(new_person_courses)
    db.commit()
    db.refresh(new_person_courses)
    person_courses_inserted_record = new_person_courses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"person_courses_inserted_record": person_courses_inserted_record},
    }
    return res


async def delete_person_courses_id(db: Session, id: int):

    query = db.query(models.PersonCourses)
    query = query.filter(and_(models.PersonCourses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        person_courses_deleted = record_to_delete.to_dict()
    else:
        person_courses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"person_courses_deleted": person_courses_deleted},
    }
    return res
