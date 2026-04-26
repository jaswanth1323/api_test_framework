import requests
from config.config import BASE_URL, POSTS_ENDPOINT
from utils.logger import get_logger

logger = get_logger()

class APIClient:
    @staticmethod
    def get_posts():
        try:
            url = BASE_URL + POSTS_ENDPOINT
            logger.info(f"GET Request to {url}")

            response = requests.get(url)

            logger.info(f"Response Status: {response.status_code}")
            return response

        except Exception as e:
            logger.error(f"Error in get_posts: {e}")
            raise

    @staticmethod
    def get_post_by_id(post_id):
        try:
            url = f"{BASE_URL}{POSTS_ENDPOINT}/{post_id}"
            logger.info(f"GET Request to {url}")

            response = requests.get(url)

            logger.info(f"Response Status: {response.status_code}")
            return response

        except Exception as e:
            logger.error(f"Error in get_post_by_id: {e}")
            raise