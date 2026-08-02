from fastapi import FastAPI
from routers.books import router

app = FastAPI(title="Library Management API")

app.include_router(router)