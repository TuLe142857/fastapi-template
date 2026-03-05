from fastapi import APIRouter

router = APIRouter(prefix="/health")

@router.get("")
def health_check():
    return "ok"

from pydantic import BaseModel
from app.core import ApiResponse
class CustomData(BaseModel):
    user_name: str
    user_id: int

@router.get("/data", response_model=ApiResponse.Schema[CustomData])
def exammple():
    print(ApiResponse[str].get_type())
    return ApiResponse.ok(data=CustomData(user_id=1, user_name="hi"))

@router.get("/exec", 
            response_model=ApiResponse.ErrorSchema

    )
def test_exception_handler():
    from app.core import AppException, ErrorCode
    raise AppException(ErrorCode.SYSTEM_ERROR)


from app.core.response import ApiResponseV2
@router.get("/v2", response_model=ApiResponseV2.SuccessSchema[CustomData],
    responses={
        500: {
            "model": ApiResponseV2.ErrorSchema,
            "description": "Custom Error"
        }
    }
)
def test_v2():
    return ApiResponseV2.ok()