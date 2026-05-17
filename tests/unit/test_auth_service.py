"""Tests for auth service refresh token behavior."""

from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
from unittest.mock import MagicMock
import uuid

import pytest

from src.models.schemas.user import UserCreate, UserLogin
from src.services.auth_service import AuthService


@pytest.fixture
def mock_db():
    return MagicMock()


@pytest.fixture
def mock_user_repo():
    return MagicMock()


@pytest.fixture
def mock_refresh_token_repo():
    return MagicMock()


@pytest.fixture
def auth_service(mock_db, mock_user_repo, mock_refresh_token_repo):
    return AuthService(mock_db, mock_user_repo, mock_refresh_token_repo)


def test_login_returns_refresh_token(auth_service, mock_user_repo, mock_refresh_token_repo, monkeypatch):
    user_id = uuid.uuid4()
    mock_user_repo.get_by_username.return_value = SimpleNamespace(
        id=user_id,
        username="alice",
        password_hash="hashed-password",
    )

    monkeypatch.setattr("src.core.security.verify_password", lambda plain, hashed: True)
    monkeypatch.setattr("src.core.security.create_access_token", lambda data, expires_delta=None: "access-token")
    monkeypatch.setattr("src.core.security.generate_refresh_token", lambda: "refresh-token-raw")

    result = auth_service.login(UserLogin(username="alice", password="secret"))

    saved_refresh_token = mock_refresh_token_repo.save.call_args.args[0]
    assert saved_refresh_token.token == "refresh-token-raw"
    assert result == {"access_token": "access-token", "refresh_token": "refresh-token-raw"}
    auth_service.db.commit.assert_called_once()


def test_renew_access_token_rotates_refresh_token(
    auth_service,
    mock_refresh_token_repo,
    monkeypatch,
):
    user_id = uuid.uuid4()
    mock_refresh_token_repo.get_by_token.return_value = SimpleNamespace(
        user_id=user_id,
        revoked=False,
        expires_at=datetime.now(timezone.utc) + timedelta(days=1),
    )

    monkeypatch.setattr("src.core.security.create_access_token", lambda data, expires_delta=None: "new-access-token")
    monkeypatch.setattr("src.core.security.generate_refresh_token", lambda: "new-refresh-token")

    result = auth_service.renew_access_token("old-refresh-token")

    saved_refresh_token = mock_refresh_token_repo.save.call_args.args[0]
    assert saved_refresh_token.token == "new-refresh-token"
    assert saved_refresh_token.user_id == user_id
    assert mock_refresh_token_repo.revoke_token.call_args.args[0] == "old-refresh-token"
    assert result == {"access_token": "new-access-token", "refresh_token": "new-refresh-token"}
    auth_service.db.commit.assert_called_once()


def test_logout_revokes_refresh_token(auth_service, mock_refresh_token_repo):
    auth_service.logout("refresh-token-raw")

    mock_refresh_token_repo.revoke_token.assert_called_once_with("refresh-token-raw")
    auth_service.db.commit.assert_called_once()