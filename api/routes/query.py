from fastapi import APIRouter

router = APIRouter()

@router.post("/")
async def query_model(client_id: str, query_text: str):
    return {"answer": "Resposta dummy", "sources": []}
