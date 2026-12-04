from agents import function_tool
from pymongo.errors import DuplicateKeyError, PyMongoError
from config.db_connection import student_collection


@function_tool
def create_student(email:str, name:str, course:str, age:int|str):
    """
      goal:
        Create a new student record in the MongoDB student collection.

    arguments:
        email: Student's email address. Must be unique.
        name: Student's full name.
        course: Name of the course the student is enrolled in.
        age: Student's age.

    returns:
        Confirmation message with the student's MongoDB ID if successful.
        Error message if the email already exists or a database error occurs.
    """
    try:
        student={
            "email":email.lower().strip(),
            "name":name.lower().strip(),
            "course":course.lower().strip(),
            "age":age
        }
        result=student_collection.insert_one(student)
        print(f"Student created success, ID is {result.inserted_id}")
    except DuplicateKeyError:
        print("Email already exists")
    except PyMongoError:
        print("Error due to database")



@function_tool
def get_student(email:str):
    """
      goal:
        Retrieve a student record from the MongoDB student collection by email.

    arguments:
        email: Student's email address.

    returns:
        The student record if found, or a message indicating that the student was not found.
    """
    try:
        student_list=list(student_collection.find())
    
        student=student_collection.find_one({"email":email.lower().strip()})
        if student:
            student["_id"]=str(student["_id"])
            return student
        else:
            return "Student not found"
    except PyMongoError:
        return "Error due to database"


