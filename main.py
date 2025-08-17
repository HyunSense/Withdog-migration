from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.api.user import router as user
from app.api.place import router as place
from app.schemas.common import CustomResponse, CustomException

app = FastAPI()

app.include_router(user, prefix="/api/v1")
app.include_router(place, prefix="/api/v1")


@app.exception_handler(CustomException)
def custom_exception_handler(request: Request, ex: CustomException):
    return JSONResponse(
        status_code = ex.status_code,
        content={
            "code": ex.code,
            "message": ex.message
        }
    )

@app.exception_handler(Exception)
def generic_exception_handler(request: Request, ex: Exception):
    return JSONResponse(
        status_code = 500,
        content = CustomResponse(
            code = "SE",
            message = "Internal Server Error",
            data = None
        ).model_dump()
    )
