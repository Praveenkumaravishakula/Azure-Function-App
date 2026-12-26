import azure.functions as func
import logging
import json
import pyodbc

from sql_connection import get_sql_connection


app = func.FunctionApp(http_auth_level=func.AuthLevel.FUNCTION)


# =========================================================
# GET EMPLOYEE INFORMATION FROM AZURE SQL
# =========================================================

@app.route(route="GetEmployeeInfo", methods=["GET"])
def get_employee_info(req: func.HttpRequest) -> func.HttpResponse:

    employee_id = req.params.get("employeeId")

    if not employee_id:
        return func.HttpResponse(
            json.dumps({
                "status": "Failed",
                "message": "Employee ID is required"
            }),
            status_code=400,
            mimetype="application/json"
        )

    try:
        with get_sql_connection() as conn:
            cursor = conn.cursor()

            cursor.execute(
                """
                SELECT
                    EmployeeID,
                    EmployeeName,
                    Email,
                    Department,
                    JobTitle,
                    EmploymentStatus
                FROM dbo.Employees
                WHERE EmployeeID = ?
                """,
                (employee_id,)
            )

            row = cursor.fetchone()

            if not row:
                return func.HttpResponse(
                    json.dumps({
                        "status": "Failed",
                        "message": "Employee not found"
                    }),
                    status_code=404,
                    mimetype="application/json"
                )

            employee = {
                "employeeId": row.EmployeeID,
                "employeeName": row.EmployeeName,
                "email": row.Email,
                "department": row.Department,
                "jobTitle": row.JobTitle,
                "employmentStatus": row.EmploymentStatus
            }

            return func.HttpResponse(
                json.dumps({
                    "status": "Success",
                    "employee": employee
                }),
                status_code=200,
                mimetype="application/json"
            )

    except Exception:
        logging.exception("Failed to retrieve employee information")

        return func.HttpResponse(
            json.dumps({
                "status": "Failed",
                "message": "Unable to retrieve employee information"
            }),
            status_code=500,
            mimetype="application/json"
        )


# =========================================================
# EXISTING SAMPLE POST FUNCTION
# =========================================================

@app.route(route="httppost", methods=["POST"])
def http_post(req: func.HttpRequest) -> func.HttpResponse:

    try:
        req_body = req.get_json()

        name = req_body.get("name")
        age = req_body.get("age")

        logging.info(f"Processing POST request. Name: {name}")

        if name and isinstance(name, str) and age and isinstance(age, int):
            return func.HttpResponse(
                f"Hello, {name}! You are {age} years old!"
            )

        return func.HttpResponse(
            "Please provide both 'name' and 'age' in the request body.",
            status_code=400
        )

    except ValueError:
        return func.HttpResponse(
            "Invalid JSON in request body",
            status_code=400
        )


# =========================================================
# CREATE EMPLOYEE IN AZURE SQL
# =========================================================

@app.route(route="CreateEmployee", methods=["POST"])
def create_employee(req: func.HttpRequest) -> func.HttpResponse:

    try:
        data = req.get_json()

    except ValueError:
        return func.HttpResponse(
            json.dumps({
                "status": "Failed",
                "message": "Invalid JSON request"
            }),
            status_code=400,
            mimetype="application/json"
        )

    if not isinstance(data, dict):
        return func.HttpResponse(
            json.dumps({
                "status": "Failed",
                "message": "Request body must be a JSON object"
            }),
            status_code=400,
            mimetype="application/json"
        )

    required_fields = [
        "employeeId",
        "employeeName"
    ]

    for field in required_fields:
        if not isinstance(data.get(field), str) or not data[field].strip():
            return func.HttpResponse(
                json.dumps({
                    "status": "Failed",
                    "message": f"{field} is required"
                }),
                status_code=400,
                mimetype="application/json"
            )

    field_limits = {
        "employeeId": 20,
        "employeeName": 100,
        "email": 150,
        "department": 100,
        "jobTitle": 100,
        "employmentStatus": 30
    }

    for field, limit in field_limits.items():
        value = data.get(field)

        if value is not None and (
            not isinstance(value, str) or len(value) > limit
        ):
            return func.HttpResponse(
                json.dumps({
                    "status": "Failed",
                    "message": f"{field} must be text of at most {limit} characters"
                }),
                status_code=400,
                mimetype="application/json"
            )

    try:
        with get_sql_connection() as conn:
            cursor = conn.cursor()

            cursor.execute(
                """
                INSERT INTO dbo.Employees
                (
                    EmployeeID,
                    EmployeeName,
                    Email,
                    Department,
                    JobTitle,
                    EmploymentStatus
                )
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    data["employeeId"].strip(),
                    data["employeeName"].strip(),
                    data.get("email"),
                    data.get("department"),
                    data.get("jobTitle"),
                    data.get("employmentStatus")
                )
            )

            conn.commit()

        return func.HttpResponse(
            json.dumps({
                "status": "Success",
                "message": "Employee created successfully",
                "employeeId": data["employeeId"].strip()
            }),
            status_code=201,
            mimetype="application/json"
        )

    except pyodbc.IntegrityError as error:
        logging.exception("SQL integrity error while creating employee")

        if "2627" in str(error) or "2601" in str(error):
            return func.HttpResponse(
                json.dumps({
                    "status": "Failed",
                    "message": "Employee ID already exists"
                }),
                status_code=409,
                mimetype="application/json"
            )

        return func.HttpResponse(
            json.dumps({
                "status": "Failed",
                "message": "Database integrity error"
            }),
            status_code=500,
            mimetype="application/json"
        )

    except Exception:
        logging.exception("Failed to create employee")

        return func.HttpResponse(
            json.dumps({
                "status": "Failed",
                "message": "Unable to create employee"
            }),
            status_code=500,
            mimetype="application/json"
        )
# =========================================================
# UPDATE EMPLOYEE IN AZURE SQL
# =========================================================


@app.route(route="UpdateEmployee", methods=["PATCH"])
def update_employee(req: func.HttpRequest) -> func.HttpResponse:

    try:
        data = req.get_json()
    except ValueError:
        return func.HttpResponse(
            json.dumps({
                "status": "Failed",
                "message": "Invalid JSON request"
            }),
            status_code=400,
            mimetype="application/json"
        )

    if not isinstance(data, dict):
        return func.HttpResponse(
            json.dumps({
                "status": "Failed",
                "message": "Request body must be a JSON object"
            }),
            status_code=400,
            mimetype="application/json"
        )

    employee_id = data.get("employeeId")
    field_name = data.get("fieldName")
    new_value = data.get("newValue")

    if not isinstance(employee_id, str) or not employee_id.strip():
        return func.HttpResponse(
            json.dumps({
                "status": "Failed",
                "message": "Employee ID is required"
            }),
            status_code=400,
            mimetype="application/json"
        )

    allowed_fields = {
        "employeeName": ("EmployeeName", 100),
        "email": ("Email", 150),
        "department": ("Department", 100),
        "jobTitle": ("JobTitle", 100),
        "employmentStatus": ("EmploymentStatus", 30)
    }

    if field_name not in allowed_fields:
        return func.HttpResponse(
            json.dumps({
                "status": "Failed",
                "message": "Invalid field name",
                "allowedFields": list(allowed_fields.keys())
            }),
            status_code=400,
            mimetype="application/json"
        )

    column_name, max_length = allowed_fields[field_name]

    if not isinstance(new_value, str) or len(new_value) > max_length:
        return func.HttpResponse(
            json.dumps({
                "status": "Failed",
                "message": f"newValue must be text of at most {max_length} characters"
            }),
            status_code=400,
            mimetype="application/json"
        )

    if field_name == "employeeName" and not new_value.strip():
        return func.HttpResponse(
            json.dumps({
                "status": "Failed",
                "message": "Employee name cannot be empty"
            }),
            status_code=400,
            mimetype="application/json"
        )

    try:
        with get_sql_connection() as conn:
            cursor = conn.cursor()

            query = f"""
                UPDATE dbo.Employees
                SET [{column_name}] = ?
                WHERE EmployeeID = ?
            """

            cursor.execute(
                query,
                (new_value, employee_id.strip())
            )

            updated_rows = cursor.rowcount
            conn.commit()

        if updated_rows == 0:
            return func.HttpResponse(
                json.dumps({
                    "status": "Failed",
                    "message": "Employee not found"
                }),
                status_code=404,
                mimetype="application/json"
            )

        return func.HttpResponse(
            json.dumps({
                "status": "Success",
                "message": "Employee updated successfully",
                "employeeId": employee_id.strip(),
                "updatedField": field_name,
                "newValue": new_value
            }),
            status_code=200,
            mimetype="application/json"
        )

    except Exception:
        logging.exception("Failed to update employee")

        return func.HttpResponse(
            json.dumps({
                "status": "Failed",
                "message": "Unable to update employee"
            }),
            status_code=500,
            mimetype="application/json"
        )
# =========================================================
# DELETE EMPLOYEE FROM AZURE SQL
# =========================================================


@app.route(route="DeleteEmployee", methods=["DELETE"])
def delete_employee(req: func.HttpRequest) -> func.HttpResponse:

    try:
        data = req.get_json()

    except ValueError:
        return func.HttpResponse(
            json.dumps({
                "status": "Failed",
                "message": "Invalid JSON request"
            }),
            status_code=400,
            mimetype="application/json"
        )

    if not isinstance(data, dict):
        return func.HttpResponse(
            json.dumps({
                "status": "Failed",
                "message": "Request body must be a JSON object"
            }),
            status_code=400,
            mimetype="application/json"
        )

    employee_id = data.get("employeeId")
    confirm_delete = data.get("confirmDelete")

    if not isinstance(employee_id, str) or not employee_id.strip():
        return func.HttpResponse(
            json.dumps({
                "status": "Failed",
                "message": "Employee ID is required"
            }),
            status_code=400,
            mimetype="application/json"
        )

    if confirm_delete is not True:
        return func.HttpResponse(
            json.dumps({
                "status": "Failed",
                "message": "Deletion requires explicit confirmation"
            }),
            status_code=400,
            mimetype="application/json"
        )

    try:
        with get_sql_connection() as conn:
            cursor = conn.cursor()

            cursor.execute(
                """
                DELETE FROM dbo.Employees
                WHERE EmployeeID = ?
                """,
                (employee_id.strip(),)
            )

            deleted_rows = cursor.rowcount

            conn.commit()

        if deleted_rows == 0:
            return func.HttpResponse(
                json.dumps({
                    "status": "Failed",
                    "message": "Employee not found"
                }),
                status_code=404,
                mimetype="application/json"
            )

        return func.HttpResponse(
            json.dumps({
                "status": "Success",
                "message": "Employee deleted successfully",
                "employeeId": employee_id.strip()
            }),
            status_code=200,
            mimetype="application/json"
        )

    except Exception:
        logging.exception("Failed to delete employee")

        return func.HttpResponse(
            json.dumps({
                "status": "Failed",
                "message": "Unable to delete employee"
            }),
            status_code=500,
            mimetype="application/json"
        )
