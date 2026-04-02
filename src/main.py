import uvicorn
from fastapi import FastAPI, Request, Response
from loguru import logger

from src.router import router

app = FastAPI(
    title="Video Storage",
    root_path="/",
)

app.include_router(router)

@app.middleware("http")
async def exception_handler(request:Request, call_next):
    try:
        response = await call_next(request)
        return response
    except Exception as e:
        logger.error(e)
        return Response(
            status_code=400,
            content={"message": repr(e)},
        )


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
