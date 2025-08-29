from fastapi import FastAPI
from app.config import APP_NAME, APP_VERSION
from app.routers import tasks
from app.observability.logging_config import setup_logging
from app.observability.metrics import setup_metrics
from app.observability.tracing import setup_tracing

setup_logging()

app = FastAPI(title=APP_NAME, version=APP_VERSION)

setup_metrics(app)
setup_tracing(app)

app.include_router(tasks.router)

@app.get("/")
def root():
    return {"message": f"{APP_NAME} is running"}
