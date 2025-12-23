from fastapi import FastAPI
from app.routes.proxy import router as proxy_router

app = FastAPI(title="API Gateway")

app.include_router(proxy_router)
