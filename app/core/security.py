from datetime import UTC, timedelta,datetime
from typing import Any

import jwt
from pwdlib import PasswordHash

from app.core.config import Settings, get_settings

passwordhash: PasswordHash = PasswordHash.recommended()

def hash_password(password: str) -> str:
	"""Hash a password using the recommended hashing algorithm."""
	return passwordhash.hash(password)

def verify_password(password: str, hashed: str) -> bool:
	"""Verify a password against a hashed password."""
	return passwordhash.verify(password, hash=hashed)

def create_access_token(user_id:str) -> str:
	settings: Any = get_settings()
	now:Any = datetime.now(UTC)
	payload: dict[str, Any] = {
		"sub": user_id,
		"iat": now,
		"exp": now + timedelta(minutes=settings.ACCESS_TOKEN_MINUTES),
	}
	return jwt.encode(
		payload, 
		settings.JWT_SECRET_KEY.get_secret_value(),
		algorithm=settings.JWT_ALGORITHM
	)
def decode_access_token(token: str) -> dict[str, Any] | None:
	"""The payload if the signature and expiration are valid, otherwise None."""
	settings: Settings = get_settings()
	try:
		return jwt.decode(
			jwt=token,
			key=settings.JWT_SECRET_KEY.get_secret_value(),
			algorithms=[settings.JWT_ALGORITHM],
		)
	except jwt.InvalidTokenError:
		return None