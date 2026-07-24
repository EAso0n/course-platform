from sqlalchemy import Column,String,Integer,DateTime,Text,Float,ForeignKey,UniqueConstraint
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime,timezone

#User 表
class User(Base):
    __tablename__ = 'user'

    id = Column(Integer,primary_key=True, autoincrement=True,nullable=False)
    username = Column(String(50),index=True,unique=True,nullable=False)
    email = Column(String(100),unique=True,nullable=False)
    hashed_password = Column(String(255),nullable=False)
    role = Column(String(20),nullable=False)
    created_at = Column(DateTime,default=lambda : datetime.now(timezone.utc))

    courses = relationship('Course',back_populates='instructor')
    enrollments = relationship('Enrollment',back_populates='student')
    reviews = relationship('Review',back_populates='student')


#Course表
class Course(Base):
    __tablename__ = 'course'

    id = Column(Integer,primary_key=True, autoincrement=True,nullable=False)
    title = Column(String(200),nullable=False)
    description = Column(Text,nullable=True)
    category = Column(String(50),nullable=False)
    price = Column(Float,nullable=False)
    instructor_id = Column(Integer,ForeignKey('user.id'),nullable=False)
    created_at = Column(DateTime,default=lambda : datetime.now(timezone.utc))

    instructor = relationship('User',back_populates='courses')
    enrollments = relationship('Enrollment',back_populates='course')
    reviews = relationship('Review',back_populates='course')


#Enrollment表
class Enrollment(Base):
     __tablename__ = 'enrollment'
     

     id = Column(Integer,primary_key=True, autoincrement=True,nullable=False)
     student_id = Column(Integer,ForeignKey('user.id'),nullable=False)
     course_id =  Column(Integer,ForeignKey('course.id'),nullable=False)
     enrolled_at = Column(DateTime,default=lambda : datetime.now(timezone.utc))

     student = relationship('User',back_populates='enrollments')
     course = relationship('Course',back_populates='enrollments')

     __table_args__ = (UniqueConstraint("student_id", "course_id"),)


#Review表
class Review(Base):
    __tablename__ = 'review'

    id = Column(Integer,primary_key=True, autoincrement=True,nullable=False)
    rating = Column(Integer,nullable= False)
    comment = Column(String(500),nullable=True)
    student_id = Column(Integer,ForeignKey('user.id'),nullable=False)
    course_id =  Column(Integer,ForeignKey('course.id'),nullable=False)
    created_at = Column(DateTime,default=lambda : datetime.now(timezone.utc))

    student = relationship('User',back_populates='reviews')
    course = relationship('Course',back_populates='reviews')

    __table_args__ = (UniqueConstraint("student_id", "course_id"),)