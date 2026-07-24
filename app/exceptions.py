from fastapi import HTTPException

class CourseNotFound(HTTPException):
    def __init__(self):
        super().__init__(status_code = 404, detail='课程不存在')

class PermissionDenied(HTTPException):
    def __init__(self, detail:str = '权限不足'):
        super().__init__(status_code = 403, detail = detail)

class AlreadyEnrolled(HTTPException):
    def __init__(self):
        super().__init__(status_code = 400, detail='重复报名')

class NotEnrolled(HTTPException):
    def __init__(self):
        super().__init__(status_code = 403, detail='未报名就评价')

class AlreadyReviewed(HTTPException):
    def __init__(self):
        super().__init__(status_code = 400, detail='重复评价')

class UserNotFound(HTTPException):
    def __init__(self):
        super().__init__(status_code = 404, detail='用户不存在')    