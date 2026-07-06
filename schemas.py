from pydantic import BaseModel, EmailStr

class Register(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: str


class Login(BaseModel):
    email: EmailStr
    password: str

# CUSTOMER CREATE SCHEMA--------------------------------------

from pydantic import BaseModel, EmailStr

class CustomerCreate(BaseModel):
    name: str
    email: EmailStr
    phone: str
    address: str

# CUSTOMER RESPONSE SCHEMA-------------------------------------------

class CustomerResponse(CustomerCreate):
    id: int

    class Config:
        from_attributes = True

#  CUSTOMER UPDATE SCHEMA--------------------------------------------

class CustomerUpdate(BaseModel):
    name: str
    email: EmailStr
    phone: str
    address: str

# TICKETS CREATE--------------------------------------------------------

class TicketCreate(BaseModel):
    customer_id: int
    title: str
    description: str
    priority: str
    category: str

# TICKET RESPONSE-------------------------------------------------------

class TicketResponse(TicketCreate):
    id: int
    status: str

    class Config:
        from_attributes = True

# TICKET UPDATE-------------------------------------------------------------

class TicketUpdate(BaseModel):
    title: str
    description: str
    priority: str
    category: str
    status: str