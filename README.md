# OgnatEmployeeAPI | Azure Functions REST API

A Python-based serverless REST API developed for **Ognat Software Solutions LLP**, demonstrating Azure Functions development, API deployment, and integration with Microsoft Copilot Studio.

## Project Overview

OgnatEmployeeAPI is an Azure Functions project designed to expose employee-related information through HTTP endpoints.

The project demonstrates how an Azure Function can be integrated with a Microsoft Copilot Studio agent using an OpenAPI specification and API-key authentication.

The API is integrated with the **Ognat Azure API Agent**, which is separate from the Ognat Employee Registration Agent.

### Key Objectives

- Develop REST APIs using Python and Azure Functions.
- Deploy serverless APIs to Microsoft Azure.
- Integrate REST API endpoints with Microsoft Copilot Studio.
- Configure API-key authentication.
- Retrieve employee information through conversational AI.
- Explore future integration with Microsoft Dataverse.

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3.12 | API development |
| Azure Functions | Serverless API hosting |
| Azure Functions Core Tools v4 | Local development and testing |
| Visual Studio Code | Development environment |
| OpenAPI | REST API specification |
| Microsoft Copilot Studio | AI agent integration |
| Azure | Cloud deployment |
| Microsoft Dataverse | Planned live employee data integration |
| Git and GitHub | Version control |

## Implemented Features

| Feature | Status |
|---------|--------|
| Azure Functions Python project | Completed |
| Employee information GET endpoint | Created and deployed |
| Local API execution | Completed |
| Azure Functions deployment | Completed |
| OpenAPI specification | Created |
| Copilot Studio REST API tool | Configured |
| API-key authentication | Configured |
| Ognat Azure API Agent integration | Completed |
| Sample HTTP GET endpoint | Created |
| Sample HTTP POST endpoint | Created |
| Live Dataverse employee retrieval | Not yet verified |
| Employee update PATCH API | Planned |

## Solution Architecture

```text
                    User
                     |
                     v
           Microsoft Copilot Studio
                     |
                     v
             Ognat Azure API Agent
                     |
                     v
          Get Employee Information
                REST API Tool
                     |
                     v
              OpenAPI Definition
                     |
                     v
              Azure Functions
                     |
                     v
              get_employee_info
                     |
                     v
                JSON Response
                     |
                     v
             Copilot Studio Agent
                     |
                     v
                 User
```

The current employee data source should be verified in `function_app.py`.

Live Dataverse connectivity is a planned enhancement and should not be assumed from successful API deployment.

## Project Structure

```text
OgnatEmployeeAPI/
|
|-- function_app.py
|-- host.json
|-- requirements.txt
|-- azure.yaml
|-- README.md
|-- LICENSE
|-- .gitignore
|-- .funcignore
|-- Ognat_Azure_Employee_API_OpenAPI.yaml
|-- test.http
|-- testdata.json
|
|-- infra/
|   |-- main.bicep
|   |-- main.parameters.json
|   |-- app/
|
|-- .github/
|-- .vscode/
|-- .devcontainer/
```

Local development files such as `.venv/`, `local.settings.json`, and Azurite storage files must not be committed to GitHub.

## Prerequisites

Before running the project, install:

1. Python 3.12
2. Visual Studio Code
3. Azure Functions extension for VS Code
4. Azure Functions Core Tools v4
5. Git
6. An Azure subscription for deployment

## Local Development Setup

### Step 1: Clone the Repository

```powershell
git clone https://github.com/Praveenkumaravishakula/Azure-Function-App.git
```

Navigate to the project:

```powershell
cd Azure-Function-App
```

### Step 2: Create a Virtual Environment

```powershell
py -3.12 -m venv .venv
```

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### Step 4: Configure Local Settings

Create a `local.settings.json` file in the project root.

Example:

```json
{
  "IsEncrypted": false,
  "Values": {
    "AzureWebJobsStorage": "UseDevelopmentStorage=true",
    "FUNCTIONS_WORKER_RUNTIME": "python"
  }
}
```

This example assumes Azurite is available for local storage emulation.

Additional settings may be required depending on the function implementation.

Never commit real API keys, connection strings, or credentials.

### Step 5: Start Azure Functions

Start Azurite if local storage emulation is required.

Run:

```powershell
func start
```

If the `func` command conflicts with an existing npm installation, use the Windows MSI executable:

```powershell
& "C:\Program Files\Microsoft\Azure Functions Core Tools\func.exe" start
```

During development, Azure Functions Core Tools version 4.17.0 was successfully used.

## Available API Endpoints

The following routes were observed during local development.

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/GetEmployeeInfo | Employee information endpoint |
| GET | /api/httpget | Sample HTTP GET endpoint |
| POST | /api/httppost | Sample HTTP POST endpoint |

### Employee Information API

```http
GET http://localhost:7071/api/GetEmployeeInfo
```

Example PowerShell request:

```powershell
Invoke-RestMethod -Method Get -Uri "http://localhost:7071/api/GetEmployeeInfo"
```

Depending on the function implementation, additional parameters or authentication may be required.

### Sample HTTP GET API

```http
GET http://localhost:7071/api/httpget
```

### Sample HTTP POST API

```http
POST http://localhost:7071/api/httppost
```

The sample POST endpoint was available locally.

Dataverse persistence through this endpoint has not been verified.

## Azure Deployment

The Azure Functions project was successfully deployed to Microsoft Azure.

### Deployment Workflow

1. Sign in to Azure using Visual Studio Code.
2. Open the Azure Functions project.
3. Select the intended Azure Function App.
4. Deploy the project using the Azure Functions extension.
5. Verify deployment in the Azure portal.
6. Configure application settings and authentication.
7. Test the deployed endpoint.

The repository also includes Azure Developer CLI configuration and Bicep infrastructure templates.

These files support infrastructure-as-code deployment workflows.

## Microsoft Copilot Studio Integration

The deployed employee information API was integrated into the **Ognat Azure API Agent**.

### Step 1: Create the Agent

Create a dedicated agent in Microsoft Copilot Studio.

Agent name:

**Ognat Azure API Agent**

### Step 2: Add the REST API Tool

Navigate to:

```text
Copilot Studio
    |
    v
Ognat Azure API Agent
    |
    v
Tools
    |
    v
Add Tool
    |
    v
REST API
```

Import the OpenAPI specification:

```text
Ognat_Azure_Employee_API_OpenAPI.yaml
```

### Step 3: Configure Authentication

Configure API-key authentication for the REST API connection.

Store API credentials securely.

Do not expose authentication keys in the repository.

### Step 4: Configure the Tool

Tool name:

**Get employee information**

The tool enables the Copilot Studio agent to invoke the deployed Azure Function.

### Step 5: Test the Integration

Example user request:

```text
Get employee information using the Azure API.
```

Expected execution flow:

1. The user requests employee information.
2. Copilot Studio identifies the appropriate tool.
3. The agent invokes the REST API.
4. Azure Functions processes the HTTP request.
5. The API returns a response.
6. The agent presents the result to the user.

The API integration was configured during development.

Live employee retrieval from Dataverse remains to be verified.

## Future Enhancements

### 1. Microsoft Dataverse Integration

Connect Azure Functions to Microsoft Dataverse to retrieve live employee records.

Potential implementation:

- Configure Azure Function managed identity.
- Grant appropriate Dataverse application permissions.
- Authenticate using Microsoft Entra ID.
- Query employee records through the Dataverse Web API.
- Return structured JSON responses.

### 2. Employee Registration API

Develop a POST endpoint that accepts employee information and creates records in Dataverse.

### 3. Employee Update API

Implement a PATCH endpoint supporting controlled employee updates.

Planned capabilities:

- Employee lookup by ID
- Field validation
- Allowed-column configuration
- Secure Dataverse updates
- Structured error responses

### 4. Enhanced API Security

Explore:

- Microsoft Entra ID authentication
- Managed identities
- Least-privilege access
- Input validation
- Secure application configuration
- Application Insights monitoring

## Security Best Practices

- Never commit `local.settings.json`.
- Keep API keys and secrets outside source control.
- Exclude local Azurite storage files.
- Use managed identities where appropriate.
- Validate incoming API requests.
- Avoid exposing sensitive employee information.
- Restrict write operations to authorized users.
- Rotate credentials if they are accidentally exposed.

## Learning Outcomes

This project provided practical experience with:

- Creating Azure Functions using Python.
- Configuring HTTP-triggered APIs.
- Running and testing functions locally.
- Deploying serverless applications to Azure.
- Creating OpenAPI specifications.
- Connecting REST APIs to Copilot Studio.
- Configuring API-key authentication.
- Understanding the integration between conversational AI and backend APIs.
- Preparing Azure Functions for future Dataverse integration.

## Portfolio Summary

Developed and deployed a Python-based Azure Functions REST API for employee-information retrieval and integrated it with a dedicated Microsoft Copilot Studio agent using an OpenAPI specification and API-key authentication.

The solution demonstrates serverless API development, Azure cloud deployment, REST API integration, and AI-powered business application extensibility.

## Project Information

**Project Name:** OgnatEmployeeAPI

**Organization:** Ognat Software Solutions LLP

**Platform:** Microsoft Azure

**Language:** Python

**AI Integration:** Microsoft Copilot Studio

**Repository:** https://github.com/Praveenkumaravishakula/Azure-Function-App

## License

See the `LICENSE` file for license information.