from app.schemas import ReviewOut,ReviewCreate,ReviewOut
from sqlalchemy.orm import Session
from app.models import User
from fastapi import APIRouter,Depends,HTTPException
from app.database import get_db
from app.crud import get_course,get_enrollment,get_review,create_review,get_reviews,delete_review,get_review_by_id
from app.auth import get_current_student
from app.exceptions import CourseNotFound,NotEnrolled,AlreadyReviewed,PermissionDenied

router = APIRouter()

#创建评价
# 权限依赖用哪个？
# 课程存不存在？不存在怎么办？
# 学生有没有报名这门课？用 crud 哪个函数查？没报名怎么办（抛哪个异常）？
# 学生有没有评价过这门课？怎么判断？（提示： crud 里没有现成的 get_review 函数，你需要用什么方式检查？想想有没有类似 get_enrollment 的模式）
# 满足条件后调 crud 哪个函数创建评价？返回什么？

@router.post('/{course_id}/reviews',status_code=201,response_model=ReviewOut)
def create_review_api(course_id:int,
                      review_data:ReviewCreate,
                      db:Session = Depends(get_db),
                      current_user:User = Depends(get_current_student)):
    if get_course(db,course_id) is None:
        raise CourseNotFound()
    if get_enrollment(db,current_user.id,course_id) is None:
        raise NotEnrolled()
    if get_review(db,current_user.id,course_id):
        raise AlreadyReviewed()
    return create_review(db,current_user.id,course_id,review_data)


#评价列表
# 需要认证吗？
# 调 crud 哪个函数？
# response_model 用什么类型？（列表用什么包裹？）
@router.get('/{course_id}/reviews',status_code=200,response_model=list[ReviewOut])
def list_reviews(course_id:int,db:Session = Depends(get_db)):
    return get_reviews(db,course_id)

#删除评价
# 权限依赖用哪个？删除评价需要什么角色？
# 怎么判断"是不是我自己的评价"？（提示：查出评价后，比较 review.student_id 和 current_user.id）
# 评价不存在怎么办？
# 调 crud 哪个函数删除？
@router.delete('/{course_id}/reviews/{review_id}',status_code=204)
def delete_review_api(course_id:int,
                      review_id:int,
                      db:Session = Depends(get_db),
                      current_user:User = Depends(get_current_student)):
    review = get_review_by_id(db,review_id)
    if review is None:
        raise HTTPException(status_code=404,detail='评价不存在')
    if review.student_id != current_user.id:
        raise PermissionDenied(detail='你只能删除自己的评价')

    delete_review(db,review_id)