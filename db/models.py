from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, Enum
from sqlalchemy.orm import declarative_base
from sqlalchemy.sql import func
from .postgres import db

# Using SQLAlchemy declarative model linked to Flask-SQLAlchemy db.Model

class Order(db.Model):
    __tablename__ = 'orders'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(100), nullable=False)
    items = db.Column(db.String, nullable=False)  # JSON stringified list of items
    total_amount = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(50), default='PLACED')
    fulfillment_type = db.Column(db.String(50))  # home_delivery/store_pickup
    created_at = db.Column(db.DateTime, default=func.now())
    updated_at = db.Column(db.DateTime, default=func.now(), onupdate=func.now())

class Payment(db.Model):
    __tablename__ = 'payments'

    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('orders.id'), nullable=False)
    transaction_id = db.Column(db.String(100), nullable=False, unique=True)
    status = db.Column(db.String(50), default='PENDING')
    amount = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=func.now())
    updated_at = db.Column(db.DateTime, default=func.now(), onupdate=func.now())