# API Key Authentication in FastAPI (Header-Based Authentication)
from fastapi import FastAPI, Security, HTTPException
from fastapi.security import APIKeyHeader

app = FastAPI()

# Define API key header
api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)

# Example API key
SECRET_API_KEY = "my-secret-123"


# API key verification function
def verify_api_key(api_key: str = Security(api_key_header)):

    if api_key != SECRET_API_KEY:
        raise HTTPException(
            status_code=403,
            detail="Invalid or missing API Key"
        )

    return api_key


# Public endpoint
@app.get("/")
def home():
    return {"message": "Welcome! Public endpoint"}


# Protected endpoint
@app.get("/students")
def get_students(api_key: str = Security(verify_api_key)):

    return {
        "message": "Access granted!",
        "students": ["Aswanth", "Arun", "Rahul"]
    }
