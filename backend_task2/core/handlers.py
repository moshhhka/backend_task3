import traceback

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

from core.exceptions import AppException, ErrorCode


def register_exception_handlers(app: FastAPI):
    @app.exception_handler(AppException)
    async def app_exception_handler(request: Request, exc: AppException):
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": exc.detail},
            headers=get_error_headers(exc.status_code),
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        errors = []
        for error in exc.errors():
            field = ".".join(str(loc) for loc in error["loc"][1:])
            errors.append(
                {
                    "code": ErrorCode.VALIDATION_ERROR.value,
                    "message": error["msg"],
                    "field": field if field else None,
                    "details": {"type": error["type"]},
                }
            )

        return JSONResponse(
            status_code=422,
            content={"errors": errors},
            headers=get_error_headers(422),
        )

    @app.exception_handler(IntegrityError)
    async def integrity_error_handler(request: Request, exc: IntegrityError):
        return JSONResponse(
            status_code=400,
            content={
                "error": {
                    "code": ErrorCode.USER_ALREADY_EXISTS.value,
                    "message": "Resource with these attributes already exists",
                    "field": None,
                    "details": {"constraint": str(exc.orig)},
                }
            },
            headers=get_error_headers(400),
        )

    @app.exception_handler(Exception)
    async def unexpected_exception_handler(request: Request, exc: Exception):
        return JSONResponse(
            status_code=500,
            content={
                "error": {
                    "code": ErrorCode.INTERNAL_SERVER_ERROR.value,
                    "message": "Internal server error",
                    "field": None,
                    "details": {"traceback": traceback.format_exc()},
                }
            },
            headers=get_error_headers(500),
        )


def get_error_headers(status_code: int) -> dict[str, str]:
    headers = {}
    if status_code == 401:
        headers["WWW-Authenticate"] = 'Bearer realm="api"'
    return headers
