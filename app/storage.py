tasks = []
_next_id = 1

def add_task(data):
    global _next_id
    task = {"id": _next_id, "title": data["title"], "completed": data.get("completed", False), "created_at": data.get("created_at")}
    _next_id += 1
    tasks.append(task)
    return task

def list_tasks():
    return tasks
