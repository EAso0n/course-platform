from app.schemas import UserCreate,UserOut
from sqlalchemy.orm import Session
from app.models import User
from fastapi import APIRouter,Depends,HTTPException
from app.database import get_db
from app.crud import get_user_by_username,get_user_by_email,create_user
from app.auth import hash_password,verify_password,create_access_token,get_current_user
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter()

# | POST /auth/register | 创建用户 | 201 |
# | POST /auth/login | 验证密码，签发 token（没有创建新资源） | 200 |
# | GET /auth/me | 查询当前用户 | 200 |


#注册接口
    # 1. 检查用户名是否已存在
    # 2. 检查邮箱是否已存在
    # 3. 哈希密码
    # 4. 创建用户
    # 5. 返回用户

@router.post('/register',response_model=UserOut,status_code=201)
def register(user_data:UserCreate,db:Session = Depends(get_db)):
    if get_user_by_username(db,user_data.username):
        raise HTTPException(status_code=409,detail='该用户已存在')
    if get_user_by_email(db,user_data.email):
        raise HTTPException(status_code=409,detail='该用户已存在')
    hashed_password = hash_password(user_data.password)
    return create_user(db,user_data,hashed_password)


#登录接口
    # form_data.username 和 form_data.password 自动从表单提取
    # 1. 查用户
    # 2. 验证密码
    # 3. 签发 token
    # 4. 返回 {"access_token": token, "token_type": "bearer"}

@router.post('/login',status_code=200)
def login(form_data:OAuth2PasswordRequestForm = Depends(),db:Session = Depends(get_db)):
    db_user = get_user_by_username(db,form_data.username)
    if db_user is None:
        raise HTTPException(status_code=401, detail='用户名或密码错误')
    result = verify_password(db_user.hashed_password,form_data.password)
    if result:
        token = create_access_token(data={'sub':db_user.username})
        return {'access_token':token,'token_type':'bearer'}
    else:
        raise HTTPException(status_code=401, detail='用户名或密码错误')    

#当前用户
@router.get('/me',status_code=200,response_model=UserOut)
def read_current_user(current_user:User = Depends(get_current_user)):
    return current_user


    
    