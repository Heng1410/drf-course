from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Project, Task


class TaskJWTTestCase(APITestCase):
    def setUp(self):
        # create user
        self.user = User.objects.create_user(username="john", password="pass12345")

        # generate JWT access token
        refresh = RefreshToken.for_user(self.user)
        self.access_token = str(refresh.access_token)

        # set authorization header
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {self.access_token}")

        # create project and task
        self.project = Project.objects.create(name="Test Project", owner=self.user)
        self.task = Task.objects.create(
            project=self.project,
            assigned_to=self.user,
            title="Test Task",
            description="Task description",
            completed=False
        )

    def test_task_list(self):
        response = self.client.get("/api/v1/tasks/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_task_create(self):
        data = {"project": self.project.id, "title": "New Task", "description": "Desc", "completed": False}
        response = self.client.post("/api/v1/tasks/", data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["title"], "New Task")

    def test_task_detail(self):
        response = self.client.get(f"/api/v1/tasks/{self.task.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["title"], "Test Task")

    def test_task_update(self):
        data = {"project": self.project.id, "assigned_to": self.user.id, "title": "Updated Task",
                "description": "Updated", "completed": True}
        response = self.client.put(f"/api/v1/tasks/{self.task.id}/", data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["title"], "Updated Task")
        self.assertEqual(response.data["completed"], True)

    def test_task_delete(self):
        response = self.client.delete(f"/api/v1/tasks/{self.task.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_authentication_required(self):
        # remove JWT header
        self.client.credentials()
        response = self.client.get("/api/v1/tasks/")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)