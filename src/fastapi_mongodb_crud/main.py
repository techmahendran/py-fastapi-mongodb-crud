from contextlib import asynccontextmanager
from fastapi import FastAPI

from fastapi_mongodb_crud.config.database import (
    connect_to_mongo,
    close_mongo_connection
)

from fastapi_mongodb_crud.routes.employee import router as employee_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    connect_to_mongo()
    yield
    close_mongo_connection()


app = FastAPI(
    title="Employee Management API",
    description="FastAPI and MongoDB CRUD Operations",
    version="1.0.0",
    lifespan=lifespan
)


app.include_router(employee_router)


@app.get("/")
def home():
    return {
        "message": "Employee Management API is running"
    }