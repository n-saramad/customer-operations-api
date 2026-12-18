from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database import Base, engine
from app.routes import customers, ai


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Customer Operations API", lifespan=lifespan)
app.include_router(customers.router)
app.include_router(ai.router)

@app.get("/health")
def health():
    print("Health function executed")

    return {
        "status": "ok",
        "application": "Customer Operations API"
    }