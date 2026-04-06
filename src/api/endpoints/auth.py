import httpx
from src.api.base_client import BaseAPIClient
from src.utils.logger import get_logger

logger = get_logger(__name__)


class AuthAPI(BaseAPIClient):

    async def login(self, username: str, password: str) -> httpx.Response:
        logger.info(f"Attempting login for user: {username}")
        response = await self.post(
            endpoint="/auth/login",
            payload={
                "username": username,
                "password": password,
                "expiresInMins": 30
            }
        )
        return response

    async def get_current_user(self) -> httpx.Response:
        logger.info("Fetching current authenticated user")
        response = await self.get(endpoint="/auth/me")
        return response