from fastapi import FastAPI
from app.routers.conversation import router

app = FastAPI()
app.include_router(router)


@app.get("/healthcheck")
def healthcheck():
    return {"status": "healthy", "message": "Hello World"}