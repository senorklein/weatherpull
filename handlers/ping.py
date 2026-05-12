from fastapi import APIRouter
from fastapi.responses import JSONResponse

router = APIRouter()


# Health-check endpoint that returns a 200 pong response.
@router.get("/ping")
def ping():
    return JSONResponse(status_code=200, content={"message": "pong"})
