from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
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
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_products(request: Request, db: Session):

    query = db.query(models.Products)

    products_all = query.all()
    products_all = (
        [new_data.to_dict() for new_data in products_all]
        if products_all
        else products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_all": products_all},
    }
    return res


async def get_products_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    products_one = query.first()

    products_one = (
        (
            products_one.to_dict()
            if hasattr(products_one, "to_dict")
            else vars(products_one)
        )
        if products_one
        else products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_one": products_one},
    }
    return res


async def post_products(
    request: Request,
    db: Session,
    raw_data: schemas.PostProducts,
):
    name: str = raw_data.name
    category: str = raw_data.category
    price: float = raw_data.price
    stock_qty: Union[int, float] = raw_data.stock_qty
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "price": price,
        "category": category,
        "stock_qty": stock_qty,
        "created_at_dt": created_at_dt,
    }
    new_products = models.Products(**record_to_be_added)
    db.add(new_products)
    db.commit()
    # db.refresh(new_products)
    products_inserted_record = new_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_inserted_record": products_inserted_record},
    }
    return res


async def put_products_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProductsId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    category: str = raw_data.category
    price: float = raw_data.price
    stock_qty: Union[int, float] = raw_data.stock_qty
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))
    products_edited_record = query.first()

    if products_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "price": price,
            "category": category,
            "stock_qty": stock_qty,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(products_edited_record, key, value)

        db.commit()

        # db.refresh(products_edited_record)

        products_edited_record = (
            products_edited_record.to_dict()
            if hasattr(products_edited_record, "to_dict")
            else vars(products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_edited_record": products_edited_record},
    }
    return res


async def delete_products_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        products_deleted = record_to_delete.to_dict()
    else:
        products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_deleted": products_deleted},
    }
    return res


async def get_transaction_items(request: Request, db: Session):

    query = db.query(models.TransactionItems)

    transaction_items_all = query.all()
    transaction_items_all = (
        [new_data.to_dict() for new_data in transaction_items_all]
        if transaction_items_all
        else transaction_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transaction_items_all": transaction_items_all},
    }
    return res


async def get_transaction_items_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.TransactionItems)
    query = query.filter(and_(models.TransactionItems.id == id))

    transaction_items_one = query.first()

    transaction_items_one = (
        (
            transaction_items_one.to_dict()
            if hasattr(transaction_items_one, "to_dict")
            else vars(transaction_items_one)
        )
        if transaction_items_one
        else transaction_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transaction_items_one": transaction_items_one},
    }
    return res


async def post_transaction_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostTransactionItems,
):
    transaction_id: Union[int, float] = raw_data.transaction_id
    product_id: Union[int, float] = raw_data.product_id
    slot_id: Union[int, float] = raw_data.slot_id
    quantity: Union[int, float] = raw_data.quantity
    qr_code: str = raw_data.qr_code

    record_to_be_added = {
        "qr_code": qr_code,
        "slot_id": slot_id,
        "quantity": quantity,
        "product_id": product_id,
        "transaction_id": transaction_id,
    }
    new_transaction_items = models.TransactionItems(**record_to_be_added)
    db.add(new_transaction_items)
    db.commit()
    # db.refresh(new_transaction_items)
    transaction_items_inserted_record = new_transaction_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "transaction_items_inserted_record": transaction_items_inserted_record
        },
    }
    return res


async def put_transaction_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTransactionItemsId,
):
    id: Union[int, float] = raw_data.id
    transaction_id: Union[int, float] = raw_data.transaction_id
    product_id: Union[int, float] = raw_data.product_id
    slot_id: Union[int, float] = raw_data.slot_id
    quantity: Union[int, float] = raw_data.quantity
    qr_code: str = raw_data.qr_code

    query = db.query(models.TransactionItems)
    query = query.filter(and_(models.TransactionItems.id == id))
    transaction_items_edited_record = query.first()

    if transaction_items_edited_record:
        for key, value in {
            "id": id,
            "qr_code": qr_code,
            "slot_id": slot_id,
            "quantity": quantity,
            "product_id": product_id,
            "transaction_id": transaction_id,
        }.items():
            setattr(transaction_items_edited_record, key, value)

        db.commit()

        # db.refresh(transaction_items_edited_record)

        transaction_items_edited_record = (
            transaction_items_edited_record.to_dict()
            if hasattr(transaction_items_edited_record, "to_dict")
            else vars(transaction_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transaction_items_edited_record": transaction_items_edited_record},
    }
    return res


async def delete_transaction_items_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.TransactionItems)
    query = query.filter(and_(models.TransactionItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        transaction_items_deleted = record_to_delete.to_dict()
    else:
        transaction_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transaction_items_deleted": transaction_items_deleted},
    }
    return res


async def get_transactions(request: Request, db: Session):

    query = db.query(models.Transactions)

    transactions_all = query.all()
    transactions_all = (
        [new_data.to_dict() for new_data in transactions_all]
        if transactions_all
        else transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_all": transactions_all},
    }
    return res


async def get_transactions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    transactions_one = query.first()

    transactions_one = (
        (
            transactions_one.to_dict()
            if hasattr(transactions_one, "to_dict")
            else vars(transactions_one)
        )
        if transactions_one
        else transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_one": transactions_one},
    }
    return res


async def post_transactions(
    request: Request,
    db: Session,
    raw_data: schemas.PostTransactions,
):
    user_id: Union[int, float] = raw_data.user_id
    total_amount: float = raw_data.total_amount
    payment_method: str = raw_data.payment_method
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "total_amount": total_amount,
        "created_at_dt": created_at_dt,
        "payment_method": payment_method,
    }
    new_transactions = models.Transactions(**record_to_be_added)
    db.add(new_transactions)
    db.commit()
    # db.refresh(new_transactions)
    transactions_inserted_record = new_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_inserted_record": transactions_inserted_record},
    }
    return res


async def put_transactions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTransactionsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    total_amount: float = raw_data.total_amount
    payment_method: str = raw_data.payment_method
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))
    transactions_edited_record = query.first()

    if transactions_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "total_amount": total_amount,
            "created_at_dt": created_at_dt,
            "payment_method": payment_method,
        }.items():
            setattr(transactions_edited_record, key, value)

        db.commit()

        # db.refresh(transactions_edited_record)

        transactions_edited_record = (
            transactions_edited_record.to_dict()
            if hasattr(transactions_edited_record, "to_dict")
            else vars(transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_edited_record": transactions_edited_record},
    }
    return res


async def delete_transactions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        transactions_deleted = record_to_delete.to_dict()
    else:
        transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_deleted": transactions_deleted},
    }
    return res


async def get_activity_slots(request: Request, db: Session):

    query = db.query(models.ActivitySlots)

    activity_slots_all = query.all()
    activity_slots_all = (
        [new_data.to_dict() for new_data in activity_slots_all]
        if activity_slots_all
        else activity_slots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activity_slots_all": activity_slots_all},
    }
    return res


async def get_activity_slots_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ActivitySlots)
    query = query.filter(and_(models.ActivitySlots.id == id))

    activity_slots_one = query.first()

    activity_slots_one = (
        (
            activity_slots_one.to_dict()
            if hasattr(activity_slots_one, "to_dict")
            else vars(activity_slots_one)
        )
        if activity_slots_one
        else activity_slots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activity_slots_one": activity_slots_one},
    }
    return res


async def post_activity_slots(
    request: Request,
    db: Session,
    raw_data: schemas.PostActivitySlots,
):
    product_id: Union[int, float] = raw_data.product_id
    slot_time_dt: str = convert_to_datetime(raw_data.slot_time_dt)
    capacity: Union[int, float] = raw_data.capacity
    current_count: Union[int, float] = raw_data.current_count
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "capacity": capacity,
        "product_id": product_id,
        "slot_time_dt": slot_time_dt,
        "created_at_dt": created_at_dt,
        "current_count": current_count,
    }
    new_activity_slots = models.ActivitySlots(**record_to_be_added)
    db.add(new_activity_slots)
    db.commit()
    # db.refresh(new_activity_slots)
    activity_slots_inserted_record = new_activity_slots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activity_slots_inserted_record": activity_slots_inserted_record},
    }
    return res


async def put_activity_slots_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutActivitySlotsId,
):
    id: Union[int, float] = raw_data.id
    product_id: Union[int, float] = raw_data.product_id
    slot_time_dt: str = convert_to_datetime(raw_data.slot_time_dt)
    capacity: Union[int, float] = raw_data.capacity
    current_count: Union[int, float] = raw_data.current_count
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ActivitySlots)
    query = query.filter(and_(models.ActivitySlots.id == id))
    activity_slots_edited_record = query.first()

    if activity_slots_edited_record:
        for key, value in {
            "id": id,
            "capacity": capacity,
            "product_id": product_id,
            "slot_time_dt": slot_time_dt,
            "created_at_dt": created_at_dt,
            "current_count": current_count,
        }.items():
            setattr(activity_slots_edited_record, key, value)

        db.commit()

        # db.refresh(activity_slots_edited_record)

        activity_slots_edited_record = (
            activity_slots_edited_record.to_dict()
            if hasattr(activity_slots_edited_record, "to_dict")
            else vars(activity_slots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activity_slots_edited_record": activity_slots_edited_record},
    }
    return res


async def delete_activity_slots_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.ActivitySlots)
    query = query.filter(and_(models.ActivitySlots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        activity_slots_deleted = record_to_delete.to_dict()
    else:
        activity_slots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activity_slots_deleted": activity_slots_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res
