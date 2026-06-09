from django.db import models
from django.contrib.auth.models import User


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta: 
        abstract = True

# Create your models here.
class Project(TimeStampedModel):
    owner = models.ForeignKey(User,on_delete=models.CASCADE,related_name="projects",null=True,blank=True)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    # created_at = models.DateTimeField(auto_now_add=True)    
    # updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        ordering = ["-created_at"]
    def __str__(self):
        return self.name

class Task(TimeStampedModel):
    project = models.ForeignKey(
        Project,on_delete = models.CASCADE, related_name="tasks",null=True,blank=True
    )
    assigned_to = models.ForeignKey(
        User,on_delete=models.SET_NULL,related_name="tasks",null=True,blank=True
    )
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    # created_at = models.DateTimeField(auto_now_add=True)
    # updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
class Comment(models.Model):
    task = models.ForeignKey(
        Task,on_delete=models.CASCADE,
        related_name="comments"
    )
    author = models.ForeignKey(User,on_delete=models.CASCADE,related_name="comments",null=True,blank=True)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ["-created_at"]
        
    def __str__(self):
        return self.text[:50]
    
    
class Attachment(models.Model):
    task = models.ForeignKey(Task,on_delete=models.CASCADE,related_name="attachments")
    file = models.FileField(upload_to="attachments/")
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ["-uploaded_at"]
        
    def __str__(self):
        return f"{self.task.title} - {self.file.name}"
    
    