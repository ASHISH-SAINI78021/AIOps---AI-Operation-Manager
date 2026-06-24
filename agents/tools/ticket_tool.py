from agents import function_tool
from services.ticket_service import createTicket
from traces.log import add_trace

@function_tool
def create_ticket_tool(title: str, description: str, userId: str, category: str) -> dict:
    """Create a ticket in the system"""
    add_trace("Step: 01 -> create_ticket_tool has been called", {"title": title, "description": description, "userId": userId, "category": category})
    print("Tool has been called")
    return createTicket(title, description, userId, category)

@function_tool
def get_tickets_tool(userId: str) -> list:
    """Get all tickets for a particular user"""
    add_trace("Step: 01 -> get_tickets_tool has been called", {"userId": userId})
    from services.ticket_service import get_tickets_by_user
    return get_tickets_by_user(userId)

@function_tool
def update_ticket_tool(ticketId: str, status: str) -> dict:
    """Update a ticket in the system"""
    add_trace("Step: 01 -> update_ticket_tool has been called", {"ticketId": ticketId, "status": status})
    from services.ticket_service import updateTicket
    return updateTicket(ticketId, status)