from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Ticket, Customer
from schemas import TicketCreate, TicketResponse, TicketUpdate

router = APIRouter(prefix="/tickets",tags=["Tickets"])


# POST TICKETS--------------------------------------------

@router.post("/", response_model=TicketResponse)
def create_ticket(ticket: TicketCreate, db: Session = Depends(get_db)):

    customer = db.query(Customer).filter(
        Customer.id == ticket.customer_id
    ).first()

    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    new_ticket = Ticket(
        customer_id=ticket.customer_id,
        title=ticket.title,
        description=ticket.description,
        priority=ticket.priority,
        category=ticket.category,
        status="Open"
    )

    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)

    return new_ticket


# GET TICKETS-----------------------------------------------------------

@router.get("/", response_model=list[TicketResponse])
def get_tickets(db: Session = Depends(get_db)):

    return db.query(Ticket).all()

# GET TICKETS ID -----------------------------------------------------------

@router.get("/{ticket_id}", response_model=TicketResponse)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):

    ticket = db.query(Ticket).filter(
        Ticket.id == ticket_id
    ).first()

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    return ticket


# PUT TICKETS ID -----------------------------------------------

@router.put("/{ticket_id}", response_model=TicketResponse)
def update_ticket(
    ticket_id: int,
    updated_ticket: TicketUpdate,
    db: Session = Depends(get_db)
):

    ticket = db.query(Ticket).filter(
        Ticket.id == ticket_id
    ).first()

    if ticket.status == "Closed":
        raise HTTPException(
            status_code=400,
            detail="Closed Ticket Cannot Be Updated"
    )

    ticket.title = updated_ticket.title
    ticket.description = updated_ticket.description
    ticket.priority = updated_ticket.priority
    ticket.category = updated_ticket.category
    ticket.status = updated_ticket.status

    db.commit()
    db.refresh(ticket)

    return ticket


# DELETE TICKETS ID -------------------------------------------

@router.delete("/{ticket_id}")
def delete_ticket(
    ticket_id: int,
    db: Session = Depends(get_db)
):

    ticket = db.query(Ticket).filter(
        Ticket.id == ticket_id
    ).first()

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    db.delete(ticket)
    db.commit()

    return {
        "message": "Ticket deleted successfully"
    }


# SEARCH AND FILTERS --------------------------------------------


from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from models import Ticket
from database import get_db

# SEARCH TICKET BY TITLE -------------------------------------------

@router.get("/search")
def search_ticket(
    title: str,
    db: Session = Depends(get_db)
):

    tickets = db.query(Ticket).filter(
        Ticket.title.ilike(f"%{title}%")
    ).all()

    return tickets


# FILTER BY PRIORIITY ---------------------------------------

@router.get("/filter/priority")
def filter_priority(
    priority: str,
    db: Session = Depends(get_db)
):

    tickets = db.query(Ticket).filter(
        Ticket.priority == priority
    ).all()

    return tickets


# FILTER BY STATUS ------------------------------------------

@router.get("/filter/status")
def filter_status(
    status: str,
    db: Session = Depends(get_db)
):

    tickets = db.query(Ticket).filter(
        Ticket.status == status
    ).all()

    return tickets


#  VIEW ALL TICKETS OF ONE CUSTOMER -----------------------------------------

@router.get("/customers/{customer_id}/tickets")
def customer_tickets(
    customer_id: int,
    db: Session = Depends(get_db)
):

    tickets = db.query(Ticket).filter(
        Ticket.customer_id == customer_id
    ).all()

    return tickets


#  PAGINATION -------------------------------------------------------

@router.get("/")
def get_tickets(
    page: int = Query(1, ge=1),
    limit: int = Query(5, ge=1),
    db: Session = Depends(get_db)
):

    skip = (page - 1) * limit

    tickets = db.query(Ticket).offset(skip).limit(limit).all()

    return tickets