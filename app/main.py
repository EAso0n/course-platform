from fastapi import FastAPI,Request
from app.config import settings
from fastapi.middleware.cors import CORSMiddleware
import time
from routers import auth,courses,enrollments,reviews
from app.database import Base,engine

#所有模型的建表语句一次性发给数据库执行
Base.metadata.create_all(bind=engine)

#fastapi实例
app = FastAPI(title=settings.app_title)

#挂载
app.include_router(auth.router,prefix='/auth',tags=['认证接口'])
app.include_router(courses.router,prefix='/courses',tags=['课程接口'])
app.include_router(enrollments.router,prefix='/courses',tags=['报名接口'])
app.include_router(reviews.router,prefix='/courses',tags=['评价接口'])

#跨域
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # 允许来自 3000 端口的请求
    allow_credentials=True,                     # 允许带 Cookie 一起发
    allow_methods=["*"],                        # 允许什么 GET/POST 等方法
    allow_headers=["*"],                        # 允许什么请求头
)

#请求计时中间件
@app.middleware('http')
async def add_time(request:Request,call_next):
    start = time.time()
    response = await call_next(request)
    duration= time.time()-start
    response.headers['X-Time'] = str(duration)
    print(f"{request.method} {request.url.path} → {response.status_code} ({duration:.3f}s)")
    return response

@app.get('/')
def root():
    return {'message':'欢迎使用本系统'}