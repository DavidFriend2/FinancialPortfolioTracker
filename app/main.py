""" Main entry point for the portfolio tracker API """

from fastapi import FastAPI
from app.routers import db_connection

app = FastAPI()

# Include API routers
app.include_router(db_connection.router)
