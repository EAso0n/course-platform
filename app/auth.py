import bcrypt
import jwt
from datetime import datetime,timedelta,timezone
from app.config import settings
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends,HTTPException
from sqlalchemy.orm import Session
from app.models import User
from app.database import get_db

# 密码哈希：

# 用 bcrypt 库，不用 passlib
# 两个函数：hash_password（注册时用）和 verify_password（登录时用）
# bcrypt.hashpw() 需要 bytes 类型，所以要 .encode() 转码
# bcrypt.gensalt() 生成盐值
# 返回的也是 bytes，需要 .decode() 转回字符串存数据库

def hash_password(password:str)->str:
    salt = bcrypt.gensalt()
    hashed_password_bytes = bcrypt.hashpw(password.encode('utf-8'),salt)
    return hashed_password_bytes.decode('utf-8')

def verify_password(hashed_password:str,password:str)->bool:
    return bcrypt.checkpw(password.encode('utf-8'),hashed_password.encode('utf-8'))


# JWT 工具：

# 用 PyJWT 库，import 时写 import jwt
# 两个函数：create_access_token（登录时签发）和 decode_access_token（验证时解码）
# 签发时需要：payload（要加密的数据，比如 {"sub": username}）、SECRET_KEY、ALGORITHM、过期时间 exp
# 解码时需要：token、SECRET_KEY、ALGORITHM，用 try-except 捕获过期/无效异常

SECRET_KEY = settings.secret_key
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def create_access_token(data:dict)->str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({'exp':expire})
    return jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)

def decode_access_token(token:str)->dict|None:
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        return payload
    except jwt.PyJWTError:
        return None
    
oauth2_scheme = OAuth2PasswordBearer(tokenUrl='auth/login')

# 函数 1：get_current_user
# 这是核心。它接收 token，解码，查用户。需要：

# 参数：token: str = Depends(oauth2_scheme) 和 db: Session = Depends(get_db)
# 调用 decode_access_token(token)，返回 None 就抛 401
# 从 payload 取 "sub" 拿到用户名
# 查数据库 db.query(User).filter(User.username == username).first()
# 用户不存在抛 401
# 返回 User 对象

def get_current_user(token:str = Depends(oauth2_scheme),db:Session = Depends(get_db)):
    payload = decode_access_token(token)
    if payload is None:
        raise HTTPException(status_code=401,detail='令牌无效或已过期')
    username = payload.get('sub')
    if username is None:
        raise HTTPException(status_code=401, detail="令牌无效")
    user = db.query(User).filter(User.username==username).first()

    if user is None:
        raise HTTPException(status_code=401, detail="用户不存在")

    return user


# 函数 2：get_current_instructor
# 嵌套依赖 get_current_user，检查 role：

# 参数：current_user: User = Depends(get_current_user)
# 如果 current_user.role != "instructor"，抛 403
# 返回 current_user
def get_current_instructor(current_user:User = Depends(get_current_user)):
    if current_user.role != 'instructor':
        raise HTTPException(status_code=403,detail='该角色非教师')
    return current_user

# 函数 3：get_current_student
# 和上面一样，但检查 role != "student"
def get_current_student(current_user:User = Depends(get_current_user)):
    if current_user.role != 'student':
        raise HTTPException(status_code=403,detail='该角色非学生')
    return current_user