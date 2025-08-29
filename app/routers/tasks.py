from fastapi import APIRouter, HTTPException
from app.models import TaskCreate, Task
from app.services import create_task, get_tasks
import logging, time

router = APIRouter(prefix="/tasks", tags=["tasks"])
logger = logging.getLogger("task-manager")

@router.post("")
@router.post("/")
def create_task_endpoint(payload: TaskCreate):
    start = time.time()
    task = create_task(payload.dict())
    latency = time.time() - start
    logger.info("Task created", extra={"event": "task_created", "title": payload.title, "latency": latency})
    return task

@router.get("")
@router.get("/")
def list_tasks_endpoint():
    start = time.time()
    tasks = get_tasks()
    latency = time.time() - start
    logger.info("Tasks listed", extra={"event": "tasks_listed", "count": len(tasks), "latency": latency})
    return tasks
