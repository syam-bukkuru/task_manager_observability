from prometheus_fastapi_instrumentator import Instrumentator
from prometheus_client import Counter

TASK_CREATED_TOTAL = Counter("task_created_total", "Total number of tasks created")
TASKS_LISTED_TOTAL = Counter("tasks_listed_total", "Total number of times tasks listed")

def _safe_path(info):
    path = getattr(info, "path_template", None) or getattr(info, "modified_path", None) or getattr(info, "path", None) or ""
    return path.rstrip("/")

def setup_metrics(app):
    instrumentator = Instrumentator()

    def _record(info):
        try:
            p = _safe_path(info)
            if info.method == "POST" and p == "/tasks":
                TASK_CREATED_TOTAL.inc()
            if info.method == "GET" and p == "/tasks":
                TASKS_LISTED_TOTAL.inc()
        except Exception:
            pass

    instrumentator.add(_record)
    instrumentator.instrument(app).expose(app)  
