from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import CustomerInput, CustomerOutput
from app.repositories import customers as crud

router = APIRouter(tags=["Customers"])

@router.get('/customers', response_model=list[CustomerOutput])
def customers(city: str = '', db: Session = Depends(get_db)):
    return crud.list_customers(db, city)

@router.get('/customers/{customer_id}', response_model=CustomerOutput)
def customer(customer_id: int, db: Session = Depends(get_db)):
    result = crud.get_customer(db, customer_id)
    if result is None:
        raise HTTPException(404, 'Customer not found')
    return result

@router.post('/customers', response_model=CustomerOutput, status_code=201)
def create(data: CustomerInput, db: Session = Depends(get_db)):
    return crud.create_customer(db, data)

@router.put('/customers/{customer_id}', response_model=CustomerOutput)
def update(customer_id: int, data: CustomerInput, db: Session = Depends(get_db)):
    result = crud.update_customer(db, customer_id, data)
    if result is None:
        raise HTTPException(404, 'Customer not found')
    return result

@router.delete('/customers/{customer_id}')
def delete(customer_id: int, db: Session = Depends(get_db)):
    if not crud.delete_customer(db, customer_id):
        raise HTTPException(404, 'Customer not found')
    return {'message': 'Customer deleted'}

