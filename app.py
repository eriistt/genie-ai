
import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, HTTPException
from telegram import Update

from bot import build_app

TOKEN = os.getenv("BOT_TOKEN")
BASE_URL = os.getenv("WEBHOOK_URL") or os.getenv("RENDER_EXTERNAL_URL")
SECRET = os.getenv("WEBHOOK_SECRET")

telegram_app = build_app()

@asynccontextmanager
async def lifespan(app: FastAPI):
    if not BASE_URL:
        raise RuntimeError("WEBHOOK_URL is not configured")

    await telegram_app.initialize()
    await telegram_app.start()

    await telegram_app.bot.set_webhook(
        url=f"{BASE_URL.rstrip('/')}/telegram-webhook",
        secret_token=SECRET
    )

    yield

    await telegram_app.stop()
    await telegram_app.shutdown()

app = FastAPI(
    title="GENIE AI",
    version="1.0.0",
    lifespan=lifespan
)

@app.get("/")
async def home():
    return {
        "name": "GENIE AI",
        "status": "online"
    }

@app.post("/telegram-webhook")
async def telegram_webhook(request: Request):
    if SECRET and request.headers.get(
        "X-Telegram-Bot-Api-Secret-Token"
    ) != SECRET:
        raise HTTPException(status_code=403)

    data = await request.json()
    update = Update.de_json(data, telegram_app.bot)

    await telegram_app.update_queue.put(update)

    return {"ok": True}
