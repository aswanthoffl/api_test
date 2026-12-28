# pip install fastapi uvicorn python-jose[cryptography] python-multipart
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel
from jose import jwt, JWTError

app = FastAPI()

# JWT Configuration
SECRET_KEY = "mysecretkey123"
ALGORITHM = "HS256"

# Temporary user database
users = {
    "aswanth": "12345"
}

# OAuth2 Configuration
# This tells FastAPI where users can obtain the token
oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/login"
)


# --------------------------------
# LOGIN API
# --------------------------------

# Login API accepts username and password as form data
@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):

    username = form_data.username
    password = form_data.password

    # Check username and password
    if username not in users or users[username] != password:

        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    # Create JWT payload
    data = {
        "username": username
    }

    # Generate JWT token
    token = jwt.encode(
        data,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    # Return access token
    return {
        "access_token": token,
        "token_type": "bearer"
    }


# --------------------------------
# PROTECTED DASHBOARD API
# --------------------------------

@app.get("/dashboard")
def dashboard(token: str = Depends(oauth2_scheme)):

    try:

        # Decode and verify JWT token
        data = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        # Extract username
        username = data["username"]

        return {
            "message": "Welcome to Dashboard",
            "username": username
        }

    except JWTError:

        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )
