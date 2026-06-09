from .models import Project, Task, Comment, Attachment

def task_list():
    return Task.objects.select_related( 
                                       "project",
                                       "assigned_to").prefetch_related("comments","attachments")

def project_list():
    return Project.objects.select_related("owner",).prefetch_related("tasks")

def comment_list():
    return Comment.objects.select_related("task","author")

def attachment_list():
    return Attachment.objects.select_related("task")