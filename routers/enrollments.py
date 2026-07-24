from app.schemas import CourseBrief
from sqlalchemy.orm import Session
from app.models import User
from fastapi import APIRouter,Depends
from app.database import get_db
from app.crud import get_course,get_enrollment,create_enrollment,get_user_enrollments
from app.auth import get_current_student
from app.exceptions import CourseNotFound,AlreadyEnrolled

router = APIRouter()


#报名课程
# 权限依赖用哪个？（讲师能报名吗？）
# 课程存不存在要不要查？不存在怎么办？
# 重复报名怎么判断？用 crud 里的哪个函数？
# 满足条件后调 crud 哪个函数创建报名记录？
# 返回什么？状态码多少？
@router.post('/{course_id}/enroll',status_code=201)
def enroll_course(course_id:int,
                  db:Session = Depends(get_db),
                  current_user:User = Depends(get_current_student)):
    course = get_course(db,course_id)
    if course is None:
        raise CourseNotFound()
    enrollment = get_enrollment(db,current_user.id,course_id)
    if enrollment:
        raise AlreadyEnrolled()
    return create_enrollment(db,current_user.id,course_id)

#我的课程
# 权限依赖用哪个？（只要登录就行，还是必须是学生？）
# 怎么拿到当前用户的 id？
# 调 crud 哪个函数查已报名课程？
# response_model 用什么？返回的是课程列表还是报名记录列表？
@router.get('/me/enrollments',status_code=200,response_model=list[CourseBrief])
def my_courses(db:Session = Depends(get_db),
               current_user:User = Depends(get_current_student)):
    return get_user_enrollments(db,current_user.id)