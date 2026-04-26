import pytest
from utils.api_client import APIClient
from utils.logger import get_logger

logger = get_logger()

class TestPostsAPI:
    def test_get_all_posts(self):
        try:
            response = APIClient.get_posts()

            assert response.status_code == 200
            data = response.json()

            assert isinstance(data, list)
            assert len(data) > 0

            logger.info("test_get_all_posts passed")

        except Exception as e:
            logger.error(f"test_get_all_posts failed: {e}")
            raise

    def test_validate_post_structure(self):
        try:
            response = APIClient.get_posts()
            data = response.json()[0]

            assert "userId" in data
            assert "id" in data
            assert "title" in data
            assert "body" in data

            logger.info("test_validate_post_structure passed")

        except Exception as e:
            logger.error(f"test_validate_post_structure failed: {e}")
            raise

    def test_get_post_by_id(self):
        try:
            response = APIClient.get_post_by_id(1)

            assert response.status_code == 200
            data = response.json()

            assert data["id"] == 1

            logger.info("test_get_post_by_id passed")

        except Exception as e:
            logger.error(f"test_get_post_by_id failed: {e}")
            raise

    # ✅ Negative Test
    def test_get_post_invalid_id(self):
        try:
            response = APIClient.get_post_by_id(999999)

            # JSONPlaceholder returns empty object
            assert response.status_code == 200
            assert response.json() == {}

            logger.info("test_get_post_invalid_id passed")

        except Exception as e:
            logger.error(f"test_get_post_invalid_id failed: {e}")
            raise