import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")
DATABASE_NAME = os.getenv("DATABASE_NAME")

client = MongoClient(
    MONGO_URL,
    serverSelectionTimeoutMS=5000
)

database = client[DATABASE_NAME]

employee_collection = database["employees"]

print("Database:", database.name)
print("Collection:", employee_collection.name)
print("Total Employees:", employee_collection.count_documents({}))

def connect_to_mongo():
    client.admin.command("ping")
    print("MongoDB connected successfully!")


def close_mongo_connection():
    client.close()

    