import httpx

async def forward_request(
    method: str,
    url: str,
    headers: dict,
    params: dict = None,
    json: dict = None,
):
    async with httpx.AsyncClient() as client:
        response = await client.request(
            method=method,
            url=url,
            headers=headers,
            params=params,
            json=json,
            timeout=10,
        )

    return response
