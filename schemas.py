from pydantic import BaseModel, EmailStr, Field

class BookBase(BaseModel):
    Book_Name: str
    Author_Name: str
    Price: float = Field(..., gt=0)
    Stock: int = Field(..., ge=0)

class BookCreate(BookBase):
    pass

class CustomerCreate(BaseModel):
    Customer_Name: str
    Email: EmailStr

class OrderCreate(BaseModel):
    Customer_ID: int
    Book_ID: int
    Quantity: int = Field(..., gt=0)