# Retail Market Intelligence FastAPI application:

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.api.routes import router as retail_router


app = FastAPI(
    title="Retail Market Intelligence API",
    description="Retail sales analytics and forecasting API.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(retail_router)


@app.get("/")
def root():
    return {
        "application": "Retail Market Intelligence API",
        "status": "running",
    }


@app.get("/api/health")
def health():
    return {
        "status": "healthy",
    }