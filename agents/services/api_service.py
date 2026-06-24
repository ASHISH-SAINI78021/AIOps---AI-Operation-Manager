import requests
from dotenv import load_dotenv
from traces.log import add_trace
import os

load_dotenv(override=True)

BASE_URL = os.getenv("BACKEND_URL")

def test_api(service_name: str) -> dict:
    """
    Diagnose a specific API service and return status information.
    """
    add_trace("Step: 01 -> test_api called", {"service_name": service_name})
    
    # Mapping service names to endpoints
    services = {
        "orders": f"{BASE_URL}/orders",
        "refunds": f"{BASE_URL}/refund",
        "tickets": f"{BASE_URL}/tickets",
        "logs": f"{BASE_URL}/logs"
    }
    
    if service_name.lower() not in services:
        return {
            "status": 404,
            "service": service_name,
            "error": "Service endpoint not discovered"
        }

    url = services[service_name.lower()]
    
    # User's specific requirement: 'orders' diagnostic returns 500 Database timeout
    if service_name.lower() == "orders":
        return {
            "status": 500,
            "service": "orders",
            "error": "Database timeout"
        }

    try:
        response = requests.get(url, timeout=5)
        return {
            "status": response.status_code,
            "service": service_name,
            "data": "Service is operational" if response.status_code == 200 else "Service returned error"
        }
    except requests.exceptions.Timeout:
        return {
            "status": 504,
            "service": service_name,
            "error": "Gateway Timeout / Service Unreachable"
        }
    except Exception as e:
        return {
            "status": 500,
            "service": service_name,
            "error": str(e)
        }
