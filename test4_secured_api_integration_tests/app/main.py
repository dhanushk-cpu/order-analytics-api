from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from .database import Base, engine, get_db
from .models import Customer
from .schemas import CustomerCreate, CustomerUpdate, CustomerOut
from .auth import verify_api_key

app = FastAPI(title="Secured Customer API")

# Create database tables
Base.metadata.create_all(bind=engine)


@app.post("/customers", response_model=CustomerOut,
          dependencies=[Depends(verify_api_key)])
def create_customer(data: CustomerCreate, db: Session = Depends(get_db)):

    customer = Customer(name=data.name, email=data.email)

    db.add(customer)

    try:
        db.commit()
        db.refresh(customer)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Email already exists")

    return customer


@app.get("/customers", response_model=list[CustomerOut],
         dependencies=[Depends(verify_api_key)])
def get_customers(
    page: int = Query(1, ge=1),
    per_page: int = Query(5, ge=1, le=100),
    db: Session = Depends(get_db)
):
    offset = (page - 1) * per_page

    return db.query(Customer).offset(offset).limit(per_page).all()


@app.get("/customers/{customer_id}", response_model=CustomerOut,
         dependencies=[Depends(verify_api_key)])
def get_customer(customer_id: int, db: Session = Depends(get_db)):

    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    return customer


@app.put("/customers/{customer_id}", response_model=CustomerOut,
         dependencies=[Depends(verify_api_key)])
def update_customer(
    customer_id: int,
    data: CustomerUpdate,
    db: Session = Depends(get_db)
):
    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(customer, key, value)

    try:
        db.commit()
        db.refresh(customer)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Email already exists")

    return customer


@app.delete("/customers/{customer_id}",
            dependencies=[Depends(verify_api_key)])
def delete_customer(customer_id: int, db: Session = Depends(get_db)):

    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    db.delete(customer)
    db.commit()

    return {"message": "Customer deleted successfully"}