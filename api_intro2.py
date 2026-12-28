
# ============================================================
# FASTAPI COMPLETE PRACTICAL NOTES
#
# Topics:
# 1. FastAPI Introduction
# 2. GET Method
# 3. Path Parameters
# 4. Query Parameters
# 5. POST Method
# 6. Pydantic and Request Body
# 7. CRUD Operations
# 8. Employee Salary Calculator
# 9. Jinja2 Template Integration
# 10. HTML Form Integration
#
# File Name: main.py
# ============================================================


# ============================================================
# SECTION 1: IMPORT REQUIRED LIBRARIES
# ============================================================

from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates

# Pydantic is required for Student and Employee programs.
from pydantic import BaseModel


# ============================================================
# SECTION 2: CREATE FASTAPI APPLICATION
# ============================================================

app = FastAPI()


# ============================================================
# SECTION 3: BASIC GET API
# Concept: GET METHOD
# Purpose: Display homepage
#
# URL: http://127.0.0.1:8000/home
# ============================================================

# NOTE:
# This endpoint is commented out because the active
# /home endpoint below uses the Jinja2 HTML template.


# @app.get("/home")
# def home():
#     return "This is home page"


# ============================================================
# SECTION 4: BASIC GET API PROGRAMS
# Concept: Multiple GET endpoints
# ============================================================


# PROGRAM 1: ABOUT PAGE
# URL: /about

# @app.get("/about")
# def abou():
#     return {"message": "This is a FastAPI application."}


# PROGRAM 2: ADDITION USING PATH PARAMETERS
# URL: /add/10/20
#
# Here:
# a and b are Path Parameters.

# @app.get("/add/{a}/{b}")
# def addition(a: int, b: int):
#     return {f"The sum of {a} and {b} is": a + b}


# PROGRAM 3: SQUARE OF A NUMBER
# URL: /square/5

# @app.get("/square/{num}")
# def sq(num: int):
#     return {f"The square of {num} is": num ** 2}


# PROGRAM 4: GREETING API
# URL: /name/Aswanth

# @app.get("/name/{n}")
# def name(n: str):
#     return f"hello {n}"


# ============================================================
# SECTION 5: POST METHOD
# Concept: POST Request
# Purpose: Receive inputs and perform addition
#
# Example:
# POST /addd?a=10&b=20
#
# NOTE:
# Here a and b are Query Parameters.
# ============================================================

@app.post("/addd")
def addition(a: int, b: int):

    result = a + b

    return f"The Sum is {result} ."


# ============================================================
# SECTION 6: PYDANTIC MODEL
# Concept: Request Body Validation
#
# Pydantic validates the incoming JSON data.
# BaseModel is used to create data models.
# ============================================================


# PROGRAM 5: STUDENT MODEL

# class Student(BaseModel):
#     name: str
#     age: int
#     course: str


# Temporary list to store student details.

# student_list = []


# ============================================================
# SECTION 7: STUDENT CRUD OPERATIONS
#
# CRUD:
# C = Create
# R = Read
# U = Update
# D = Delete
# ============================================================


# PROGRAM 6: CREATE STUDENT
# METHOD: POST
# Purpose: Register a new student
#
# Example JSON:
# {
#     "name": "Aswanth",
#     "age": 24,
#     "course": "Python"
# }

# @app.post("/student")
# def add_student(st: Student):
#
#     student_list.append(st)
#
#     return {
#         "ID ": len(student_list),
#         "name": st.name,
#         "age": st.age,
#         "course": st.course
#     }


# PROGRAM 7: READ ALL STUDENTS
# METHOD: GET
# Purpose: Display registered students

# @app.get("/student_get")
# def student():
#     return {"Students list ": student_list}


# PROGRAM 8: UPDATE STUDENT
# METHOD: PUT
# Purpose: Update student age and course
#
# Here name is a Path Parameter.
# new_age and new_course are Query Parameters.

# @app.put("/student/{name}")
# def student_update(name: str, new_age: int, new_course: str):
#
#     for i in student_list:
#         if i.name == name:
#             i.course = new_course
#
#     return {"Updated Student list": student_list}


# PROGRAM 9: DELETE STUDENT
# METHOD: DELETE
# Purpose: Remove a student from the list

# @app.delete('/student/{name}')
# def delete_student(name: str):
#
#     for i in student_list:
#         if i.name == name:
#             student_list.remove(i)
#         else:
#             return {"Message": "Student Not Found"}
#
#     return {"update new list ": student_list}


# ============================================================
# SECTION 8: ALTERNATIVE STUDENT CRUD PROGRAMS
# ============================================================

# NOTE:
# These are alternative versions of the student registration
# and listing programs. Do not activate both versions together
# because they use the same routes.


# PROGRAM 10: STUDENT MODEL

# class Student(BaseModel):
#     name: str
#     age: int
#     course: str


# students_list = []


# PROGRAM 11: STUDENT REGISTRATION WITH ID

# @app.post("/student")
# def add_student(st: Student):
#
#     student_id = len(students_list) + 1
#     students_list.append(st)
#
#     return {
#         "message": "Student registered successfully",
#         "id": student_id,
#         "name": st.name,
#         "age": st.age,
#         "course": st.course
#     }


# PROGRAM 12: GET ALL STUDENTS

# @app.get("/getstudent")
# def get_student():
#
#     return {
#         "Total students ": len(students_list),
#         "students": students_list
#     }


# ============================================================
# SECTION 9: EMPLOYEE SALARY CALCULATOR
# Concept: Pydantic + POST + Arithmetic Operations
#
# Purpose:
# Receive employee name, basic salary and bonus.
# Calculate total salary.
# ============================================================


# PROGRAM 13: EMPLOYEE MODEL

# class Employee(BaseModel):
#     name: str
#     basic_salary: float
#     bonus: float


# PROGRAM 14: CALCULATE TOTAL SALARY

# @app.post("/salary")
# def calculate_salary(emp: Employee):
#
#     total_salary = emp.basic_salary + emp.bonus
#
#     return {
#         "employee": emp.name,
#         "basic_salary": emp.basic_salary,
#         "bonus": emp.bonus,
#         "total_salary": total_salary
#     }


# ============================================================
# SECTION 10: JINJA2 TEMPLATE INTEGRATION
# Concept: Connecting Python Backend with HTML Frontend
#
# Required folder structure:
#
# FastAPI_Project/
# |
# |-- main.py
# |
# |-- templates/
#      |-- index.html
#      |-- student.html
#      |-- Form.html
#      |-- result.html
#
# Install:
# pip install fastapi uvicorn jinja2 python-multipart
# ============================================================


# STEP 1: CONNECT TEMPLATES FOLDER

templates = Jinja2Templates(directory="templates")


# ============================================================
# PROGRAM 15: HOMEPAGE USING HTML TEMPLATE
# METHOD: GET
# URL: /home
#
# Request:
# Request object represents the incoming HTTP request.
#
# TemplateResponse:
# Used to display an HTML template.
# ============================================================

@app.get("/home")
def home(req: Request):

    return templates.TemplateResponse(
        request=req,
        name="index.html"
    )


# ============================================================
# PROGRAM 16: DISPLAY STUDENT DETAILS USING JINJA2
# METHOD: GET
# URL: /student
#
# Concept:
# Passing Python variables to HTML using context.
# ============================================================

@app.get("/student")
def student_list(req: Request):

    name = "Rishana"
    age = 30

    student_list = [
        {"name": "Rahul", "age": 25},
        {"name": "rishana", "age": 30},
        {"name": "Aswanth", "age": 24}
    ]

    return templates.TemplateResponse(
        request=req,
        name="student.html",
        context={
            "students": student_list,
            "name": name,
            "age": age
        }
    )


# ============================================================
# PROGRAM 17: DISPLAY STUDENT REGISTRATION FORM
# METHOD: GET
# URL: /register_form
#
# Purpose:
# Display an HTML form to the user.
# ============================================================

@app.get("/register_form")
def register_form(req: Request):

    return templates.TemplateResponse(
        request=req,
        name="Form.html",
        context={}
    )


# ============================================================
# PROGRAM 18: RECEIVE HTML FORM DATA
# METHOD: POST
# URL: /register
#
# Form():
# Used to receive data submitted through an HTML form.
#
# name = Form()
# age = Form()
# email = Form()
#
# These values come from HTML input fields.
# ============================================================

@app.post("/register")
def register(
    req: Request,
    name: str = Form(),
    age: int = Form(),
    email: str = Form()
):

    return templates.TemplateResponse(
        request=req,
        name="result.html",
        context={
            "name": name,
            "age": age,
            "email": email
        }
    )


# ============================================================
# SECTION 11: HOW TO RUN THE PROJECT
# ============================================================

# STEP 1:
# Install required packages.
#
# pip install fastapi uvicorn jinja2 python-multipart
#
# STEP 2:
# Save the Python file as main.py.
#
# STEP 3:
# Run the application.
#
# uvicorn main:app --reload
#
# STEP 4:
# Open the browser.
#
# http://127.0.0.1:8000/home
#
# STEP 5:
# Swagger documentation.
#
# http://127.0.0.1:8000/docs
#
# ============================================================
# END OF FASTAPI PRACTICAL NOTES
# ============================================================
