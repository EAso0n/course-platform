from enum import Enum
from pydantic import BaseModel,Field
from datetime import datetime



#Enum 枚举
class RoleEnum(str,Enum):
    instructor = 'instructor' 
    student = 'student'

class CategoryEnum(str,Enum):
    programming = 'programming' 
    design = 'design'
    business = 'business'

#嵌套子模型
#UserBrief：id, username, email, role（嵌套在课程详情和评价里用）
class UserBrief(BaseModel):
    id:int 
    username:str
    email:str
    role:RoleEnum

    model_config = {"from_attributes": True}


#第三组：用户相关

#UserCreate：username, email, password, role（注册用，不含 id）
class UserCreate(BaseModel):
    username:str = Field(...,min_length=3,max_length=50)
    email:str  = Field(..., pattern=r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$")
    password:str = Field(..., min_length=6, max_length=128)
    role:RoleEnum

#UserOut：id, username, email, role, created_at（返回用，不含密码）
class UserOut(BaseModel):
    id:int 
    username:str
    email:str
    role:RoleEnum
    created_at:datetime

    model_config = {"from_attributes": True}

#课程相关

# CourseCreate
# #title：Field 必填，min_length=1, max_length=200
# description：可选，默认 None
# category：CategoryEnum 类型
# price：Field 必填，ge=0（注意 price 是数字，用 ge 不用 min_length）
# 不需要 instructor_id，它从 token 获取
# 不需要 model_config，输入模型

class CourseCreate(BaseModel):
    title:str = Field(...,min_length=1,max_length=200)
    description : str|None = None
    category:CategoryEnum
    price:float = Field(...,ge=0)

# CourseUpdate（PATCH 专用，这是重点）：

# 所有字段都要 Optional 且默认 None
# 需要从 typing 导入 Optional
# category 的类型是 CategoryEnum | None 或 Optional[CategoryEnum]，默认 None

class CourseUpdate(BaseModel):
    title:str|None = Field(default=None,min_length=1,max_length=200)
    description : str|None = None
    category:CategoryEnum|None = None
    price:float|None = Field(default=None,ge=0)


#CourseBrief（列表页轻量）：

# id, title, category, price, created_at
# 不含 description，不含 instructor 嵌套
# 需要 model_config，输出模型

class CourseBrief(BaseModel):
    id:int
    title:str
    category:CategoryEnum
    price:float
    created_at:datetime

    model_config = {"from_attributes": True}


# CourseDetail（详情页完整）：

# id, title, description, category, price, created_at
# instructor: UserBrief（嵌套模型，这是核心）
# 需要 model_config

class CourseDetail(BaseModel):
    id:int
    title:str
    description:str|None
    category:CategoryEnum
    price:float
    created_at:datetime
    instructor :UserBrief

    model_config = {"from_attributes": True}

#评论相关

# ReviewCreate：

# rating：Field 必填，ge=1, le=5
# comment：可选，max_length=500

class ReviewCreate(BaseModel):
    rating:int = Field(...,ge=1,le=5)
    comment:str | None = Field(None, max_length=500)


# ReviewOut：

# id, rating, comment, created_at
# student: UserBrief（嵌套模型）
# 需要 model_config

class ReviewOut(BaseModel):
    id:int
    rating:int
    comment:str|None
    created_at:datetime
    student:UserBrief

    model_config = {"from_attributes": True}


# Token：

# access_token: str
# token_type: str

class Token(BaseModel):
    access_token:str
    token_type:str