
import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")
DATABASE_NAME = os.getenv("DATABASE_NAME")

# Validate environment variables
if not MONGO_URL:
    raise ValueError("MONGO_URL is missing")

if not DATABASE_NAME:
    raise ValueError("DATABASE_NAME is missing")

# MongoDB connection
client = MongoClient(
    MONGO_URL,
    serverSelectionTimeoutMS=10000
)

database = client[DATABASE_NAME]

employee_collection = database["employees"]


def connect_to_mongo():
    client.admin.command("ping")
    print("MongoDB Atlas connected successfully!")

    print("Database:", database.name)
    print("Collection:", employee_collection.name)
    print("Total Employees:", employee_collection.count_documents({}))


def close_mongo_connection():
    client.close()
