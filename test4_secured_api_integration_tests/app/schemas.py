from pydantic import BaseModel, EmailStr, ConfigDict


# Create customer
class CustomerCreate(BaseModel):
    name: str
    email: EmailStr


# Update customer
class CustomerUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None


# Customer response
class CustomerOut(BaseModel):
    id: int
    name: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)