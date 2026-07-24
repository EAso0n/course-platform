import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from fastapi.testclient import TestClient

from app.main import app
from app.database import Base, get_db

# 内存数据库 + StaticPool：所有线程共享同一个连接，否则 TestClient 找不到表
TEST_DATABASE_URL = "sqlite:///:memory:"

test_engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

TestingSessionLocal = sessionmaker(bind=test_engine, autoflush=False)


def override_get_db():
    """替代真实 get_db 的测试版依赖，返回内存库的 session"""
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


# 全局替换：测试期间所有 Depends(get_db) 都改用内存库
app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(autouse=True)
def setup_db():
    """每个测试函数执行前建表、执行后删表，保证测试之间完全隔离"""
    Base.metadata.create_all(bind=test_engine)
    yield
    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def instructor_token(client):
    """注册并登录一个讲师，返回 token 字符串"""
    client.post("/auth/register", json={
        "username": "teacher01",
        "email": "teacher01@example.com",
        "password": "password123",
        "role": "instructor",
    })
    response = client.post("/auth/login", data={
        "username": "teacher01",
        "password": "password123",
    })
    return response.json()["access_token"]


@pytest.fixture
def student_token(client):
    """注册并登录一个学生，返回 token 字符串"""
    client.post("/auth/register", json={
        "username": "student01",
        "email": "student01@example.com",
        "password": "password123",
        "role": "student",
    })
    response = client.post("/auth/login", data={
        "username": "student01",
        "password": "password123",
    })
    return response.json()["access_token"]


@pytest.fixture
def course_id(client, instructor_token):
    """用讲师账号创建一门课程，返回课程 id（供报名/评价测试使用）"""
    response = client.post("/courses/", json={
        "title": "FastAPI 实战",
        "description": "从零到部署",
        "category": "programming",
        "price": 99.0,
    }, headers={"Authorization": f"Bearer {instructor_token}"})
    return response.json()["id"]
