from app.schemas import CourseBrief,CourseCreate,CourseDetail,CourseUpdate
from sqlalchemy.orm import Session
from app.models import User
from fastapi import APIRouter,Depends
from app.database import get_db
from app.crud import create_course,get_courses,get_course,update_course,delete_course
from app.auth import get_current_instructor
from app.exceptions import CourseNotFound,PermissionDenied

router = APIRouter()


# 状态码	含义	什么时候用
# 200	成功	正常返回
# 201	已创建	POST 创建资源成功
# 400	请求错误	参数格式对但逻辑不对（如密码太弱）
# 401	未认证	没登录或 token 失效
# 403	无权限	登录了但没权限操作
# 404	找不到	资源不存在
# 409	冲突	资源已存在、状态冲突（如重复领养）
# 422	校验失败	Pydantic 类型/约束校验不过
# 500	服务器错误	代码 bug、数据库挂了


#创建课程
@router.post('/',status_code=201,response_model=CourseDetail)
def create_course_api(course_data:CourseCreate,
                  db:Session = Depends(get_db),
                  current_user:User = Depends(get_current_instructor)):
    return create_course(db,course_data,instructor_id=current_user.id)

#课程列表
@router.get('/',status_code=200,response_model=list[CourseBrief])
def list_courses(db: Session = Depends(get_db),
                skip: int = 0,
                limit: int = 10,
                search: str | None = None,
                category: str | None = None,
                sort: str = "newest"):
    courses,_ = get_courses(db,skip,limit,search,category,sort)
    return courses

#课程详情
@router.get('/{course_id}',status_code=200,response_model=CourseDetail)
def get_course_detail(course_id:int,db:Session = Depends(get_db)):
    course = get_course(db,course_id)
    if course is None:
        raise CourseNotFound()
    return course

#更新课程
@router.patch('/{course_id}',response_model=CourseDetail,status_code=200)
def update_course_api(course_id:int,
                      update_course_data:CourseUpdate,
                      db:Session = Depends(get_db),
                      current_user:User = Depends(get_current_instructor)):
    course = get_course(db,course_id)
    if course is None:
        raise CourseNotFound()
    if current_user.id != course.instructor_id:
        raise PermissionDenied(detail='你只能更新自己的课程')
    return update_course(db,course_id,update_course_data)


#删除课程
@router.delete('/{course_id}',status_code=204)
def delete_course_api(course_id:int,
                      db:Session = Depends(get_db),
                      current_user:User = Depends(get_current_instructor)):
    course = get_course(db,course_id)
    if course is None:
        raise CourseNotFound()
    if current_user.id != course.instructor_id:
        raise PermissionDenied(detail='你只能删除自己的课程')
    delete_course(db,course_id)