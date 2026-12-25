import azure.functions as func
import logging
import json

app = func.FunctionApp(http_auth_level=func.AuthLevel.FUNCTION)


@app.route(route="httpget", methods=["GET"])
def http_get(req: func.HttpRequest) -> func.HttpResponse:
    name = req.params.get("name", "World")

    logging.info(f"Processing GET request. Name: {name}")

    return func.HttpResponse(f"Hello, {name}!")


@app.route(route="httppost", methods=["POST"])
def http_post(req: func.HttpRequest) -> func.HttpResponse:
    try:
        req_body = req.get_json()
        name = req_body.get('name')
        age = req_body.get('age')

        logging.info(f"Processing POST request. Name: {name}")

        if name and isinstance(name, str) and age and isinstance(age, int):
            return func.HttpResponse(f"Hello, {name}! You are {age} years old!")
        else:
            return func.HttpResponse(
                "Please provide both 'name' and 'age' in the request body.",
                status_code=400
            )
    except ValueError:
        return func.HttpResponse(
            "Invalid JSON in request body",
            status_code=400
        )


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

    employee = {
        "employeeId": employee_id,
        "employeeName": "Sample Employee",
        "department": "IT",
        "jobTitle": "Power Platform Developer",
        "employmentStatus": "Active"
    }

    return func.HttpResponse(
        json.dumps({
            "status": "Success",
            "employee": employee
        }),
        status_code=200,
        mimetype="application/json"
    )
