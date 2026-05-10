from fastapi import FastAPI
from app.routes import events, registrations
from app.utils.error_handlers import add_exception_handlers

app = FastAPI(
    title="Event Management API",
    description="API REST de gestion d'évènements et d'inscriptions",
    version="1.0.0",
)

add_exception_handlers(app)

app.include_router(events.router, prefix="/api")
app.include_router(registrations.router, prefix="/api")


@app.get("/")
def root():
    return {"message": "Event Management API is running"}
