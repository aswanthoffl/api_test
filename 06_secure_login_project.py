```python
# Import SQLite database module
import sqlite3

# Import FastAPI and HTTPException
from fastapi import FastAPI, HTTPException

# Import Pydantic for data validation
from pydantic import BaseModel

# Import CryptContext for password hashing
from passlib.context import CryptContext

# Import JWT module
from jose import jwt

# Import date and time modules for token expiration
from datetime import datetime, timedelta, timezone


# Create FastAPI application
app = FastAPI()


# -----------------------------------
# JWT CONFIGURATION
# -----------------------------------

# Secret key used to generate and verify JWT tokens
SECRET_KEY = "mysecretkey123"

# Encryption algorithm used for JWT
ALGORITHM = "HS256"


# -----------------------------------
# PASSWORD HASHING CONFIGURATION
# -----------------------------------

# Create password hashing context
# bcrypt converts normal passwords into hashed passwords
pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


# -----------------------------------
# DATABASE CONNECTION
# -----------------------------------

# Connect to SQLite database
# If users.db does not exist, it will be created automatically
conn = sqlite3.connect(
    "users.db",
    check_same_thread=False
)

# Create database cursor to execute SQL queries
cursor = conn.cursor()


# Create users table if it does not already exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
""")

# Save database changes
conn.commit()


# -----------------------------------
# PYDANTIC REQUEST MODEL
# -----------------------------------

# Define the structure of user input
# Both username and password must be strings
class User(BaseModel):
    username: str
    password: str


# -----------------------------------
# JWT TOKEN GENERATION
# -----------------------------------

# Function to generate JWT token
def create_token(username):

    # Store username and token expiration time
    data = {
        "username": username,

        # Token automatically expires after 30 minutes
        "exp": datetime.now(timezone.utc) + timedelta(minutes=30)
    }

    # Generate JWT token using secret key and algorithm
    token = jwt.encode(
        data,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    # Return generated token
    return token


# -----------------------------------
# USER REGISTRATION
# -----------------------------------

# POST API for registering a new user
@app.post("/register")
def register(user: User):

    # Convert normal password into a secure hash
    hashed_password = pwd_context.hash(user.password)

    try:

        # Insert username and hashed password into database
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (user.username, hashed_password)
        )

        # Save the registration details
        conn.commit()

        # Send success response
        return {"message": "Registration successful"}

    # Handle duplicate username error
    except sqlite3.IntegrityError:

        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )


# -----------------------------------
# USER LOGIN
# -----------------------------------

# POST API for user login
@app.post("/login")
def login(user: User):

    # Search for the username in the database
    cursor.execute(
        "SELECT * FROM users WHERE username = ?",
        (user.username,)
    )

    # Fetch matching user record
    result = cursor.fetchone()

    # Check whether user exists and password is correct
    if result and pwd_context.verify(user.password, result[2]):

        # Generate JWT token after successful login
        token = create_token(user.username)

        # Return JWT token to the user
        return {
            "message": "Login successful",
            "access_token": token,
            "token_type": "bearer"
        }

    # Return error if username or password is incorrect
    raise HTTPException(
        status_code=401,
        detail="Invalid username or password"
    )


# -----------------------------------
# PROTECTED DASHBOARD API
# -----------------------------------

# GET API for accessing the dashboard
@app.get("/dashboard")
def dashboard(token: str):

    try:

        # Decode and verify the JWT token
        # Checks the signature and expiration time
        decoded = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        # Extract username from decoded token
        username = decoded["username"]

        # Return dashboard access message
        return {
            "message": "Welcome to Dashboard",
            "username": username
        }

    # Handle invalid or expired JWT tokens
    except Exception:

        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )
