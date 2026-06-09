from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Attachment, Project, Task


class AttachmentAPITestCase(APITestCase):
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
            owner=self.user,
        )

        self.task = Task.objects.create(
            project=self.project,
            assigned_to=self.user,
            title="Test Task",
            description="Test task description",
            completed=False,
        )

    def test_attachment_create(self):
        file = SimpleUploadedFile(
            "test.txt",
            b"This is a test file.",
            content_type="text/plain",
        )

        data = {
            "task": self.task.id,
            "file": file,
        }

        response = self.client.post(
            "/api/v1/attachments/",
            data,
            format="multipart",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["task"], self.task.id)
        self.assertIn("test", response.data["file"])

    def test_attachment_list(self):
        file = SimpleUploadedFile(
            "list_test.txt",
            b"This is a list test file.",
            content_type="text/plain",
        )

        Attachment.objects.create(
            task=self.task,
            file=file,
        )

        response = self.client.get("/api/v1/attachments/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_attachment_detail(self):
        file = SimpleUploadedFile(
            "detail_test.txt",
            b"This is a detail test file.",
            content_type="text/plain",
        )

        attachment = Attachment.objects.create(
            task=self.task,
            file=file,
        )

        response = self.client.get(f"/api/v1/attachments/{attachment.id}/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["task"], self.task.id)

    def test_attachment_delete(self):
        file = SimpleUploadedFile(
            "delete_test.txt",
            b"This is a delete test file.",
            content_type="text/plain",
        )

        attachment = Attachment.objects.create(
            task=self.task,
            file=file,
        )

        response = self.client.delete(f"/api/v1/attachments/{attachment.id}/")

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_authentication_required(self):
        self.client.credentials()

        response = self.client.get("/api/v1/attachments/")

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)