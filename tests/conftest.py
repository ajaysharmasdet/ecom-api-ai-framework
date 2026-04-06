import pytest
import pytest_asyncio
import asyncio
from src.api.endpoints.auth import AuthAPI
from src.api.endpoints.products import ProductsAPI
from src.utils.config import settings
from src.utils.logger import get_logger

logger = get_logger(__name__)


@pytest.fixture(scope="session")
def event_loop_policy():
    return asyncio.WindowsSelectorEventLoopPolicy()


@pytest_asyncio.fixture
async def auth_client():
    async with AuthAPI() as client:
        yield client


@pytest_asyncio.fixture
async def auth_token(auth_client):
    response = await auth_client.login(
        username=settings.test_username,
        password=settings.test_password
    )
    assert response.status_code == 200, f"Login failed: {response.text}"
    token = response.json()["token"]
    logger.info("Session auth token acquired")
    return token


@pytest_asyncio.fixture
async def products_client():
    async with ProductsAPI() as client:
        yield client


@pytest.fixture
def valid_product_id() -> int:
    return 1


@pytest.fixture
def invalid_product_id() -> int:
    return 99999