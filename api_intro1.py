
# ============================================================
# FASTAPI PRACTICAL NOTES
# Topic: GET, POST, PUT, DELETE, PATH PARAMETERS, PYDANTIC
# ============================================================

# STEP 1: IMPORT FASTAPI

from fastapi import FastAPI

# Create FastAPI application
app = FastAPI()


# ============================================================
# STEP 2: BASIC GET API
# Concept: GET METHOD
# Purpose: Display homepage
# URL: http://127.0.0.1:8000/home
# ============================================================

@app.get('/home')
def home():
    return "This is homepage"


# ============================================================
# STEP 3: MULTIPLE GET APIs
# Concept: Multiple endpoints
# ============================================================

@app.get('/home')
def Home():
    return "This is home page"


@app.get('/about')
def About():
    return "This is about page"


# ============================================================
# STEP 4: PATH PARAMETERS
# Concept: Passing values through URL
# Example: /add/10/20
#A path parameter is a value passed directly inside the URL path.
# ============================================================

@app.get('/add/{a}/{b}')
def add(a: int, b: int):
    return {"The sum is ": a+b}


# ============================================================
# STEP 5: ADDITION USING POST METHOD
# Concept: POST METHOD
# Purpose: Receive input and perform addition
# Example: /addd?a=10&b=20
#A query parameter is passed after the ? symbol in the URL.
# ============================================================

@app.post("/addd")
def addition(a: int, b: int):
    result = a+b
    return f"The Sum is {result}"


# ============================================================
# STEP 6: PYDANTIC MODEL
# Concept: Request Body Validation
# BaseModel validates incoming JSON data.
# ============================================================

from pydantic import BaseModel


class Student(BaseModel):
    name: str
    age: int
    course: str


# Temporary list to store student information
student_list = []


# ============================================================
# STEP 7: POST METHOD - STUDENT REGISTRATION
# Concept: Create operation
# URL: POST /student
# Example JSON:
# {
#     "name": "Aswin",
#     "age": 22,
#     "course": "Python"
# }
# ============================================================

@app.post("/student")
def add_student(st: Student):

    student_list.append(st)

    return {
        "name": st.name,
        "age": st.age,
        "course": st.course
    }


# ============================================================
# STEP 8: PUT METHOD - UPDATE STUDENT
# Concept: Update operation
# Purpose: Update student's course
# ============================================================

@app.put("/student/{name}")
def student_update(name: str, new_course: str):

    for i in student_list:

        if i.name == name:
            i.course = new_course

    return {"Updated Student list": student_list}


# ============================================================
# STEP 9: DELETE METHOD - DELETE STUDENT
# Concept: Delete operation
# Purpose: Remove student from list
# ============================================================

@app.delete('/student/{name}')
def delete_student(name: str):

    for i in student_list:

        if i.name == name:
            student_list.remove(i)

        else:
            return {"Message": "Student Not Found"}

    return {"update new list ": student_list}


# ============================================================
# STEP 10: GET METHOD - DISPLAY ALL STUDENTS
# Concept: Read operation
# Purpose: Display registered students
# ============================================================

# @app.get("/student_get")
# def student():
#     return {"Students list ": student_list}


# ============================================================
# ADDITIONAL PRACTICE PROGRAMS
# ============================================================

# PROGRAM 11: SQUARE OF A NUMBER

# @app.get("/square/{num}")
# def sq(num: int):
#     return {f"The square of {num} is": num ** 2}


# PROGRAM 12: GREETING API

# @app.get("/name/{n}")
# def name(n: str):
#     return f"hello {n}"


# PROGRAM 13: STUDENT REGISTRATION WITH ID

# @app.post("/student")
# def add_student(st: Student):

#     student_id = len(student_list) + 1
#     student_list.append(st)

#     return {
#         "message": "Student registered successfully",
#         "id": student_id,
#         "name": st.name,
#         "age": st.age,
#         "course": st.course
#     }


# ============================================================
# PROGRAM 14: EMPLOYEE SALARY CALCULATOR
# Concept: Pydantic + POST + Arithmetic operations
# ============================================================

# class Employee(BaseModel):
#     name: str
#     basic_salary: float
#     bonus: float


# @app.post("/salary")
# def calculate_salary(emp: Employee):

#     total_salary = emp.basic_salary + emp.bonus

#     return {
#         "employee": emp.name,
#         "basic_salary": emp.basic_salary,
#         "bonus": emp.bonus,
#         "total_salary": total_salary
#     }


# ============================================================
# HOW TO RUN THE PROJECT
# ============================================================

# 1. Install FastAPI:
#    pip install fastapi uvicorn

# 2. Save this file as:
#    main.py

# 3. Run:
#    uvicorn main:app --reload

# 4. Open browser:
#    http://127.0.0.1:8000/docs

# 5. Test all APIs using Swagger UI
