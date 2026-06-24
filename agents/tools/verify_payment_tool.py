from agents import function_tool
from services.refund_service import getRefund
from traces.log import add_trace

@function_tool
def verify_payment_tool(refundId: str) -> dict:
    """Verify payment status for a refund"""
    add_trace("Step: 01 -> verify_payment_tool has been called", {"refundId": refundId})
    refund = getRefund(refundId)
    if refund.get("success"):
        add_trace("Step: 02 -> Refund Fetched Successfully", {"refund": refund})
    else:
        add_trace("Step: 02 -> Refund Fetch Failed", {"refund": refund})
    return {
        "success": refund.get("success"),
        "refundId": refundId,
        "payment_status": refund.get("status"),
        "amount": refund.get("amount")
    }