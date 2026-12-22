from typing import List
from fastapi import APIRouter, HTTPException, status

from fastapi_mongodb_crud.schemas.employee import (
    EmployeeCreate,
    EmployeeUpdate,
    EmployeeResponse
)

from fastapi_mongodb_crud.services.employee import (
    create_employee,
    get_employees,
    get_employee_by_id,
    update_employee,
    delete_employee
)

router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


# CREATE EMPLOYEE
@router.post(
    "/",
    response_model=EmployeeResponse,
    status_code=status.HTTP_201_CREATED
)
def add_employee(employee: EmployeeCreate):
    return create_employee(employee.model_dump())


from typing import List

# CREATE MULTIPLE EMPLOYEES
@router.post(
    "/bulk",
    status_code=status.HTTP_201_CREATED
)
def add_multiple_employees(employees: List[EmployeeCreate]):

    created_employees = []

    for employee in employees:
        result = create_employee(employee.model_dump())
        created_employees.append(result)

    return {
        "message": "Employees created successfully",
        "total": len(created_employees),
        "data": created_employees
    }


# GET ALL EMPLOYEES
@router.get("/", response_model=list[EmployeeResponse])
def fetch_employees():
    return get_employees()


# GET EMPLOYEE BY ID
@router.get("/{employee_id}", response_model=EmployeeResponse)
def fetch_employee(employee_id: str):
    employee = get_employee_by_id(employee_id)

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee


# UPDATE EMPLOYEE
@router.put("/{employee_id}", response_model=EmployeeResponse)
def edit_employee(employee_id: str, employee: EmployeeUpdate):

    employee_data = employee.model_dump(
        exclude_unset=True
    )

    if not employee_data:
        raise HTTPException(
            status_code=400,
            detail="No fields provided for update"
        )

    updated_employee = update_employee(
        employee_id,
        employee_data
    )

    if not updated_employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return updated_employee


# DELETE EMPLOYEE
@router.delete("/{employee_id}")
def remove_employee(employee_id: str):

    deleted = delete_employee(employee_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return {
        "message": "Employee deleted successfully"
    }