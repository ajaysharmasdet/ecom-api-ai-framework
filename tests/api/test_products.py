import pytest
from src.utils.logger import get_logger

logger = get_logger(__name__)


@pytest.mark.asyncio
class TestProducts:

    async def test_get_all_products_returns_200(self, products_client):
        response = await products_client.get_all_products()
        assert response.status_code == 200

    async def test_get_all_products_returns_list(self, products_client):
        response = await products_client.get_all_products(limit=5)
        body = response.json()
        assert "products" in body
        assert isinstance(body["products"], list)
        assert len(body["products"]) == 5

    async def test_product_schema_has_required_fields(self, products_client):
        response = await products_client.get_all_products(limit=1)
        product = response.json()["products"][0]
        required_fields = ["id", "title", "price", "stock", "category", "rating"]
        for field in required_fields:
            assert field in product, f"Missing field: {field}"

    async def test_product_price_is_positive(self, products_client):
        response = await products_client.get_all_products(limit=10)
        products = response.json()["products"]
        for product in products:
            assert product["price"] > 0, f"Product {product['id']} has invalid price"

    async def test_get_product_by_valid_id(self, products_client, valid_product_id):
        response = await products_client.get_product_by_id(valid_product_id)
        assert response.status_code == 200
        body = response.json()
        assert body["id"] == valid_product_id

    async def test_get_product_by_invalid_id_returns_404(
        self, products_client, invalid_product_id
    ):
        response = await products_client.get_product_by_id(invalid_product_id)
        assert response.status_code == 404

    async def test_search_products_returns_results(self, products_client):
        response = await products_client.search_products(query="phone")
        body = response.json()
        assert response.status_code == 200
        assert "products" in body
        assert len(body["products"]) > 0

    async def test_search_nonexistent_product_returns_empty(self, products_client):
        response = await products_client.search_products(
            query="xyznonexistentproduct999"
        )
        body = response.json()
        assert response.status_code == 200
        assert len(body["products"]) == 0

    async def test_get_all_categories_returns_list(self, products_client):
        response = await products_client.get_all_categories()
        assert response.status_code == 200
        categories = response.json()
        assert isinstance(categories, list)
        assert len(categories) > 0