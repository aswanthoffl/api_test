# Import JWT library
from jose import jwt
from dotenv import load_dotenv
import os

#To load the environmental varialbles
load_dotenv()

SECRET_KEY=os.getenv("SECRET_KEY")
ALGORITHM=os.getenv("ALGORITHM")


# --------------------------------
# USER DATABASE (TEMPORARY)
# --------------------------------

# Dictionary containing username and password
# In real applications, passwords must be hashed
users = {
    "aswanth": "12345",
    "rishana":"56789",
    "swetha":"34567"
}


# --------------------------------
# USER LOGIN
# --------------------------------

# Get username from user
username = input("Enter username: ")

# Get password from user
password = input("Enter password: ")


# Check whether username exists and password is correct
if username in users and users[username] == password:

    # --------------------------------
    # JWT PAYLOAD
    # --------------------------------

    # Store user information inside JWT payload
    # Never store passwords in JWT
    # JWT payload is encoded, not encrypted
    data = {
        "username": username
    }

    # --------------------------------
    # JWT TOKEN GENERATION
    # --------------------------------

    # Generate JWT token using payload,
    # secret key and algorithm
    token = jwt.encode(
        data,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    # Display successful login message
    print("Login Successful!")

    # Display generated JWT token
    print("JWT Token:", token)


else:

    # Display error if username or password is incorrect
    print("Invalid Username or Password")
