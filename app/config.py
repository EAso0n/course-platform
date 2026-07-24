from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url:str= 'sqlite:///./course-platform.db'
    secret_key:str= 'ffffoooeee'
    app_title:str = '在线课程平台 API'

    model_config = {'env_file':'.env'}

settings = Settings()