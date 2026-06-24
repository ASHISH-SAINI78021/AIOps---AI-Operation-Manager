from agents import function_tool
from services.refund_service import updateRefund, getRefund, createRefund
from services.ticket_service import createTicket
from traces.log import add_trace

@function_tool
def update_refund_tool(refundId: str, status: str) -> dict:
    """Update a refund in the system"""
    add_trace("Step: 01 -> update_refund_tool has been called", {"refundId": refundId, "status": status})
    return updateRefund(refundId, status)

@function_tool
def get_refund_tool(refundId: str) -> dict:
    """Get a refund from the system"""
    add_trace("Step: 01 -> get_refund_tool has been called", {"refundId": refundId})
    return getRefund(refundId)

@function_tool
def create_refund_tool(orderId: str, amount: float, reason: str) -> dict:
    """Create a refund in the system"""
    if amount > 1000:

        ticket = createTicket(
            title="High Value Refund Review",
            description=f"Refund request of ${amount}",
            userId="6a365556c9c3f1eb736da13a",
            category="payment"
        )

        return {
            "status": "MANUAL_REVIEW_REQUIRED",
            "ticket_id": ticket["ticket_id"],
            "message": "Refund exceeds approval limit."
        }
    add_trace("Step: 01 -> create_refund_tool has been called", {"orderId": orderId, "amount": amount, "reason": reason})
    return createRefund(orderId, amount, reason)

@function_tool
def issue_refund_tool(refundId: str) -> dict:
    """Issue a refund in the system"""
    add_trace("Step: 01 -> issue_refund_tool has been called", {"refundId": refundId})
    return updateRefund(refundId, "approved")

@function_tool
def get_refunds_by_user_tool(userId: str) -> list:
    """Get all refunds for a particular user"""
    add_trace("Step: 01 -> get_refunds_by_user_tool has been called", {"userId": userId})
    from services.refund_service import get_refunds_by_user
    return get_refunds_by_user(userId)