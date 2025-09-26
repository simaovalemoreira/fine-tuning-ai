from fastapi import APIRouter

router = APIRouter()

@router.get("/usage")
async def get_usage(client_id: str):
    return {"queries": 0, "top_queries": []}
