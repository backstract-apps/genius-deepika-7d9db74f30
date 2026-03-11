from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    name: Optional[str]=None
    category: Optional[str]=None
    price: Optional[float]=None
    stock_qty: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadProducts(BaseModel):
    name: Optional[str]=None
    category: Optional[str]=None
    price: Optional[float]=None
    stock_qty: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    total_amount: Optional[float]=None
    payment_method: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTransactions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    total_amount: Optional[float]=None
    payment_method: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class TransactionItems(BaseModel):
    transaction_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    slot_id: Optional[Union[int, float]]=None
    quantity: Optional[Union[int, float]]=None
    qr_code: Optional[str]=None


class ReadTransactionItems(BaseModel):
    transaction_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    slot_id: Optional[Union[int, float]]=None
    quantity: Optional[Union[int, float]]=None
    qr_code: Optional[str]=None
    class Config:
        from_attributes = True


class ActivitySlots(BaseModel):
    product_id: Optional[Union[int, float]]=None
    slot_time_dt: Optional[Any]=None
    capacity: Optional[Union[int, float]]=None
    current_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadActivitySlots(BaseModel):
    product_id: Optional[Union[int, float]]=None
    slot_time_dt: Optional[Any]=None
    capacity: Optional[Union[int, float]]=None
    current_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostProducts(BaseModel):
    name: Optional[str]=None
    category: Optional[str]=None
    price: Optional[Any]=None
    stock_qty: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    category: Optional[str]=None
    price: Optional[Any]=None
    stock_qty: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTransactionItems(BaseModel):
    transaction_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    slot_id: Optional[Union[int, float]]=None
    quantity: Optional[Union[int, float]]=None
    qr_code: Optional[str]=None

    class Config:
        from_attributes = True



class PutTransactionItemsId(BaseModel):
    id: Union[int, float] = Field(...)
    transaction_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    slot_id: Optional[Union[int, float]]=None
    quantity: Optional[Union[int, float]]=None
    qr_code: Optional[str]=None

    class Config:
        from_attributes = True



class PostTransactions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    total_amount: Optional[Any]=None
    payment_method: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    total_amount: Optional[Any]=None
    payment_method: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostActivitySlots(BaseModel):
    product_id: Optional[Union[int, float]]=None
    slot_time_dt: Optional[str]=None
    capacity: Optional[Union[int, float]]=None
    current_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutActivitySlotsId(BaseModel):
    id: Union[int, float] = Field(...)
    product_id: Optional[Union[int, float]]=None
    slot_time_dt: Optional[str]=None
    capacity: Optional[Union[int, float]]=None
    current_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTransactionItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_transaction_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTransactionItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transaction_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetActivitySlotsIdQueryParams(BaseModel):
    """Query parameter validation for get_activity_slots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteActivitySlotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_activity_slots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
