from datetime import datetime, timezone
from .storage import add_task, list_tasks

def create_task(data):
    data["created_at"] = datetime.now(timezone.utc).isoformat()
    return add_task(data)

def get_tasks():
    return list_tasks()
