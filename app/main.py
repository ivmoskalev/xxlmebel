import uvicorn
from fastapi import FastAPI

from app.routers import furniture, orders

app = FastAPI(
    title="Furniture Store API",
    description="REST API for furniture store",
    version="0.1.0",
)

app.include_router(furniture.router)
app.include_router(orders.router)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


def run() -> None:
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)


if __name__ == "__main__":
    run()