
# Import BaseModel and Field
from pydantic import BaseModel, Field

# Create Pydantic Model
class Student(BaseModel):

    # Required field
    name: str

    # Age must be greater than 18 and less than 60
    age: int = Field(gt=18, lt=60)

    # Optional field, default value is None
    course: str | None = None


# Create Student Objects

obj1 = Student(name="shifa", age=22, course="fastapi")

obj2 = Student(name="sana", age=22)


# Access Object Values

print(obj1.name)
print(obj2.age)
print(obj1.course)
print(obj2.course)


# =================================================
# IMPORTANT NOTES
# =================================================

# BaseModel  = Create a data model
# Field()    = Add validation rules
# gt         = Greater than
# lt         = Less than
# ge         = Greater than or equal
# le         = Less than or equal
# str        = String
# int        = Integer
# None       = No value
# Optional   = Field can be omitted

# Example:
# age: int = Field(gt=18, lt=60)

# Valid age: 19 to 59
# Invalid age: 18, 60, 15
