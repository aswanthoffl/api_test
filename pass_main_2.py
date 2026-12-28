import sqlite3
from fastapi import FastAPI, Form
from passlib.context import CryptContext

app = FastAPI()

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

conn = sqlite3.connect("users.db",check_same_thread=False)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
""")

conn.commit()


# User Registration
@app.post("/register")
def register( username: str , password: str ):

    hashed_password = pwd_context.hash(password)

    cursor.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        (username, hashed_password)
    )

    conn.commit()

    return {"message": "User registered successfully"}


# User Login
@app.post("/login")
def login( username: str , password: str ):

    cursor.execute(
        "SELECT * FROM users WHERE username = ?",
        (username,)
    )

    table = cursor.fetchone()
    #  1 | rishana | dfcjgfjfjxjfx
    if table and pwd_context.verify(password, table[2]):

        return {"message": "Login successful"}

    return {"message": "Invalid username or password"}

















# @app.post("/login")
# def login(
#     username: str = Form(...),
#     password: str = Form(...)
# ):

#     cursor.execute(
#         "SELECT * FROM users WHERE username = ?",
#         (username,)
#     )

#     user = cursor.fetchone()

#     if user and pwd_context.verify(password, user[2]):

#         # Generate JWT token
#         token = jwt.encode(
#             {"username": username},
#             SECRET_KEY,
#             algorithm=ALGORITHM
#         )

#         return {
#             "message": "Login successful",
#             "username": username,
#             "access_token": token
#         }

#     return {"message": "Invalid username or password"}

