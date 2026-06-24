from agents import function_tool
from services.order_service import get_orders_by_user
from services.refund_service import get_refunds_by_user
from services.ticket_service import get_tickets_by_user
from traces.log import add_trace

@function_tool
def get_customer_history_tool(userId: str) -> dict:
    """
    Fetch customer history and return a summarized view
    that agents can use for decision making.
    """
    add_trace("Step: 01 -> get_customer_history_tool has been called", {"userId": userId})
    orders = get_orders_by_user(userId)
    refunds = get_refunds_by_user(userId)
    tickets = get_tickets_by_user(userId)
    
    total_orders = len(orders)
    total_refunds = len(refunds)
    total_tickets = len(tickets)

    open_tickets = [
        ticket for ticket in tickets if ticket.get("status", "").lower() == "open"
    ]

    risk_score = 0

    if total_refunds > 5:
        risk_score += 40

    if total_tickets > 10:
        risk_score += 20

    if total_orders > 20:
        risk_score -= 10

    customer_tier = "LOW_RISK"

    if risk_score >= 50:
        customer_tier = "HIGH_RISK"
    elif risk_score >= 20:
        customer_tier = "MEDIUM_RISK"

    summary = {
        "userId": userId,
        "total_orders": total_orders,
        "total_refunds": total_refunds,
        "total_tickets": total_tickets,
        "open_tickets": len(open_tickets),
        "risk_score": risk_score,
        "customer_tier": customer_tier
    }

    add_trace(
        "Step: 02 -> Customer history generated",
        summary
    )

    return {
        "summary": summary,
        "orders": orders,
        "refunds": refunds,
        "tickets": tickets
    }

