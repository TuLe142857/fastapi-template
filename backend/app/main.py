from fastapi import FastAPI
from .core import register_exception_handler
from .core import settings
from .routes import api_router

app = FastAPI()

register_exception_handler(app)

app.include_router(api_router, prefix="/api")

print(dict(settings))
