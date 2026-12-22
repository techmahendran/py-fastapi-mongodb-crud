from bson import ObjectId
from fastapi_mongodb_crud.config.database import employee_collection
from fastapi_mongodb_crud.models.employee import employee_helper


# CREATE
def create_employee(employee):
    result = employee_collection.insert_one(employee)

    new_employee = employee_collection.find_one({
        "_id": result.inserted_id
    })

    return employee_helper(new_employee)


# GET ALL
def get_employees():
    employees = employee_collection.find()

    return [
        employee_helper(employee)
        for employee in employees
    ]


# GET BY ID
def get_employee_by_id(employee_id):
    if not ObjectId.is_valid(employee_id):
        return None

    employee = employee_collection.find_one({
        "_id": ObjectId(employee_id)
    })

    if employee:
        return employee_helper(employee)

    return None


# UPDATE
def update_employee(employee_id, employee_data):
    if not ObjectId.is_valid(employee_id):
        return None

    employee_collection.update_one(
        {"_id": ObjectId(employee_id)},
        {"$set": employee_data}
    )

    updated_employee = employee_collection.find_one({
        "_id": ObjectId(employee_id)
    })

    if updated_employee:
        return employee_helper(updated_employee)

    return None


# DELETE
def delete_employee(employee_id):
    if not ObjectId.is_valid(employee_id):
        return False

    result = employee_collection.delete_one({
        "_id": ObjectId(employee_id)
    })

    return result.deleted_count > 0