import logging

from celery import shared_task

from .models import Task

logger = logging.getLogger(__name__)

@shared_task
def notify_task_created(task_id):
    try:
        task = Task.objects.get(id=task_id)
        
        
        logger.info(
            "Background task: new task created - %s assigned to %s",
            task.title,
            task.assigned_to,
        )
        
        return f"task {task.title} processed"
    
    except Task.DoesNotExist:
        logger.warning("Background task failed: task with id %s not found", task_id)
        return "Task not found"