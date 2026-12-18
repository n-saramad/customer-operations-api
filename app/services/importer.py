import csv
from pydantic import ValidationError
from app.models import Customer
from app.schemas import CustomerInput

def import_customers(db, filename):
    customers = []
    errors = []
    with open(filename, encoding='utf-8-sig', newline='') as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames or not all(field in reader.fieldnames for field in ['name', 'city', 'amount']):
            return {'inserted': 0, 'errors': ['Missing required CSV columns']}
        for row in reader:
            try:
                data = CustomerInput(name=row['name'], city=row['city'], amount=row['amount'])
                customers.append(Customer(name=data.name, city=data.city, amount=data.amount))
            except ValidationError:
                errors.append(f'Invalid data on line {reader.line_num}')
    if errors:
        return {'inserted': 0, 'errors': errors}
    try:
        for customer in customers:
            db.add(customer)
        db.commit()
    except Exception:
        db.rollback()
        raise
    return {'inserted': len(customers), 'errors': []}

