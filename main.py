from fastapi import FastAPI, Depends
from database import engine
from models import Base
from sqlalchemy.orm import Session

from database import get_db
from models import User
from schemas import Register
from utils import hash_password

from customer import router as customer_router
from ticket import router as ticket_router
from assignment import router as assignment_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(customer_router)
app.include_router(ticket_router)
app.include_router(assignment_router)



# REGISTER API----------------------------------------------------

@app.post("/auth/register")

def register(user: Register, db: Session = Depends(get_db)):

    db_user = User(
        name=user.name,
        email=user.email,
        password=hash_password(user.password),
        role=user.role
    )

    db.add(db_user)

    db.commit()

    return {
        "message": "User Registered"
    }


# LOGIN API-----------------------------------------------------
from schemas import Login
from utils import verify_password
from auth import create_access_token


@app.post("/auth/login")

def login(user: Login, db: Session = Depends(get_db)):

    db_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not db_user:
        return {
            "message": "Invalid Email"
        }

    if not verify_password(
        user.password,
        db_user.password
    ):
        return {
            "message": "Wrong Password"
        }

    token = create_access_token(
        {
            "sub": db_user.email,
            "role": db_user.role
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }