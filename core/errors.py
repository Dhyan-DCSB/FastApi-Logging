from fastapi import Request, status
from fastapi.responses import JSONResponse
from fastapi.exception_handlers import RequestValidationError
from core.log_config import logger


async def validation_exception_handler(request: Request, exc: RequestValidationError):
    logger.warning(f"Validation error for request {request.url}: {exc.errors()}")
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "status": "error",
            "code": status.HTTP_422_UNPROCESSABLE_ENTITY,
            "message": "Validation Error",
            "details": exc.errors(),
        },
    )
