from .models import Task
from .exceptions import TaskAlreadyCompleted

def task_create(*, user,data):
    assigned_to = data.get("assigned_to")
    
    if assigned_to is None:
        assigned_to = user
        
    task = Task.objects.create(
        project=data.get("project"),
        assigned_to = assigned_to,
        title = data.get("title"),
        description = data.get("description", ""),
        completed = data.get("completed",False)
    )
    return task

def complete_task(task):
    if task.completed:
        raise TaskAlreadyCompleted()
    
    task.completed = True
    task.save()
    return task