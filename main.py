
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="FWDS Customer Manager")

# Customer data storage
customers = {}

# Customer data model
class Customer(BaseModel):
    name: str
    city: str

# Home API
@app.get("/")
def home():
    return {"message": "Welcome to FWDS Customer API"}

# GET - View all customers
@app.get("/customers")
def get_customers():
    return customers

# GET - View a specific customer
@app.get("/customers/{customer_id}")
def get_customer(customer_id: int):
    if customer_id not in customers:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )
    return customers[customer_id]

# POST - Add a new customer
@app.post("/customers", status_code=201)
def add_customer(customer: Customer):
    customer_id = len(customers) + 1
    customers[customer_id] = customer.model_dump()

    return {
        "message": "Customer added successfully",
        "customer_id": customer_id,
        "customer": customers[customer_id]
    }

# PUT - Update an existing customer
@app.put("/customers/{customer_id}")
def update_customer(customer_id: int, customer: Customer):
    if customer_id not in customers:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    customers[customer_id] = customer.model_dump()

    return {
        "message": "Customer updated successfully",
        "customer": customers[customer_id]
    }
