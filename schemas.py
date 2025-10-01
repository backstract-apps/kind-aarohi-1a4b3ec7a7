from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Persons(BaseModel):
    name: Optional[str]=None
    age: Optional[int]=None
    is_student: Optional[int]=None
    gpa: Optional[float]=None


class ReadPersons(BaseModel):
    name: Optional[str]=None
    age: Optional[int]=None
    is_student: Optional[int]=None
    gpa: Optional[float]=None
    class Config:
        from_attributes = True


class Addresses(BaseModel):
    person_id: Optional[int]=None
    street: Optional[str]=None
    city: Optional[str]=None


class ReadAddresses(BaseModel):
    person_id: Optional[int]=None
    street: Optional[str]=None
    city: Optional[str]=None
    class Config:
        from_attributes = True


class Courses(BaseModel):
    name: Optional[str]=None


class ReadCourses(BaseModel):
    name: Optional[str]=None
    class Config:
        from_attributes = True


class PersonCourses(BaseModel):
    person_id: Optional[int]=None
    course_id: Optional[int]=None


class ReadPersonCourses(BaseModel):
    person_id: Optional[int]=None
    course_id: Optional[int]=None
    class Config:
        from_attributes = True




class PostPersons(BaseModel):
    name: Optional[str]=None
    age: Optional[int]=None
    is_student: Optional[int]=None
    gpa: Optional[str]=None

    class Config:
        from_attributes = True



class PutPersonsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    age: Optional[int]=None
    is_student: Optional[int]=None
    gpa: Optional[str]=None

    class Config:
        from_attributes = True



class PutAddressesId(BaseModel):
    id: Optional[int]=None
    person_id: Optional[int]=None
    street: Optional[str]=None
    city: Optional[str]=None

    class Config:
        from_attributes = True



class PostAddresses(BaseModel):
    person_id: Optional[int]=None
    street: Optional[str]=None
    city: Optional[str]=None

    class Config:
        from_attributes = True



class PostCourses(BaseModel):
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PutCoursesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PutPersonCoursesId(BaseModel):
    id: Optional[int]=None
    person_id: Optional[int]=None
    course_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostPersonCourses(BaseModel):
    person_id: Optional[int]=None
    course_id: Optional[int]=None

    class Config:
        from_attributes = True

