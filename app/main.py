from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference
from app.routes.todos import todo_router

app = FastAPI(title="Devscale Assignment 1", version="1.0")

app.include_router(todo_router)


@app.get("/scalar", include_in_schema=False)
async def scalar_html():
    if app.openapi_url is None:
        raise ValueError
    return get_scalar_api_reference(openapi_url=app.openapi_url, title=app.title)
