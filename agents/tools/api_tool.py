from agents import function_tool
from services.api_service import test_api
from traces.log import add_trace

@function_tool
def test_api_tool(service_name: str) -> dict:
    """
    Perform a diagnostic check on a specific API service (e.g., 'orders', 'refunds', 'tickets').
    Use this when the customer reports 500 errors, timeouts, or API failures.
    """
    add_trace("Step: 01 -> test_api_tool has been called", {"service_name": service_name})
    return test_api(service_name)
