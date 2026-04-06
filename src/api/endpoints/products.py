import httpx
from src.api.base_client import BaseAPIClient
from src.utils.logger import get_logger

logger = get_logger(__name__)


class ProductsAPI(BaseAPIClient):

    async def get_all_products(
        self,
        limit: int = 10,
        skip: int = 0,
        select: str = None
    ) -> httpx.Response:
        params = {"limit": limit, "skip": skip}
        if select:
            params["select"] = select
        logger.info(f"Fetching products | limit={limit} skip={skip}")
        return await self.get(endpoint="/products", params=params)

    async def get_product_by_id(self, product_id: int) -> httpx.Response:
        logger.info(f"Fetching product id={product_id}")
        return await self.get(endpoint=f"/products/{product_id}")

    async def search_products(self, query: str) -> httpx.Response:
        logger.info(f"Searching products | query='{query}'")
        return await self.get(
            endpoint="/products/search",
            params={"q": query}
        )

    async def get_products_by_category(self, category: str) -> httpx.Response:
        logger.info(f"Fetching products by category='{category}'")
        return await self.get(endpoint=f"/products/category/{category}")

    async def get_all_categories(self) -> httpx.Response:
        logger.info("Fetching all product categories")
        return await self.get(endpoint="/products/categories")