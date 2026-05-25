from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    Table
)

from sqlalchemy.orm import relationship

from database import Base

# ======================================================
# MANY-TO-MANY ASSOCIATION TABLE
# ======================================================

student_course = Table(
    "student_course",
    Base.metadata,

    Column(
        "student_id",
        Integer,
        ForeignKey("students.id")
    ),

    Column(
        "course_id",
        Integer,
        ForeignKey("courses.id")
    )
)

# ======================================================
# ONE-TO-ONE
# User ↔ Profile
# ======================================================

class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True)

    # One-to-One
    profile = relationship(
        "Profile",
        back_populates="user",
        uselist=False
    )

    # One-to-Many
    posts = relationship(
        "Post",
        back_populates="user"
    )

class Profile(Base):

    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True)
    bio = Column(String)

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    user = relationship(
        "User",
        back_populates="profile"
    )

# ======================================================
# ONE-TO-MANY
# User ↔ Posts
# ======================================================

class Post(Base):

    __tablename__ = "posts"

    id = Column(Integer, primary_key=True)
    title = Column(String)

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    user = relationship(
        "User",
        back_populates="posts"
    )

# ======================================================
# MANY-TO-MANY
# Students ↔ Courses
# ======================================================

class Student(Base):

    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    name = Column(String)

    courses = relationship(
        "Course",
        secondary=student_course,
        back_populates="students"
    )

class Course(Base):

    __tablename__ = "courses"

    id = Column(Integer, primary_key=True)
    course_name = Column(String)

    students = relationship(
        "Student",
        secondary=student_course,
        back_populates="courses"
    )