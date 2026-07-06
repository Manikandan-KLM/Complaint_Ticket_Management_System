from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Ticket, User

router = APIRouter(prefix="/assignments",tags=["Assignment"])


# POST TICKET ID ASSIGN AGENT ID--------------------------------

@router.post("/tickets/{ticket_id}/assign/{agent_id}")
def assign_ticket(
    ticket_id: int,
    agent_id: int,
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

    agent = db.query(User).filter(
        User.id == agent_id,
        User.role == "Support Agent"
    ).first()

    if agent is None:
        raise HTTPException(
            status_code=404,
            detail="Support Agent not found"
        )

    ticket.assigned_agent_id = agent_id

    db.commit()

    return {
        "message": "Ticket Assigned Successfully"
    }


# GET ASSIGN TICKETS ------------------------------------------------

@router.get("/agents/{agent_id}/tickets")
def get_agent_tickets(
    agent_id: int,
    db: Session = Depends(get_db)
):

    tickets = db.query(Ticket).filter(
        Ticket.assigned_agent_id == agent_id
    ).all()

    return tickets