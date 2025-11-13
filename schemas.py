from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Customers(BaseModel):
    name: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None
    address: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadCustomers(BaseModel):
    name: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None
    address: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    customer_id: Optional[int]=None
    type: Optional[str]=None
    amount: Optional[float]=None
    transaction_date: Optional[datetime.date]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadTransactions(BaseModel):
    customer_id: Optional[int]=None
    type: Optional[str]=None
    amount: Optional[float]=None
    transaction_date: Optional[datetime.date]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostCustomers(BaseModel):
    name: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None
    address: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTransactions(BaseModel):
    customer_id: Optional[int]=None
    type: Optional[str]=None
    amount: Optional[Any]=None
    transaction_date: Optional[Any]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: Optional[int]=None
    customer_id: Optional[int]=None
    type: Optional[str]=None
    amount: Optional[Any]=None
    transaction_date: Optional[Any]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCustomersId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None
    address: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True

