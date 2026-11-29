"""
FastAPI JWT authentication dependency.

Provides a reusable `get_current_user` dependency that extracts a Bearer
token from the Authorization header, validates it as a JWT, and returns
the associated user. Intended to be used with `Depends()` in route
handlers that require authentication.
"""

import os
from datetime import datetime, timezone

import jwt
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel

# Secret and algorithm should come from environment/config in production.
JWT_SECRET = os.environ.get("JWT_SECRET", "change-me-in-production")
JWT_ALGORITHM = "HS256"

bearer_scheme = HTTPBearer(auto_error=True)


class User(BaseModel):
    id: str
    username: str
    roles: list[str] = []


def _decode_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired",
            headers={"WWW-Authenticate": "Bearer"},
        )
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Defensive check in case exp validation is disabled upstream.
    exp = payload.get("exp")
    if exp is not None and datetime.fromtimestamp(exp, tz=timezone.utc) < datetime.now(timezone.utc):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return payload


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
) -> User:
    """Validate the bearer JWT and return the current authenticated user."""
    payload = _decode_token(credentials.credentials)

    user_id = payload.get("sub")
    username = payload.get("username")
    if not user_id or not username:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token payload missing required claims",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return User(id=user_id, username=username, roles=payload.get("roles", []))


app = FastAPI()


@app.get("/me")
async def read_current_user(current_user: User = Depends(get_current_user)):
    return current_user
