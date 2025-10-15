import pytest
from api.users import UserAPI
from common.config import CONFIG


@pytest.fixture(scope="session")
def api_client():
    token = "VALID_TOKEN_HERE"
    return UserAPI(token=token)

@pytest.fixture
def new_user_data():
    # Make sure CONFIG is never None
    test_account_cfg = CONFIG or {}
    test_account_cfg = test_account_cfg.get("test_account", {}) or {}
    prefix = test_account_cfg.get("username_prefix", "autotest")

    return {
        "username": f"{prefix}_user",
        "email": f"{prefix}_user@example.com",
        "password": "Password123!"
    }

@pytest.fixture
def created_user(api_client, new_user_data):
    resp = api_client.create_user(**new_user_data)
    if resp.status_code == 403:
        pytest.skip("Skipping created_user fixture: API returned 403 Forbidden")
    assert resp.status_code in (200, 201)
    return resp.json()["data"]["id"]
