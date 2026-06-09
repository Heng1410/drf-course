from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Comment, Project, Task


class JWTAPITestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="john",
            password="pass12345",
        )

        refresh = RefreshToken.for_user(self.user)
        self.access_token = str(refresh.access_token)

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {self.access_token}"
        )

        self.project = Project.objects.create(
            name="Test Project",
            description="Test project description",
            owner=self.user,
        )

        self.task = Task.objects.create(
            project=self.project,
            assigned_to=self.user,
            title="Test Task",
            description="Test task description",
            completed=False,
        )

        self.comment = Comment.objects.create(
            task=self.task,
            author=self.user,
            text="First comment",
        )

    def test_project_list(self):
        response = self.client.get("/api/v1/projects/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_project_create(self):
        data = {
            "name": "New Project",
            "description": "New project description",
        }

        response = self.client.post("/api/v1/projects/", data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["name"], "New Project")
        self.assertEqual(response.data["owner"], self.user.id)

    def test_task_list(self):
        response = self.client.get("/api/v1/tasks/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_task_create(self):
        data = {
            "project": self.project.id,
            "title": "New Task",
            "description": "New task description",
            "completed": False,
        }

        response = self.client.post("/api/v1/tasks/", data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["title"], "New Task")

    def test_comment_list(self):
        response = self.client.get("/api/v1/comments/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_comment_create(self):
        data = {
            "task": self.task.id,
            "text": "New comment",
        }

        response = self.client.post("/api/v1/comments/", data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["text"], "New comment")
        self.assertEqual(response.data["author"], self.user.id)

    def test_authentication_required(self):
        self.client.credentials()

        response = self.client.get("/api/v1/tasks/")

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)