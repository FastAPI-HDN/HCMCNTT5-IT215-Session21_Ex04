from fastapi import FastAPI

from .database import Base, engine
from .routers.auths import router as auth_router


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Secure Login API",
    version="1.0.0"
)


app.include_router(auth_router)


@app.get("/")
def root():
    return {
        "message": "Secure Login API is running"
    }