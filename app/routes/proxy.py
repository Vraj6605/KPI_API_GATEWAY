from fastapi import APIRouter, HTTPException, Request, Depends, Response
from app.core.security import verify_access_token
from app.services.http_client import forward_request
import httpx

router = APIRouter()

SERVICE_MAP = {
    "users": "http://localhost:8001",
    "products": "http://localhost:8002",
    "orders": "http://localhost:8003",
    "auth": "http://localhost:8080",
}


@router.api_route(
    "/auth/login",
    methods=["POST"]
)
async def public_login_proxy(request: Request):
    url = "http://localhost:8080/auth/login"

    headers = {
        k: v
        for k, v in request.headers.items()
        if k.lower() not in ("host", "content-length", "connection")
    }

    body = await request.body()

    async with httpx.AsyncClient() as client:
        upstream_response = await client.request(
            method=request.method,
            url=url,
            headers=headers,
            content=body,
        )

    return Response(
        content=upstream_response.content,
        status_code=upstream_response.status_code,
        headers={
            k: v
            for k, v in upstream_response.headers.items()
            if k.lower() not in ("content-length", "connection", "transfer-encoding")
        },
        media_type=upstream_response.headers.get("content-type"),
    )

@router.api_route(
    "/{service}/{path:path}",
    methods=["GET", "POST", "PUT", "DELETE", "PATCH"]
)
async def protected_proxy(
    service: str,
    path: str,
    request: Request,
    user=Depends(verify_access_token),
):
    if service not in SERVICE_MAP:
        raise HTTPException(detail="Service Not Found", status_code=404)
    
    url = f"{SERVICE_MAP[service]}/{service}/{path}"

    headers = {
        k: v
        for k, v in request.headers.items()
        if k.lower() not in ("host", "content-length", "connection")
    }

    body = await request.body()

    async with httpx.AsyncClient() as client:
        upstream_response = await client.request(
            method=request.method,
            url=url,
            headers=headers,
            params=dict(request.query_params),
            content=body,
        )

    return Response(
        content=upstream_response.content,
        status_code=upstream_response.status_code,
        headers={
            k: v
            for k, v in upstream_response.headers.items()
            if k.lower() not in ("content-length", "connection", "transfer-encoding")
        },
        media_type=upstream_response.headers.get("content-type"),
    )


