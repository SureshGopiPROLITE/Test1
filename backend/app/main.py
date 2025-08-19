from fastapi import FastAPI
from app.routers import calculator

app = FastAPI(title="Advanced Calculator API")

# Include calculator routes
app.include_router(calculator.router)
