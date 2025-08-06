from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Contacts(BaseModel):
    name: Optional[str]=None
    phone_number: Optional[str]=None
    email_address: Optional[str]=None
    company_id: Optional[int]=None


class ReadContacts(BaseModel):
    name: Optional[str]=None
    phone_number: Optional[str]=None
    email_address: Optional[str]=None
    company_id: Optional[int]=None
    class Config:
        from_attributes = True


class Companies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None


class ReadCompanies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    class Config:
        from_attributes = True


class Interactions(BaseModel):
    type: Optional[str]=None
    details: Optional[str]=None
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    employee_id: Optional[int]=None


class ReadInteractions(BaseModel):
    type: Optional[str]=None
    details: Optional[str]=None
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    employee_id: Optional[int]=None
    class Config:
        from_attributes = True


class Opportunities(BaseModel):
    item_selling: Optional[str]=None
    value: Optional[float]=None
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    employee_id: Optional[int]=None


class ReadOpportunities(BaseModel):
    item_selling: Optional[str]=None
    value: Optional[float]=None
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    employee_id: Optional[int]=None
    class Config:
        from_attributes = True


class Employees(BaseModel):
    name: Optional[str]=None


class ReadEmployees(BaseModel):
    name: Optional[str]=None
    class Config:
        from_attributes = True




class PostContacts(BaseModel):
    name: Optional[str]=None
    phone_number: Optional[str]=None
    email_address: Optional[str]=None
    company_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutContactsContactId(BaseModel):
    contact_id: Optional[int]=None
    name: Optional[str]=None
    phone_number: Optional[str]=None
    email_address: Optional[str]=None
    company_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostCompanies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None

    class Config:
        from_attributes = True



class PutCompaniesCompanyId(BaseModel):
    company_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None

    class Config:
        from_attributes = True



class PostInteractions(BaseModel):
    type: Optional[str]=None
    details: Optional[str]=None
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    employee_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutInteractionsInteractionId(BaseModel):
    interaction_id: Optional[int]=None
    type: Optional[str]=None
    details: Optional[str]=None
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    employee_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostOpportunities(BaseModel):
    item_selling: Optional[str]=None
    value: Optional[Any]=None
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    employee_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutOpportunitiesOpportunityId(BaseModel):
    opportunity_id: Optional[int]=None
    item_selling: Optional[str]=None
    value: Optional[Any]=None
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    employee_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostEmployees(BaseModel):
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmployeesEmployeeId(BaseModel):
    employee_id: Optional[int]=None
    name: Optional[str]=None

    class Config:
        from_attributes = True

