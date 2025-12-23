PUBLIC_PATHS = [
    "/auth/login",
    "/auth/register",
    "/health",
]
from fastapi import Depends, HTTPException, status,Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt
from app.core.config import settings

# JWT TOKENS
JWT_SECRET_KEY = settings.JWT_SECRET_KEY
JWT_ALGORITHM = settings.JWT_ALGORITHM

import httpx

AUTH_INTROSPECTION_URL = "http://localhost:8080/auth/introspect"

async def introspect_token(token: str) -> dict:
    async with httpx.AsyncClient(timeout=5) as client:
        response = await client.post(
            AUTH_INTROSPECTION_URL,
            json={"token": token}
        )

    if response.status_code != 200:
        return {"active": False}

    return response.json()


async def verify_access_token(
    request:Request ,
):
    token = request.headers.get("Authorization")
    if token is None or not token.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authorization header missing or invalid",
        ) 
    token = token.split(" ")[1]  # Extract the token part

    result = await introspect_token(token)
    print(result)
    return result

    # try:
    #     payload = jwt.decode(token, key=JWT_SECRET_KEY, algorithms=[JWT_ALGORITHM])

    #     # Add user's payload to request state
    #     request.state.user = payload  

    #     return payload  

    # except jwt.exceptions.InvalidSignatureError:
    #     raise HTTPException(
    #         status_code=status.HTTP_401_UNAUTHORIZED,
    #         detail="ErrorMessages.INVALID_AUTHORIZATION_TOKEN",
    #     )
    # except jwt.exceptions.InvalidTokenError:
    #     raise HTTPException(
    #         status_code=status.HTTP_401_UNAUTHORIZED,
    #         detail="ErrorMessages.INVALID_AUTHORIZATION_TOKEN",
    #     )
    # except Exception:
    #     raise HTTPException(
    #         status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
    #         detail="ErrorMessages.INTERNAL_SERVER_ERROR",
    #     )


