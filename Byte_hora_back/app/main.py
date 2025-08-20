from fastapi import FastAPI
from .routes_auth import router as auth_router
from .routes_token import router as token_router
from .routes_webhook import router as webhook_router



def create_app() -> FastAPI:
    app = FastAPI(title="ByteHora Auth")
    app.include_router(auth_router)
    app.include_router(token_router)
    app.include_router(webhook_router)
    return app


app = create_app()


