# SECRET_KEY = "this is my secret key dont tell to anyone"
# ALGORITHM = "HS256"

from jose import jwt
from dotenv import load_dotenv
import os

#To load the environmental varialbles
load_dotenv()

SECRET_KEY=os.getenv("SECRET_KEY")
ALGORITHM=os.getenv("ALGORITHM")

# User information
data = {
    "username": "aswanth",
    "location_id":234567890
    }


# Generate JWT token
token = jwt.encode(
    data,
    SECRET_KEY,
    algorithm=ALGORITHM
)
print("JWT Token:", token)

decoded_data = jwt.decode(
    token,
    SECRET_KEY,
    algorithms=[ALGORITHM]
)
print(decoded_data)




# GO FOR PASS_MAIN_2.PY LAST




# Add expiry time using timedelta
# from datetime import datetime, timedelta, timezone
# from jose import jwt

# token = jwt.encode(
#     {
#         "username": username,
#         "exp": datetime.now(timezone.utc) + timedelta(minutes=30)
#     },
#     SECRET_KEY,
#     algorithm="HS256"
# )