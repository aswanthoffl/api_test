# API Key Generation and Authentication using FastAPI

# 1. Random API Key Generation (secrets)
# 2. User-wise Unique API Keys
# 3. API Key Authentication (APIKeyHeader)
# 4. Protected API Endpoints
# 5. API Key Validation using FastAPI Security()


from fastapi import FastAPI, HTTPException, Security
from fastapi.security import APIKeyHeader
import secrets

app = FastAPI()

# Store API keys temporarily (in-memory)
api_keys = {}

# Header configuration
api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)


# 1. Generate API Key
@app.post("/generate-key/{username}")
def generate_key(username: str):

    key = "sk-" + secrets.token_urlsafe(24)

    api_keys[key] = username

    return {
        "username": username,
        "api_key": key
    }


# 2. Verify API Key
def verify_key(key: str = Security(api_key_header)):

    if key not in api_keys:
        raise HTTPException(
            status_code=403,
            detail="Invalid API Key"
        )

    return api_keys[key]


# 3. Protected API Endpoint
@app.get("/ai-service")
def ai_service(username: str = Security(verify_key)):

    return {
        "message": "Welcome to Chatgpt",
        "user": username,
        "response" : f"how can you help you {username}"

    }
