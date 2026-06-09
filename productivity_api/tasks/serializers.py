"""
Serializers for the tasks app.

We will create the TaskSerializer in a later lesson after creating the Task model.
"""
from rest_framework import serializers
from .models import Task ,Project, Comment, Attachment


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = [
            "id",
            'task',
            'author',
            'text',
            'created_at'
        ]
        read_only_fields = [
            "id",
            'author',
            'created_at'
        ]
class AttachmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attachment
        fields = ["id","task","file","uploaded_at"]
        read_only_fields = ["id","uploaded_at"]
        
class TaskSerializer(serializers.ModelSerializer):
    comments = CommentSerializer(many=True,read_only=True)
    attachments = AttachmentSerializer(many=True,read_only=True)
    class Meta:
        model = Task
        fields = [
            "id",
            "project",
            "comments",
            "attachments",
            "assigned_to",
            "title",
            "description",
            'completed',
            'created_at',
            'updated_at'
        ]
        read_only_fields = [
            "id",
            "created_at",
            "updated_at"
        ]
        
    def validate_title(self,value):
        if len(value.strip())< 3:
            raise serializers.ValidationError("title must container atleast 3 characters")
        return value
    # cross-field validation
    def validate(self,attrs):
        if attrs.get("completed") and not attrs.get("description"):
            raise serializers.ValidationError(
                {"description":"completed task must have a description"}
            )
        return attrs
        
class ProjectSerializer(serializers.ModelSerializer):
    tasks = TaskSerializer(many=True,read_only=True) #nested tasks
    
    class Meta:
        model = Project
        fields = [
            "id",
            "owner",
            "name",
            "description",
            "created_at",
            "updated_at",
            "tasks"
        ]
        read_only_fields = ['id',"created_at","updated_at"]


    
    