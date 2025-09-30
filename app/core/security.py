from datetime import datetime, timedelta, timezone
from http.client import HTTPException

import jwt
from fastapi.security import OAuth2PasswordBearer
from pwdlib import PasswordHash
from app.environment import environment_settings

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

class SecurityService:
    def __init__(
            self,
            secret_key: str,
            algorithm: str = "HS256",
            access_token_expire_minutes: int = 60
    ):
        self.secret_key = secret_key
        self.algorithm = algorithm
        self.access_token_expire_minutes = access_token_expire_minutes
        self.password_hash = PasswordHash.recommended()

    def verify_password(self, plain: str, hashed: str) -> bool:
        return self.password_hash.verify(plain, hashed)

    # python
    def get_password_hash(self, password: str) -> str:
        if len(password.encode("utf-8")) > 72:
            raise ValueError("Password must be 72 bytes or fewer.")
        return self.password_hash.hash(password)

    def create_access_token(self, data: dict, expires_delta: timedelta | None = None) -> str:
        to_encode = data.copy()
        expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=self.access_token_expire_minutes))
        to_encode.update({"exp": expire})
        return jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)

    def decode_access_token(self, token: str):
        return jwt.decode(token, self.secret_key, algorithms=[self.algorithm])

    def create_refresh_token(self, data: dict, expires_delta: timedelta | None = None) -> str:
        to_encode = data.copy()
        expire = datetime.now(timezone.utc) + (expires_delta or timedelta(days=7))
        to_encode.update({"exp": expire, "type": "refresh"})
        return jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)

    def decode_refresh_token(self, token: str):
        data = jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
        if data.get("type") != "refresh":
            raise HTTPException("Invalid token type")
        return data



security_service = SecurityService(
    secret_key=environment_settings.jwt_secret,
    algorithm="HS256",
    access_token_expire_minutes=120,
)


def get_security_service():
    return security_service