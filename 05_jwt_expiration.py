# from jose import jwt
# from jose.exceptions import ExpiredSignatureError, JWTError
# from datetime import datetime, timedelta, timezone

# SECRET_KEY = "mysecretkey123"
# ALGORITHM = "HS256"

# # User information
# data = {
#     "username": "aswanth",
#     "exp": datetime.now(timezone.utc) + timedelta(minutes=1)
# }

# # Set token expiration (1 minute)
# # data["exp"] = datetime.now(timezone.utc) + timedelta(minutes=1)

# # Generate JWT token
# token = jwt.encode(
#     data,
#     SECRET_KEY,
#     algorithm=ALGORITHM
# )

# print("Generated Token:", token)

# # Verify token
# try:
#     decoded_data = jwt.decode(
#         token,
#         SECRET_KEY,
#         algorithms=[ALGORITHM]
#     )

#     print("Token is valid!")
#     print("Username:", decoded_data["username"])

# except ExpiredSignatureError:
#     print("Token has expired!")

# except JWTError:
#     print("Invalid Token!")









from jose import jwt
from jose.exceptions import ExpiredSignatureError, JWTError
from datetime import datetime, timedelta, timezone
import time

SECRET_KEY = "mysecretkey123"
ALGORITHM = "HS256"

# User information
data = {
    "username": "aswanth"
}

# Set token expiration to 10 seconds
data["exp"] = datetime.now(timezone.utc) + timedelta(seconds=10)

# Generate JWT token
token = jwt.encode(
    data,
    SECRET_KEY,
    algorithm=ALGORITHM
)

print("Generated Token:", token)

# Wait for 12 seconds
print("Waiting for token to expire...")
time.sleep(12)

# Verify token
try:
    decoded_data = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )

    print("Token is valid!")
    print("Username:", decoded_data["username"])

except ExpiredSignatureError:
    print("Token has expired!")

except JWTError:
    print("Invalid Token!")
