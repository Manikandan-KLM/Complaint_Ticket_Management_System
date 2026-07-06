from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)

    email = Column(String, unique=True)

    password = Column(String)

    role = Column(String)

    assigned_tickets = relationship("Ticket",back_populates="agent")



# CUSTOMER TABLE CREATE--------------------------------------------

class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)

    email = Column(String, unique=True, nullable=False)

    phone = Column(String)

    address = Column(String)

    tickets = relationship("Ticket", back_populates="customer")



# TICKETS MODEL----------------------------------------------------------


class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)

    customer_id = Column(Integer, ForeignKey("customers.id"))
    
    assigned_agent_id = Column(Integer,ForeignKey("users.id"),nullable=True)

    title = Column(String, nullable=False)

    description = Column(String)

    priority = Column(String)

    category = Column(String)

    status = Column(String, default="Open")

    customer = relationship("Customer", back_populates="tickets")

    agent = relationship("User",back_populates="assigned_tickets")

    