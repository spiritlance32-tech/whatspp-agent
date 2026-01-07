from fastapi import FastAPI
from app.webhook import router

app = FastAPI(title="WhatsApp Autonomous Contact Agent")
app.include_router(router)

@app.get("/")
def health():
    return {"status": "ok"}
