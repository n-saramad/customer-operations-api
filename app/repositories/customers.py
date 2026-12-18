from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models import Customer
from app.schemas import CustomerInput


def list_customers(db: Session, city: str = ""):
    query = select(Customer).order_by(Customer.id)
    if city:
        query = query.where(Customer.city == city)
    return db.scalars(query).all()


def get_customer(db: Session, customer_id: int):
    return db.get(Customer, customer_id)


def create_customer(db: Session, data: CustomerInput):
    customer = Customer(name=data.name, city=data.city, amount=data.amount)
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return customer


def update_customer(db: Session, customer_id: int, data: CustomerInput):
    customer = get_customer(db, customer_id)
    if customer is None:
        return None
    customer.name = data.name
    customer.city = data.city
    customer.amount = data.amount
    db.commit()
    db.refresh(customer)
    return customer


def delete_customer(db: Session, customer_id: int):
    customer = get_customer(db, customer_id)
    if customer is None:
        return False
    db.delete(customer)
    db.commit()
    return True
