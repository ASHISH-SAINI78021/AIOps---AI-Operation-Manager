from agents import function_tool
from services.order_service import getOrder, updateOrder
from traces.log import add_trace

@function_tool
def get_order_tool(orderId: str) -> dict:
    """Get an order from the system"""
    add_trace("Step: 01 -> get_order_tool has been called", {"orderId": orderId})
    return getOrder(orderId)

@function_tool
def update_order_tool(orderId: str, status: str) -> dict:
    """Update an order in the system"""
    add_trace("Step: 01 -> update_order_tool has been called", {"orderId": orderId, "status": status})
    return updateOrder(orderId, status)

@function_tool
def verify_payment_tool(orderId: str) -> dict:
    """Verify payment status for an order"""
    add_trace("Step: 01 -> verify_payment_tool has been called", {"orderId": orderId})
    return getOrder(orderId)

@function_tool
def get_orders_by_user_tool(userId: str) -> list:
    """Get all orders for a particular user"""
    add_trace("Step: 01 -> get_orders_by_user_tool has been called", {"userId": userId})
    from services.order_service import get_orders_by_user
    return get_orders_by_user(userId)