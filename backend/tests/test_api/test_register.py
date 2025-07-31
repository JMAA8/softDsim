from django.test import TestCase
from rest_framework.test import APIRequestFactory, APIClient
from rest_framework import status
from app.api.security.security import RegisterView, LoginView  # Pfad anpassen
from django.contrib.auth import get_user_model, authenticate
from app.models import Course

User = get_user_model()


class RegisterViewRequestFactoryTest(TestCase):
    def setUp(self):
        self.factory = APIRequestFactory()
        self.view = RegisterView.as_view()
       # self.user = User.objects.create_user(username="testuser", password="secretpass123")
        self.client = APIClient()

    def test_register_user_success(self):
        request = self.factory.post("/api/register/", {
            "username": "testuser",
            "password": "secretpass123"
        }, format="json")

        response = self.view(request)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username="testuser").exists())

    def test_register_user_missing_username(self):
        request = self.factory.post("/api/register/", {
            "password": "secretpass123"
        }, format="json")

        response = self.view(request)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("error", response.data)

    def test_register_user_with_course(self):
        course = Course.objects.create(name="Testkurs")
        request = self.factory.post("/api/register/", {
            "username": "user_with_course",
            "password": "pw123",
            "course_id": course.id
        }, format="json")

        response = self.view(request)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        user = User.objects.get(username="user_with_course")
        self.assertIn(user, course.users.all())

    def test_login_users_success(self):
        # self.user = User.objects.create_user(username="testuser", password="secretpass123")
        self.client.post("/api/register", {
            "username": "testuser",
            "password": "secretpass123"
        }, format="json")
        response = self.client.post("/api/login", {
            "username": "testuser",
            "password": "secretpass123"
        }, format="json")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
