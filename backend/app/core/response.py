from pydantic import BaseModel
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from typing import Generic, TypeVar, Any, Literal
from datetime import datetime
from .error_code import ErrorCode

T = TypeVar("T")

class ApiResponse(JSONResponse):
    """
    Custom JSON Response class.
    Response body structure is same to ApiResponse.Schema.
    """

    class Schema(BaseModel, Generic[T]):
        """
        Schema Class to use in route decorator for response_model

        Example:
        
            from fastapi import FastAPI
            from pydantic import BaseModel
            app = FastAPI()

            class ResponseData(BaseModel):
                pass
            
            @app.get("/example", response_schema=ApiResponse.Schema[ResponseData])
            def example_route():
                return ApiResponse.ok()
        
        """
        success: bool = True
        data: T
        message: str|None = None
        error_code: str|None = None
    
    class ErrorSchema(BaseModel):
        success: Literal[False]
        data: Literal[None]
        message: str|None = None
        error_code: str|None = None
    
    def __init__(
            self,
            success:bool,
            data:Any|None=None,
            message:str|None=None,
            status_code:int=200,
            error_code:ErrorCode|None = None
        ):
        if success and (error_code is not None):
            raise RuntimeError("Can not set success=True and error_code not None!")
        
        # body structure like ResponseSchema
        body = {
            "success": success,
            "data": jsonable_encoder(data) if (data is not None) else data,
            "message": message,
            "error_code": error_code.error_code if (error_code is not None) else None
        }

        if success:
            final_status_code = status_code
        elif error_code is not None:
            final_status_code = error_code.status_code
        else:
            # (success == False) && (error_code is None) => status_code = 500
            final_status_code = 500

        super().__init__(
            content=body,
            status_code=final_status_code
        )

    @staticmethod
    def ok(data:Any|None=None, message:str|None=None, status_code:int=200) -> "ApiResponse":
        return ApiResponse(
            success=True,
            data=data,
            message=message,
            status_code=status_code,
            error_code=None
        )


    @staticmethod
    def error(error_code:ErrorCode|None=ErrorCode.UNKNOWN_ERROR, message:str|None=None) -> "ApiResponse":
        return ApiResponse(
            success=False,
            data=None,
            message=message,
            error_code=error_code
        )
    

    def set_header(self, key:str, value:str) -> "ApiResponse":
        self.headers[key] = value
        return self

    def set_cookie(
        self,
        key: str,
        value: str = "",
        max_age: int | None = None,
        expires: datetime | str | int | None = None,
        path: str | None = "/",
        domain: str | None = None,
        secure: bool = False,
        httponly: bool = False,
        samesite: Literal["lax", "strict", "none"] | None = "lax",
        partitioned: bool = False,
    ) -> "ApiResponse":
        """
        Overide the super class method with same logic but return Object Instance for builder pattern
        """
        super().set_cookie(
            key=key,
            value=value,
            max_age=max_age,
            expires=expires,
            path=path,
            domain=domain,
            secure=secure,
            httponly=httponly,
            samesite=samesite,
            partitioned=partitioned
        )
        return self
    
    def delete_cookie(
        self,
        key: str,
        path: str = "/",
        domain: str | None = None,
        secure: bool = False,
        httponly: bool = False,
        samesite: Literal["lax", "strict", "none"] | None = "lax",
    ) -> "ApiResponse":
        """
        Overide the super class method with same logic but return Object Instance for builder pattern
        """
        super().delete_cookie(
            key=key,
            path=path,
            domain=domain,
            secure=secure,
            httponly=httponly,
            samesite=samesite
        )
        return self
    
class ApiResponseV2(JSONResponse):

    class SuccessSchema(BaseModel, Generic[T]):
        success: Literal[True]
        data: T
        message: str|None=None
    
    class ErrorSchema(BaseModel):
        success: Literal[False]
        error_code: str
        message: str|None=None

    @staticmethod
    def ok(data: Any=None, message:str|None=None, status_code:int=200) ->"ApiResponseV2":
        body = {
            "success": True,
            "data": data,
            "message": message
        }
        return ApiResponseV2(content=body, status_code=status_code)

    @staticmethod
    def error(error_code:ErrorCode=ErrorCode.UNKNOWN_ERROR, message:str|None=None)->"ApiResponseV2":
        body = {
            "success": False,
            "message": message,
            "error_code": error_code.error_code
        }
        return ApiResponseV2(content=body, status_code=error_code.status_code)


    def set_header(self, key:str, value:str) -> "ApiResponse":
        self.headers[key] = value
        return self

    def set_cookie(
        self,
        key: str,
        value: str = "",
        max_age: int | None = None,
        expires: datetime | str | int | None = None,
        path: str | None = "/",
        domain: str | None = None,
        secure: bool = False,
        httponly: bool = False,
        samesite: Literal["lax", "strict", "none"] | None = "lax",
        partitioned: bool = False,
    ) -> "ApiResponse":
        """
        Overide the super class method with same logic but return Object Instance for builder pattern
        """
        super().set_cookie(
            key=key,
            value=value,
            max_age=max_age,
            expires=expires,
            path=path,
            domain=domain,
            secure=secure,
            httponly=httponly,
            samesite=samesite,
            partitioned=partitioned
        )
        return self
    
    def delete_cookie(
        self,
        key: str,
        path: str = "/",
        domain: str | None = None,
        secure: bool = False,
        httponly: bool = False,
        samesite: Literal["lax", "strict", "none"] | None = "lax",
    ) -> "ApiResponse":
        """
        Overide the super class method with same logic but return Object Instance for builder pattern
        """
        super().delete_cookie(
            key=key,
            path=path,
            domain=domain,
            secure=secure,
            httponly=httponly,
            samesite=samesite
        )
        return self