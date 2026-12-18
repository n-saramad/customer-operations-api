import sys
from app.database import Base, engine, SessionLocal
from app.services.importer import import_customers


def main():
    filename = "data/customers.csv"
    if len(sys.argv) > 1:
        filename = sys.argv[1]
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        result = import_customers(db, filename)
    print(result)
    return 1 if result["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
