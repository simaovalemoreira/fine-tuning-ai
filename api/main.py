from fastapi import FastAPI
from api.routes import ingest, query, analytics
from api.auth import auth_router

app = FastAPI(title="Fine-Tuned AI API")

app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(ingest.router, prefix="/ingest", tags=["ingest"])
app.include_router(query.router, prefix="/query", tags=["query"])
app.include_router(analytics.router, prefix="/analytics", tags=["analytics"])

@app.get("/")
def root():
    return {"message": "Fine-Tuning AI API online"}
