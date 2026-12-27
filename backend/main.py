
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.routes.firewall import router as firewall_router


ALLOWED_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app = FastAPI(
    title="Enterprise Firewall Simulator API",
    description="Backend API for firewall monitoring and traffic statistics.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=False,
    allow_methods=["GET", "POST", "DELETE", "OPTIONS"],
    allow_headers=["Accept", "Content-Type"],
)


@app.get("/")
def root():
    return {
        "message": "Enterprise Firewall Simulator API is running",
        "status": "online"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "firewall-monitoring-backend"
    }


app.include_router(firewall_router)
