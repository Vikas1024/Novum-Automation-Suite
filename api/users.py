import token

import requests
from urllib.parse import urljoin
from common.config import CONFIG, load_config
from common.retry import retry_on_exception
from common.logger import get_logger

logger = get_logger()


class UserAPI:
    def __init__(self, token=None):
        config = CONFIG or load_config()  # ensure config is loaded
        self.base = urljoin(config["base_url"], config.get("api_prefix", "/api/v1"))
        self.session = requests.Session()
        if token:
            self.session.headers.update({"Authorization": f"Bearer {token}"})
        self.session.headers.update({"Content-Type": "application/json"})

    @retry_on_exception()
    def create_user(self, username, email, password):
        resp = self.session.post(
            f"{self.base}/users",
            json={"username": username, "email": email, "password": password}
        )
        return resp  # Keep it as Response

    @retry_on_exception()
    def get_user(self, user_id):
        resp = self.session.get(f"{self.base}/users/{user_id}")
        return resp  # not resp.json()

    @retry_on_exception()
    def update_user(self, user_id: int, payload: dict):
        url = urljoin(self.base, f"users/{user_id}")
        logger.info(f"PUT {url} payload={payload}")
        resp = self.session.put(url, json=payload, timeout=10)
        try:
            return resp.json()
        except Exception:
            return {"code": resp.status_code, "msg": resp.text, "data": None}

    @retry_on_exception()
    def delete_user(self, user_id):
        resp = self.session.delete(f"{self.base}/users/{user_id}")
        return resp

    @retry_on_exception()
    def list_users(self, params: dict = None):
        url = urljoin(self.base, "users")
        logger.info(f"GET {url} params={params}")
        resp = self.session.get(url, params=params, timeout=10)
        return resp  # <- make sure it's the Response object, not resp.json()


