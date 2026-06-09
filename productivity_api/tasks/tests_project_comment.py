from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Project, Task, Comment


class ProjectCommentAPITestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="alice",
            password="pass123"
        )

        refresh = RefreshToken.for_user(self.user)
        self.access_token = str(refresh.access_token)

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {self.access_token}"
        )

        self.project = Project.objects.create(
            name="Test Project",
            owner=self.user
        )

        self.task = Task.objects.create(
            project=self.project,
            assigned_to=self.user,
            title="Test Task",
            description="Task desc",
            completed=False
        )

        self.comment = Comment.objects.create(
            task=self.task,
            author=self.user,
            text="First comment"
        )

    def test_project_list(self):
        response = self.client.get("/api/v1/projects/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_project_create(self):
        data = {"name": "New Project", "description": "Desc"}
        response = self.client.post("/api/v1/projects/", data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["name"], "New Project")
        self.assertEqual(response.data["owner"], self.user.id)

    def test_project_detail(self):
        response = self.client.get(f"/api/v1/projects/{self.project.id}/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "Test Project")

    def test_project_update(self):
        data = {"name": "Updated Project", "description": "Updated"}
        response = self.client.put(f"/api/v1/projects/{self.project.id}/", data)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "Updated Project")

    def test_project_delete(self):
        response = self.client.delete(f"/api/v1/projects/{self.project.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_comment_list(self):
        response = self.client.get("/api/v1/comments/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_comment_create(self):
        data = {"task": self.task.id, "text": "New comment"}
        response = self.client.post("/api/v1/comments/", data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["text"], "New comment")
        self.assertEqual(response.data["author"], self.user.id)

    def test_comment_detail(self):
        response = self.client.get(f"/api/v1/comments/{self.comment.id}/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["text"], "First comment")

    def test_comment_update(self):
        data = {"task": self.task.id, "text": "Updated comment"}
        response = self.client.put(f"/api/v1/comments/{self.comment.id}/", data)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["text"], "Updated comment")

    def test_comment_delete(self):
        response = self.client.delete(f"/api/v1/comments/{self.comment.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_authentication_required(self):
        self.client.credentials()

        response = self.client.get("/api/v1/projects/")

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)