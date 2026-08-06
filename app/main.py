from fastapi import FastAPI

from app.routes import router as accounts_router

app = FastAPI(
    title="Banking REST API",
    description="A simple in-memory banking API for creating accounts and handling deposits, withdrawals, and transfers.",
    version="1.0.0",
)

app.include_router(accounts_router)


@app.get("/")
def root():
    return {"status": "ok", "service": "banking-api"}
