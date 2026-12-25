
from fastapi import FastAPI

from backend.routes.firewall import router as firewall_router


app = FastAPI(
    title="Enterprise Firewall Simulator API",
    description="Backend API for firewall monitoring and traffic statistics.",
    version="1.0.0"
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
