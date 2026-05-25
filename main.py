from fastapi import FastAPI
from sqlalchemy.orm import Session

from database import engine, SessionLocal
from models import (
    Base,
    User,
    Profile,
    Post,
    Student,
    Course
)

app = FastAPI()

# Create Tables
Base.metadata.create_all(bind=engine)

# ======================================================
# HOME
# ======================================================

@app.get("/")
def home():

    return {
        "message": "Relationships Working"
    }

# ======================================================
# ONE-TO-ONE
# CREATE USER + PROFILE
# ======================================================

@app.post("/create-user-profile")
def create_user_profile():

    db: Session = SessionLocal()

    user = User(
        username="Indu"
    )

    profile = Profile(
        bio="Python Developer"
    )

    user.profile = profile

    db.add(user)

    db.commit()

    db.close()

    return {
        "message": "User and Profile Created"
    }

# ======================================================
# ONE-TO-MANY
# CREATE USER + POSTS
# ======================================================

@app.post("/create-posts")
def create_posts():

    db: Session = SessionLocal()

    user = User(
        username="Rahul"
    )

    post1 = Post(
        title="FastAPI Tutorial"
    )

    post2 = Post(
        title="SQLAlchemy Tutorial"
    )

    user.posts.append(post1)
    user.posts.append(post2)

    db.add(user)

    db.commit()

    db.close()

    return {
        "message": "Posts Created"
    }

# ======================================================
# MANY-TO-MANY
# CREATE STUDENT + COURSES
# ======================================================

@app.post("/create-student-courses")
def create_student_courses():

    db: Session = SessionLocal()

    student = Student(
        name="Amit"
    )

    course1 = Course(
        course_name="Python"
    )

    course2 = Course(
        course_name="SQL"
    )

    student.courses.append(course1)
    student.courses.append(course2)

    db.add(student)

    db.commit()

    db.close()

    return {
        "message": "Student and Courses Created"
    }

# ======================================================
# GET USERS
# ======================================================

@app.get("/users")
def get_users():

    db: Session = SessionLocal()

    users = db.query(User).all()

    result = []

    for user in users:

        result.append({
            "id": user.id,
            "username": user.username
        })

    db.close()

    return result

# ======================================================
# GET STUDENTS
# ======================================================

@app.get("/students")
def get_students():

    db: Session = SessionLocal()

    students = db.query(Student).all()

    result = []

    for student in students:

        course_list = []

        for course in student.courses:

            course_list.append(course.course_name)

        result.append({
            "id": student.id,
            "name": student.name,
            "courses": course_list
        })

    db.close()

    return result