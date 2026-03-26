from fastapi import FastAPI

from api.router import common_router
from core.database import Base, engine
from core.handlers import register_exception_handlers

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Backend Task API")
register_exception_handlers(app)
app.include_router(common_router)