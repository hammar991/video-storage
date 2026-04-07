import uvicorn
from fastapi import FastAPI, Request, Response
from loguru import logger

from src.router import router
from src.schemas.entity import init_db, Video
from src.adapter.sql import engine


async def lifespan(app_current: FastAPI):
    _= app_current
    logger.info("正在连接数据库...")

    init_db(engine)
    logger.info("数据库初始化已完成!")
    yield

    logger.info("应用关闭，已释放资源...")


app = FastAPI(
    title="Video Storage",
    root_path="/",
    lifespan=lifespan,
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
