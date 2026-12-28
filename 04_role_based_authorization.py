from jose import jwt

SECRET_KEY = "mysecretkey123"
ALGORITHM = "HS256"

# User information
users = {
    "aswanth": {
        "password": "12345",
        "role": "admin"
    },
    "rishana": {
        "password": "12345",
        "role": "user"
    }
}

username = input("Username: ")
password = input("Password: ")

if username in users and users[username]["password"] == password:

    role = users[username]["role"]

    token = jwt.encode(
        {
            "username": username,
            "role": role
        },
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    print("Login Successful")
    print("Token:", token)

    if role == "admin":
        print("Welcome Admin! Access Granted.")

    else:
        print("Normal User. Admin Access Denied.")

else:
    print("Invalid Login")