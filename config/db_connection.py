from pymongo import MongoClient
from dotenv import load_dotenv
load_dotenv()
import os   

client = MongoClient(os.getenv("DB_URI"))
db = client[os.getenv("your_database")]
student_collection = db[os.getenv("your_collection")]

def db_connection():
    try:
        client.admin.command('ping')
        print("Connected to MongoDB!")
        student_collection.create_index("email", unique=True)
    except Exception as e:
        print(f"Error connecting to MongoDB: {e}")
        return None

def db_close():
    try:
        client.close()
        print("MongoDB connection closed.")
    except Exception as e:
        print(f"Error closing MongoDB connection: {e}")
    