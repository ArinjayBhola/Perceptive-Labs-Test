from fastapi import FastAPI
from app.api.routers import items, upload

app = FastAPI(
    title="FastAPI Backend",
    description="A basic FastAPI scalable backend setup",
    version="1.0.0",
)

app.include_router(items.router, prefix="/api/items", tags=["items"])
app.include_router(upload.router, prefix="/api/upload", tags=["upload"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI Backend! Check /docs for API documentation."}

@app.get("/health")
def health_check():
    return {"status": "ok"}
