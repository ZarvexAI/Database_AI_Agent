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
        return f"Student created success, ID is {result.inserted_id}"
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
      
        student=student_collection.find_one({"email":email.lower().strip()})
        if student:
            student["_id"]=str(student["_id"])
            return student
        else:
            return "Student not found"
    except PyMongoError:
        return "Error due to database"


@function_tool
def get_ALL_student():
    """
      goal:
        Retrieve all student records from the MongoDB student collection at once.

    arguments:
            none

    returns:
        The student records if found, or a message indicating that the students was not found.
    """
    try:
      
        student=list(student_collection.find())
        if not student:
             return "Students list is empty"
        for i in student:
            i["_id"]=str(i["_id"])
        return student
        
    except PyMongoError as e:
        return f"Error due to database{e}"




@function_tool
def update_student(email:str, Newemail:str, Newname:str, Newcourse:str, Newage:int|str):
    """
    Goal: Take new data from the user and stores in a list then change the old data with the new data and check save result in the data base
    Arguments: email, to find the user in the database
               Newemail, to replace the older one in the database
               Newname, to replace the older name in the database
               Newcourse, to replace the older course in the database
               Newage, to replace the older age in the database
    Returns: the new updated object made in the database 
    """
    try:
        student=student_collection.find_one({"email":email.lower().strip()})
        if not student:
            return("User doesnt exist") 
        updated_data= {"email":Newemail.lower().strip(),
                       "name":Newname.lower().strip(),
                       "course": Newcourse.lower().strip(),
                       "age": Newage}
        student_collection.update_one({"email":email.lower().strip()},{"$set":updated_data})
        student=student_collection.find_one({"email":Newemail.lower().strip()})
        student["_id"]=str(student["_id"])
        return student
    except DuplicateKeyError:
        return ("Email already exists")
    except PyMongoError:
        return("Error due to database")


@function_tool
def delete_student(email:str):
    """
    Goal: Delete a student record from the MongoDB student collection by email.
    Arguments: email, to find the user in the database
    Returns: Confirmation message if successful, or a message indicating that the student was not found or a database error occurred.
    """
    try:
        result = student_collection.delete_one({"email": email.lower().strip()})
        if result.deleted_count > 0:
            return "Student deleted successfully"
        else:
            return "Student not found"
    except PyMongoError:
        return "Error due to database"