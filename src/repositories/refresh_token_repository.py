import hashlib

from sqlalchemy.orm import Session
from src.models.db.refresh_token import RefreshToken

class RefreshTokenRepository:
    def __init__(self, db: Session):
        self.db = db

    @staticmethod
    def _hash_token(token: str) -> str:
        return hashlib.sha256(token.encode("utf-8")).hexdigest()

    def save(self, refresh_token: RefreshToken) -> RefreshToken:
        refresh_token.token = self._hash_token(refresh_token.token)
        self.db.add(refresh_token)
        self.db.flush() # Disimpan di sesi lokal, commit dilakukan oleh Service
        return refresh_token

    def get_by_token(self, token: str) -> RefreshToken | None:
        token_hash = self._hash_token(token)
        return self.db.query(RefreshToken).filter(RefreshToken.token == token_hash).first()

    def revoke_all_user_tokens(self, user_id: str) -> None:
        """Mengganti status semua token user menjadi revoked (Fitur Logout Massal)"""
        self.db.query(RefreshToken).filter(
            RefreshToken.user_id == user_id, 
            RefreshToken.revoked == False
        ).update({"revoked": True}, synchronize_session=False)


    def revoke_token(self, token: str) -> None:
        """Mengganti status token menjadi revoked (Fitur Logout)"""
        token_hash = self._hash_token(token)
        self.db.query(RefreshToken).filter(
            RefreshToken.token == token_hash, 
            RefreshToken.revoked == False
        ).update({"revoked": True}, synchronize_session=False)