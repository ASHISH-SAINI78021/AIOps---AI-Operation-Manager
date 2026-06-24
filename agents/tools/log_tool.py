from agents import function_tool
from services.log_service import log_message, get_logs
from traces.log import add_trace

@function_tool(strict_mode=False)
def log_message_tool(message: str, data: dict) -> dict:
    """Log a message in the system"""
    add_trace("Step: 01 -> log_message_tool has been called", {"message": message, "data": data})
    return log_message(message, data)

@function_tool
def get_logs_tool() -> list:
    """Get all logs from the system"""
    add_trace("Step: 01 -> get_logs_tool has been called")
    return get_logs()