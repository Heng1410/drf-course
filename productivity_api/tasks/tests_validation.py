from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

from tasks.models import Project, Task

class TaskValidationTestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="john", password="pass12345")
        self.project = Project.objects.create(name="Test Project", owner=self.user)

        refresh = RefreshToken.for_user(self.user)
        self.access_token = str(refresh.access_token)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {self.access_token}")

    def test_title_too_short(self):
        data = {
            "project": self.project.id,
            "title": "a",
            "description": "Short title test",
            "completed": False
        }
        response = self.client.post("/api/v1/tasks/", data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("title", response.data)

    def test_completed_without_description(self):
        data = {
            "project": self.project.id,
            "title": "Valid Title",
            "description": "",
            "completed": True
        }
        response = self.client.post("/api/v1/tasks/", data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("description", response.data)

    def test_valid_task(self):
        data = {
            "project": self.project.id,
            "title": "Valid Task",
            "description": "This task is complete",
            "completed": True
        }
        response = self.client.post("/api/v1/tasks/", data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["title"], "Valid Task")