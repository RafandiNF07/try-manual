"""Tests for refresh token repository behavior."""

from datetime import datetime, timedelta, timezone

from src.models.db.refresh_token import RefreshToken
from src.models.db.user import User
from src.repositories.refresh_token_repository import RefreshTokenRepository


def test_refresh_token_repository_hashes_and_finds_token(db):
    user = User(username="alice", password_hash="hashed-password")
    db.add(user)
    db.commit()

    repository = RefreshTokenRepository(db)
    raw_token = "plain-refresh-token"
    refresh_token = RefreshToken(
        user_id=user.id,
        token=raw_token,
        expires_at=datetime.now(timezone.utc) + timedelta(days=7),
    )

    saved_refresh_token = repository.save(refresh_token)

    assert saved_refresh_token.token != raw_token
    assert len(saved_refresh_token.token) == 64

    fetched_refresh_token = repository.get_by_token(raw_token)

    assert fetched_refresh_token is not None
    assert fetched_refresh_token.id == saved_refresh_token.id

    repository.revoke_token(raw_token)
    db.commit()

    revoked_refresh_token = repository.get_by_token(raw_token)
    assert revoked_refresh_token is not None
    assert revoked_refresh_token.revoked is True