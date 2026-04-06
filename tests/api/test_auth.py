import pytest
from src.utils.config import settings
from src.utils.logger import get_logger

logger = get_logger(__name__)


@pytest.mark.asyncio
class TestAuthentication:

    async def test_login_valid_credentials_returns_200(self, auth_client):
        response = await auth_client.login(
            username=settings.test_username,
            password=settings.test_password
        )
        assert response.status_code == 200

    async def test_login_returns_valid_token(self, auth_client):
        response = await auth_client.login(
            username=settings.test_username,
            password=settings.test_password
        )
        body = response.json()
        assert "accessToken" in body
        assert len(body["accessToken"]) > 0

    async def test_login_response_contains_user_data(self, auth_client):
        response = await auth_client.login(
            username=settings.test_username,
            password=settings.test_password
        )
        body = response.json()
        assert body["username"] == settings.test_username
        assert "email" in body
        assert "firstName" in body
        assert "lastName" in body

    async def test_login_invalid_credentials_returns_400(self, auth_client):
        response = await auth_client.login(
            username="invalid_user_xyz",
            password="wrongpassword123"
        )
        assert response.status_code == 400

    async def test_login_empty_username_returns_error(self, auth_client):
        response = await auth_client.login(
            username="",
            password=settings.test_password
        )
        assert response.status_code in [400, 401]

    async def test_login_empty_password_returns_error(self, auth_client):
        response = await auth_client.login(
            username=settings.test_username,
            password=""
        )
        assert response.status_code in [400, 401]