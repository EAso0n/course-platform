from app.schemas import UserCreate,CourseCreate,CourseUpdate,ReviewCreate
from app.models import User,Course,Review,Enrollment
from sqlalchemy.orm import Session
from app.exceptions import CourseNotFound
from sqlalchemy import func



#用户相关
# get_user_by_username 和 get_user_by_email 结构一样，都是 .filter(条件).first()
# create_user 接收 user_data: UserCreate 和 hashed_password: str（密码已经在路由层哈希过了，crud 只管存）。
# 创建时要用 User(username=..., email=..., hashed_password=..., role=...)，user_data.password 不要存
# get_user_by_id 和 get_user_by_username 类似，只是过滤条件换成 User.id == user_id
# 所有函数第一个参数都是 db: Session
# 需要从 app.models 导入 User，从 app.schemas 导入 UserCreate

def create_user(db:Session,user_data:UserCreate,hashed_password:str)->User:
    db_user = User(username = user_data.username,
                   email = user_data.email,
                   hashed_password = hashed_password,
                   role = user_data.role)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_user_by_username(db:Session,username:str)->User|None:
    return db.query(User).filter(User.username == username).first()


def get_user_by_email(db:Session,email:str)->User|None:
    return db.query(User).filter(User.email == email).first()



def get_user_by_id(db:Session,user_id:int)->User|None:
    return db.query(User).filter(User.id == user_id).first()


# 课程相关 
# 先写简单的 4 个：create_course、get_course、delete_course、get_average_rating
# 提示：

# create_course：接收 course_data: CourseCreate 和 instructor_id: int。
# 创建 Course 对象时，category 要存字符串值——course_data.category 是 Enum，但因为它继承了 (str, Enum)，直接传就行，SQLAlchemy 会存 "programming" 这样的字符串
# get_course：按 course_id 查询单个课程，.filter(Course.id == course_id).first()
# delete_course：先查出来，不存在就抛 CourseNotFound()，存在就 db.delete(course) + db.commit()
# get_average_rating：查询某课程所有评价的评分平均值。用 SQLAlchemy 的 func.avg(Review.rating)。
# 需要从 sqlalchemy 导入 func，从 app.models 导入 Review。返回 float | None（没人评价时返回 None）

def create_course(db:Session,course_data:CourseCreate,instructor_id: int)->Course:
    db_course = Course(title = course_data.title,
                       description = course_data.description,
                       category = course_data.category,
                       price = course_data.price,
                       instructor_id = instructor_id)
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course


def get_course(db:Session,course_id:int)->Course|None:
    return db.query(Course).filter(Course.id == course_id).first()


def delete_course(db:Session,course_id:int)->None:
    db_course = get_course(db,course_id)
    if db_course is None:
        raise CourseNotFound()
    db.delete(db_course)
    db.commit()


def get_average_rating(db:Session,course_id:int)->float|None:
    # .scalar() 返回查询的第一个值（适用于聚合查询），没人评价时返回 None
    return db.query(func.avg(Review.rating)).filter(Review.course_id == course_id).scalar()


def get_courses(
    db: Session,
    skip: int = 0,
    limit: int = 10,
    search: str | None = None,
    category: str | None = None,
    sort: str = "newest",
) -> tuple[list[Course], int]:
    
    query = db.query(Course)
    if search:
        query = query.filter(Course.title.ilike(f'%{search}%')) 
    if category:
        query = query.filter(Course.category == category) 

    if sort == 'price_asc':
        query = query.order_by(Course.price.asc())
    elif sort == 'price_desc':
        query = query.order_by(Course.price.desc())
    elif sort == 'oldest':
        query = query.order_by(Course.created_at.asc())
    else:
        query = query.order_by(Course.created_at.desc())

    total = query.count()

    courses = query.offset(skip).limit(limit).all()

    return courses,total


def update_course(db:Session,course_id:int,update_course_data:CourseUpdate)->Course:
    db_course = get_course(db,course_id)
    if db_course is None:
        raise CourseNotFound()
    
    update_dict= update_course_data.model_dump(exclude_unset=True)

    for field,value in update_dict.items():
        setattr(db_course,field,value)

    db.commit()
    db.refresh(db_course)
    return db_course



#报名相关


# | create_enrollment(db, student_id, course_id) | 创建 Enrollment 对象，add/commit/refresh |
# | get_enrollment(db, student_id, course_id) | 查报名记录，用于检查是否重复报名，.filter(Enrollment.student_id == student_id, Enrollment.course_id == course_id).first() |
# | get_user_enrollments(db, user_id) | 查用户报名的所有课程（不是报名记录），
# 需要 join 或通过 relationship 查。提示：db.query(Course).join(Enrollment, Enrollment.course_id == Course.id).filter(Enrollment.student_id == user_id).all() |
# | get_enrollment_by_id(db, enrollment_id) | 按 id 查单条报名记录 |
# | delete_enrollment(db, enrollment_id) | 先查出来，不存在抛异常，存在就 delete + commit |


def create_enrollment(db:Session, student_id:int, course_id:int)->Enrollment:
    db_enrollment = Enrollment(student_id = student_id,course_id = course_id)
    db.add(db_enrollment)
    db.commit()
    db.refresh(db_enrollment)
    return db_enrollment

def get_enrollment(db:Session, student_id:int, course_id:int)->Enrollment|None:
    return db.query(Enrollment).filter(Enrollment.student_id == student_id, Enrollment.course_id == course_id).first()


def get_user_enrollments(db:Session, user_id:int)->list[Course]|None:
    return db.query(Course).join(Enrollment, Enrollment.course_id == Course.id).filter(Enrollment.student_id == user_id).all()

def get_enrollment_by_id(db:Session, enrollment_id:int)->Enrollment|None:
    return db.query(Enrollment).filter(Enrollment.id == enrollment_id).first()

def delete_enrollment(db:Session, enrollment_id:int)->None:
    db_enrollment = get_enrollment_by_id(db,enrollment_id)
    if db_enrollment is None:
        return
    db.delete(db_enrollment)
    db.commit()


#评价相关

# | create_review(db, student_id, course_id, review_data) | 创建 Review 对象，注意 review_data.rating 和 review_data.comment 从 schema 取 |
# | get_reviews(db, course_id) | 查某课程的所有评价，.filter(Review.course_id == course_id).all() |
# | get_review_by_id(db, review_id) | 按 id 查单条评价 |
# | delete_review(db, review_id) | 先查，不存在抛异常，存在就 delete + commit |


def create_review(db:Session, student_id:int, course_id:int, review_data:ReviewCreate)->Review:
    db_review = Review(student_id = student_id,
                       course_id = course_id,
                       rating = review_data.rating,
                       comment = review_data.comment)
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review

def get_reviews(db:Session, course_id:int)->list[Review]|None:
    return db.query(Review).filter(Review.course_id == course_id).all()

def get_review_by_id(db:Session, review_id:int)->Review|None:
    return db.query(Review).filter(Review.id == review_id).first()

def delete_review(db:Session, review_id:int)->None:
    db_review = get_review_by_id(db,review_id)
    if db_review is None:
        return
    db.delete(db_review)
    db.commit()

def get_review(db:Session, student_id:int, course_id:int)->Review|None:
    return db.query(Review).filter(Review.student_id == student_id, Review.course_id == course_id).first()
    