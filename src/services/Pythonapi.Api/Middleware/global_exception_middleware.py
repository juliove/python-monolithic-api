"""
Middleware that catches unhandled exceptions and returns a structured JSON error response.
Centralizes exception-to-HTTP-status mapping so controllers don't need individual try/catch blocks.
"""
import logging
from typing import Callable
from fastapi import Request, Response, HTTPException
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware


class GlobalExceptionMiddleware(BaseHTTPMiddleware):
    """
    Middleware that catches unhandled exceptions and returns a structured JSON error response.
    Centralizes exception-to-HTTP-status mapping so controllers don't need individual try/catch blocks.
    """
    
    def __init__(self, app: Callable):
        """
        Initializes a new instance of GlobalExceptionMiddleware class.
        
        Args:
            app: The next middleware in the pipeline.
        """
        super().__init__(app)
        self._logger = logging.getLogger(__name__)
    
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        """
        Invokes the middleware, catching any unhandled exceptions from downstream middleware and controllers.
        
        Args:
            request: The HTTP context for the current request.
            call_next: The next middleware in the pipeline.
            
        Returns:
            HTTP response.
        """
        try:
            return await call_next(request)
        except HTTPException:
            # FastAPI HTTP exceptions are already handled properly
            raise
        except Exception as ex:
            self._logger.error(f"Unhandled exception for {request.method} {request.url.path}: {str(ex)}")
            return await self._handle_exception_async(request, ex)
    
    async def _handle_exception_async(self, request: Request, exception: Exception) -> JSONResponse:
        """
        Maps exception types to HTTP status codes and writes a structured JSON error response.
        
        Args:
            request: The HTTP context for the current request.
            exception: The caught exception.
            
        Returns:
            JSON response with error details.
        """
        # Map exception types to HTTP status codes
        if hasattr(exception, 'status_code'):
            status_code = exception.status_code
            message = str(exception)
        elif "not found" in str(exception).lower():
            status_code = 404
            message = "Resource not found"
        elif "validation" in str(exception).lower():
            status_code = 400
            message = str(exception)
        elif "unauthorized" in str(exception).lower():
            status_code = 401
            message = "Unauthorized access"
        elif "invalid" in str(exception).lower():
            status_code = 400
            message = str(exception)
        else:
            status_code = 500
            message = "An unexpected error occurred."
        
        response_data = {
            "error": message,
            "statusCode": status_code,
            "path": request.url.path,
            "method": request.method
        }
        
        return JSONResponse(
            status_code=status_code,
            content=response_data
        )
