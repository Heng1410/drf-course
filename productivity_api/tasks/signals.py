from django.db.models.signals  import post_save
from django.dispatch import receiver
from .models import Task
from .tasks import notify_task_created

@receiver(post_save,sender=Task)
def trigger_task_created(sender,instance,created,**kwargs):
    if created:
        # auto run celery
        notify_task_created.delay((instance.id))