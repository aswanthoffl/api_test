from passlib.context import CryptContext


# Create a password hashing configuration
pwd_context = CryptContext(
    schemes=["bcrypt"],  # Use bcrypt algorithm for password hashing
    deprecated="auto"    # Automatically identify outdated hashing algorithms
) 

database_password = input("Enter password to database:")

hashed_password_database = pwd_context.hash(database_password)

print("hashed password is :",hashed_password_database)

user_enter_password=input("Enter password by user")
# Verify password
result = pwd_context.verify(user_enter_password,hashed_password_database)

print("Password Match:", result)