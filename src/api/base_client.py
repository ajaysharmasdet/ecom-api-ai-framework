import httpx
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from src.utils.config import settings
from src.utils.logger import get_logger

logger = get_logger(__name__)


class BaseAPIClient:
    def __init__(self):
        self.base_url = settings.base_url
        self.timeout = settings.api_timeout
        self._client: httpx.AsyncClient | None = None

    async def __aenter__(self):
        self._client = httpx.AsyncClient(
            base_url=self.base_url,
            timeout=self.timeout,
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json",
            }
        )
        logger.info(f"HTTP client initialised — base URL: {self.base_url}")
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self._client:
            await self._client.aclose()
            logger.info("HTTP client closed")

    def _set_auth_token(self, token: str):
        self._client.headers.update({"Authorization": f"Bearer {token}"})
        logger.debug("Auth token set on client headers")

    @retry(
        stop=stop_after_attempt(settings.api_retry_attempts),
        wait=wait_exponential(multiplier=1, min=1, max=8),
        retry=retry_if_exception_type(httpx.TransportError),
        reraise=True
    )
    async def get(self, endpoint: str, params: dict = None) -> httpx.Response:
        logger.debug(f"GET {endpoint} | params={params}")
        response = await self._client.get(endpoint, params=params)
        self._log_response(response)
        return response

    @retry(
        stop=stop_after_attempt(settings.api_retry_attempts),
        wait=wait_exponential(multiplier=1, min=1, max=8),
        retry=retry_if_exception_type(httpx.TransportError),
        reraise=True
    )
    async def post(self, endpoint: str, payload: dict = None) -> httpx.Response:
        logger.debug(f"POST {endpoint} | payload={payload}")
        response = await self._client.post(endpoint, json=payload)
        self._log_response(response)
        return response

    @retry(
        stop=stop_after_attempt(settings.api_retry_attempts),
        wait=wait_exponential(multiplier=1, min=1, max=8),
        retry=retry_if_exception_type(httpx.TransportError),
        reraise=True
    )
    async def put(self, endpoint: str, payload: dict = None) -> httpx.Response:
        logger.debug(f"PUT {endpoint} | payload={payload}")
        response = await self._client.put(endpoint, json=payload)
        self._log_response(response)
        return response

    @retry(
        stop=stop_after_attempt(settings.api_retry_attempts),
        wait=wait_exponential(multiplier=1, min=1, max=8),
        retry=retry_if_exception_type(httpx.TransportError),
        reraise=True
    )
    async def delete(self, endpoint: str) -> httpx.Response:
        logger.debug(f"DELETE {endpoint}")
        response = await self._client.delete(endpoint)
        self._log_response(response)
        return response

    def _log_response(self, response: httpx.Response):
        level = "info" if response.status_code < 400 else "error"
        getattr(logger, level)(
            f"{response.request.method} {response.request.url} "
            f"→ {response.status_code} ({response.elapsed.total_seconds():.3f}s)"
        )