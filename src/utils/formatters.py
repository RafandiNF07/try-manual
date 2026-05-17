"""Response formatting utilities"""

from typing import Any, Dict


def success_response(data: Any, message: str = "Success") -> Dict:
    """Format success response"""
    return {"status": "success", "message": message, "data": data}


def error_response(message: str, error_code: str = "ERROR") -> Dict:
    """Format error response"""
    return {"status": "error", "message": message, "error_code": error_code}
