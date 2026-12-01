
import pytest
from rest_framework.test import APIClient

from django.contrib.auth import get_user_model


User = get_user_model()


@pytest.mark.django_db
class TestUserRegistration:

    def setup_method(self):
        self.client = APIClient()
        self.url = "/api/v1/auth/register/"

    def test_user_can_register(self):
        payload = {
            "email": "newuser@example.com",
            "first_name": "New",
            "last_name": "User",
            "password": "SecurePassword123!",
        }

        response = self.client.post(
            self.url,
            payload,
            format="json",
        )

        assert response.status_code == 201
        assert response.data["user"]["email"] == payload["email"]

        assert User.objects.filter(
            email=payload["email"]
        ).exists()

    def test_duplicate_email_is_rejected(self):
        User.objects.create_user(
            email="existing@example.com",
            password="SecurePassword123!",
        )

        payload = {
            "email": "existing@example.com",
            "first_name": "Existing",
            "last_name": "User",
            "password": "SecurePassword123!",
        }

        response = self.client.post(
            self.url,
            payload,
            format="json",
        )

        assert response.status_code == 400
@pytest.mark.django_db
class TestUserLogin:

    def setup_method(self):
        self.client = APIClient()
        self.url = "/api/v1/auth/login/"

        self.user = User.objects.create_user(
            email="login@example.com",
            password="SecurePassword123!",
        )

    def test_user_can_login(self):
        payload = {
            "email": "login@example.com",
            "password": "SecurePassword123!",
        }

        response = self.client.post(
            self.url,
            payload,
            format="json",
        )

        assert response.status_code == 200
        assert "access" in response.data
        assert "refresh" in response.data

    def test_login_fails_with_wrong_password(self):
        payload = {
            "email": "login@example.com",
            "password": "WrongPassword123!",
        }

        response = self.client.post(
            self.url,
            payload,
            format="json",
        )

        assert response.status_code == 401


@pytest.mark.django_db
class TestUserProfile:

    def setup_method(self):
        self.client = APIClient()
        self.url = "/api/v1/auth/me/"

        self.user = User.objects.create_user(
            email="profile@example.com",
            password="SecurePassword123!",
        )

    def test_unauthenticated_user_cannot_access_profile(self):
        response = self.client.get(self.url)

        assert response.status_code == 401

    def test_authenticated_user_can_access_profile(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get(self.url)

        assert response.status_code == 200
        assert response.data["email"] == self.user.email

@pytest.mark.django_db
class TestTokenRefresh:

    def setup_method(self):
        self.client = APIClient()
        self.url = "/api/v1/auth/token/refresh/"

        self.user = User.objects.create_user(
            email="refresh@example.com",
            password="SecurePassword123!",
        )

    def test_user_can_refresh_access_token(self):
        login_response = self.client.post(
            "/api/v1/auth/login/",
            {
                "email": "refresh@example.com",
                "password": "SecurePassword123!",
            },
            format="json",
        )

        refresh_token = login_response.data["refresh"]

        response = self.client.post(
            self.url,
            {"refresh": refresh_token},
            format="json",
        )

        assert response.status_code == 200
        assert "access" in response.data
@pytest.mark.django_db
class TestUserLogout:

    def setup_method(self):
        self.client = APIClient()
        self.login_url = "/api/v1/auth/login/"
        self.logout_url = "/api/v1/auth/logout/"

        self.user = User.objects.create_user(
            email="logout@example.com",
            password="SecurePassword123!",
        )

    def test_user_can_logout(self):
        login_response = self.client.post(
            self.login_url,
            {
                "email": "logout@example.com",
                "password": "SecurePassword123!",
            },
            format="json",
        )

        access_token = login_response.data["access"]
        refresh_token = login_response.data["refresh"]

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {access_token}"
        )

        response = self.client.post(
            self.logout_url,
            {"refresh": refresh_token},
            format="json",
        )

        assert response.status_code == 205

    def test_logged_out_refresh_token_cannot_be_reused(self):
        login_response = self.client.post(
            self.login_url,
            {
                "email": "logout@example.com",
                "password": "SecurePassword123!",
            },
            format="json",
        )

        refresh_token = login_response.data["refresh"]
        access_token = login_response.data["access"]

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {access_token}"
        )

        logout_response = self.client.post(
            self.logout_url,
            {"refresh": refresh_token},
            format="json",
        )

        assert logout_response.status_code == 205

        self.client.credentials()

        refresh_response = self.client.post(
            "/api/v1/auth/token/refresh/",
            {"refresh": refresh_token},
            format="json",
        )

        assert refresh_response.status_code == 401