from .error_code import ErrorCode
from .response import ApiResponse
from fastapi import FastAPI, Request


class AppException(Exception):
    def __init__(self, error_code:ErrorCode=ErrorCode.UNKNOWN_ERROR, message:str|None=None):
        self.__error_code = error_code
        self.__message = message

    @property
    def error_code(self) -> ErrorCode:
        return self.__error_code
    
    @property
    def message(self) -> str|None:
        return self.__message


def register_exception_handler(app:FastAPI):
    @app.exception_handler(AppException)
    async def app_exception_handler(request: Request, exc: AppException):
        return ApiResponse.error(exc.error_code, exc.message)
    
    @app.exception_handler(Exception)
    async def fallback_exception_handler(request: Request, exc: Exception):
        return ApiResponse.error(ErrorCode.UNKNOWN_ERROR, message="Sorry, something went wrong")