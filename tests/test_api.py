# 约定：所有需要认证的请求都通过 headers 传 Bearer token

# ==================== 认证模块（6 个） ====================

def test_register_success(client):
    response = client.post("/auth/register", json={
        "username": "newuser",
        "email": "newuser@example.com",
        "password": "password123",
        "role": "student",
    })
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "newuser"
    assert data["role"] == "student"
    assert "id" in data and "created_at" in data
    # 响应里绝不能泄露密码
    assert "password" not in data
    assert "hashed_password" not in data


def test_register_duplicate_username(client, student_token):
    # student_token fixture 已经注册过 student01，再注册同名应失败
    response = client.post("/auth/register", json={
        "username": "student01",
        "email": "another@example.com",
        "password": "password123",
        "role": "student",
    })
    assert response.status_code == 409


def test_register_weak_password(client):
    response = client.post("/auth/register", json={
        "username": "weakpwd",
        "email": "weakpwd@example.com",
        "password": "123",          # 不满足 min_length=6
        "role": "student",
    })
    assert response.status_code == 422


def test_login_success(client, student_token):
    response = client.post("/auth/login", data={
        "username": "student01",
        "password": "password123",
    })
    assert response.status_code == 200
    assert "access_token" in response.json()


def test_login_wrong_password(client, student_token):
    response = client.post("/auth/login", data={
        "username": "student01",
        "password": "wrongpassword",
    })
    assert response.status_code == 401


def test_me_requires_auth(client):
    response = client.get("/auth/me")
    assert response.status_code == 401


# ==================== 课程模块（7 个） ====================

def test_create_course_as_instructor(client, instructor_token):
    response = client.post("/courses/", json={
        "title": "Python 入门",
        "description": "零基础",
        "category": "programming",
        "price": 49.9,
    }, headers={"Authorization": f"Bearer {instructor_token}"})
    assert response.status_code == 201
    data = response.json()
    # 验证嵌套 instructor 被正确序列化（from_attributes 的成果）
    assert data["instructor"]["username"] == "teacher01"


def test_create_course_as_student(client, student_token):
    response = client.post("/courses/", json={
        "title": "越权课程",
        "category": "design",
        "price": 10.0,
    }, headers={"Authorization": f"Bearer {student_token}"})
    assert response.status_code == 403


def test_list_courses(client, course_id):
    response = client.get("/courses/")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_course_detail(client, course_id):
    response = client.get(f"/courses/{course_id}")
    assert response.status_code == 200
    assert response.json()["title"] == "FastAPI 实战"


def test_get_course_not_found(client):
    response = client.get("/courses/9999")
    assert response.status_code == 404


def test_update_course_partial(client, instructor_token, course_id):
    # 只传 title，验证 PATCH 语义：其他字段必须保持不变
    response = client.patch(
        f"/courses/{course_id}",
        json={"title": "FastAPI 进阶"},
        headers={"Authorization": f"Bearer {instructor_token}"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "FastAPI 进阶"
    assert data["price"] == 99.0            # 没传的字段没被清空
    assert data["category"] == "programming"


def test_update_course_by_student(client, student_token, course_id):
    response = client.patch(
        f"/courses/{course_id}",
        json={"title": "篡改"},
        headers={"Authorization": f"Bearer {student_token}"},
    )
    assert response.status_code == 403


# ==================== 报名模块（2 个） ====================

def test_enroll_success(client, student_token, course_id):
    response = client.post(
        f"/courses/{course_id}/enroll",
        headers={"Authorization": f"Bearer {student_token}"},
    )
    assert response.status_code == 201


def test_enroll_duplicate(client, student_token, course_id):
    headers = {"Authorization": f"Bearer {student_token}"}
    client.post(f"/courses/{course_id}/enroll", headers=headers)
    response = client.post(f"/courses/{course_id}/enroll", headers=headers)
    assert response.status_code == 400


# ==================== 评价模块（3 个） ====================

def test_create_review(client, student_token, course_id):
    headers = {"Authorization": f"Bearer {student_token}"}
    client.post(f"/courses/{course_id}/enroll", headers=headers)
    response = client.post(
        f"/courses/{course_id}/reviews",
        json={"rating": 5, "comment": "讲得很好"},
        headers=headers,
    )
    assert response.status_code == 201
    assert response.json()["student"]["username"] == "student01"


def test_review_without_enroll(client, student_token, course_id):
    # 没报名就评价 → 403
    response = client.post(
        f"/courses/{course_id}/reviews",
        json={"rating": 5},
        headers={"Authorization": f"Bearer {student_token}"},
    )
    assert response.status_code == 403


def test_review_duplicate(client, student_token, course_id):
    headers = {"Authorization": f"Bearer {student_token}"}
    client.post(f"/courses/{course_id}/enroll", headers=headers)
    client.post(f"/courses/{course_id}/reviews",
                json={"rating": 5}, headers=headers)
    response = client.post(f"/courses/{course_id}/reviews",
                           json={"rating": 4}, headers=headers)
    assert response.status_code == 400
