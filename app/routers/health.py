from fastapi import APIRouter


router = APIRouter()


@router.get("/api/health")
def health_check():
    return {
        "status": "OK",
        "message": "Backend is running"
    }