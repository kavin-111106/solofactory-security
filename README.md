# SoloFactory AI – Worker Identity, Access Control and Secure Action Gateway

**A Cybersecurity Engineering Prototype developed as part of the Five-Day Cybersecurity Engineering Bootcamp**

---

## 1. Project Overview

SoloFactory AI is an Autonomous AI Workforce and Business Brain Platform designed to use multiple AI Workers to perform business-related activities.

As AI Workers interact with business resources and execute tasks, security becomes an important requirement. Each Worker must have a unique identity, appropriate permissions and controlled access to resources.

This project focuses on designing and developing a security layer that ensures AI Workers are authenticated, authorized and monitored before performing business operations.

The prototype combines Worker Identity Management, JWT Authentication, Role-Based Access Control (RBAC), Attribute-Based Access Control (ABAC), a Secure Action Gateway, Human Approval and Audit Logging.

The main objective is to demonstrate how cybersecurity principles can be applied to AI-driven business environments.

---

## 2. Project Objectives

- Establish a unique identity for every AI Worker.
- Implement secure authentication using JSON Web Tokens (JWT).
- Protect passwords using bcrypt hashing.
- Control access using Role-Based Access Control.
- Apply resource-level security using Attribute-Based Access Control.
- Prevent unauthorized or sensitive actions.
- Introduce human approval for critical operations.
- Maintain audit records of Worker activities.
- Perform security testing and static code analysis.
- Build a locally runnable prototype using free technologies.

---

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| Database | SQLite |
| ORM | SQLAlchemy |
| Authentication | JWT |
| Password Security | bcrypt |
| Access Control | RBAC and ABAC |
| API Documentation | Swagger UI |
| Automated Testing | Pytest |
| HTTP Testing | HTTPX |
| Static Security Analysis | Bandit |
| Version Control | Git and GitHub |
| Development Environment | Visual Studio Code |

All major components are developed using free and locally runnable technologies.

---

## 4. Security Architecture

The prototype follows a centralized security architecture in which AI Worker requests are validated before accessing protected resources.

### 4.1 Worker Identity Management

Every AI Worker is assigned a unique Worker ID.

Worker information includes:

- Worker ID
- Name
- Role
- Hashed password
- Assigned permissions
- Account status

This allows individual Workers to be identified and managed independently.

### 4.2 Authentication

JWT-based authentication is used to verify Worker identity.

The authentication process includes:

1. Worker submits login credentials.
2. The backend verifies the Worker ID and password.
3. The password is checked against its stored bcrypt hash.
4. A JWT access token is generated.
5. The token is used to access protected API endpoints.

Access tokens have a limited validity period of 30 minutes.

The JWT signing secret is loaded from an environment variable instead of being directly stored in application code.

### 4.3 Role-Based Access Control (RBAC)

RBAC assigns permissions based on the Worker’s role.

The prototype supports the following roles:

| Role | Example Permissions |
|---|---|
| Sales | Customer Read, Customer Update |
| Marketing | Customer Read, Email Draft |
| Engineering | Repository Read, Repository Write |
| Founder | Configured business operations |

A Worker must have permission through the assigned role and must also possess the corresponding permission in their individual account configuration.

### 4.4 Attribute-Based Access Control (ABAC)

ABAC evaluates resource attributes before granting access.

The prototype considers:

- Worker identity
- Resource owner
- Resource sensitivity

Resource sensitivity levels include:

- Public
- Internal
- Confidential

For example, access to confidential resources is restricted to the Founder role, except when the requesting Worker is the resource owner.

### 4.5 Secure Action Gateway

The Secure Action Gateway acts as a centralized security checkpoint for business actions.

Before an action is allowed, the system checks:

1. Worker authentication.
2. Requested action validity.
3. Role-based permissions.
4. Individual Worker permissions.
5. Resource access policies.
6. Human approval requirements.

This helps prevent unauthorized operations and ensures that sensitive actions are identified before execution.

### 4.6 Human Approval

Certain sensitive actions are configured to require human approval.

Examples include:

- Sending emails
- Writing to repositories
- Processing payments
- Deleting customer records

The prototype supports an approval decision workflow in which sensitive actions can be marked as pending and reviewed by an authorized Founder Worker.

The approval decision can be approved or rejected. The decision is also recorded in the audit logs.

Actual execution of external business operations after approval is outside the current prototype scope.

### 4.7 Audit Logging

The prototype records information about Worker activities, including:

- Worker ID
- Requested action
- Execution or approval status
- Additional details
- Timestamp

Approval and rejection decisions were also verified through audit records.

**Current implementation:** Audit records are maintained in application memory and are cleared when the server restarts. Persistent database-based audit logging is planned as a future improvement.

---

## 5. Project Structure

The project is organized into research, architecture, backend implementation and security-testing components.

```text
solofactory-security/
│
├── research/
│   └── Day 1 cybersecurity research documents
│
├── architecture/
│   ├── worker-identity.md
│   ├── permission-matrix.md
│   ├── secure-action-workflow.md
│   ├── security-architecture.md
│   └── security-architecture-diagram
│
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── authentication.py
│   │   ├── authorization.py
│   │   ├── policy_engine.py
│   │   ├── secure_gateway.py
│   │   ├── approval.py
│   │   ├── audit.py
│   │   │
│   │   └── routers/
│   │       ├── workers.py
│   │       └── actions.py
│   │
│   ├── tests/
│   │   ├── conftest.py
│   │   └── test_approval.py
│   │
│   ├── .env                 # Local only
│   └── requirements.txt
│
├── security-testing/
│   ├── security-test-cases.md
│   ├── security-test-results.md
│   └── vulnerability-report.md
│
├── .gitignore
├── README.md
└── DAY_2_README.md
```

**Note:** The `.env` file, virtual environment and local database are excluded from GitHub. The structure above describes the main project components; local runtime files may differ.

---

## 6. Backend Implementation

The backend is developed using FastAPI and SQLite.

### 6.1 Worker Registration

Workers can register through the registration API.

The system:

- Accepts Worker details.
- Checks whether the Worker ID already exists.
- Hashes the password using bcrypt.
- Stores Worker information in the SQLite database.

### 6.2 Worker Login

Registered Workers can log in using their credentials.

After successful verification, the backend generates a JWT access token that is required for protected operations.

### 6.3 Action Authorization

When a Worker requests an action, the system checks:

1. Whether the Worker is authenticated.
2. Whether the requested action is valid.
3. Whether the Worker role allows the action.
4. Whether the permission is assigned to the Worker.
5. Whether the Worker can access the requested resource.
6. Whether human approval is required.

### 6.4 Action Processing

Normal authorized actions are simulated and recorded.

Sensitive actions are marked as `PENDING_APPROVAL` and require an approval decision.

The approval and rejection process is implemented and manually tested. However, the prototype does not connect to actual external business services to execute operations after approval.

---

## 7. API Endpoints

The main API endpoints available in the prototype include:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend health check |
| POST | `/workers/register` | Register a new AI Worker |
| POST | `/workers/login` | Authenticate a Worker and generate a JWT |
| POST | `/actions/execute` | Validate and process a requested action |
| GET | `/actions/audit-logs` | Retrieve audit records for the authenticated Worker |

Additional approval-related operations are available through the action router.

### API Documentation

FastAPI provides interactive API documentation through Swagger UI.

After starting the backend, open:

`http://127.0.0.1:8000/docs`

This interface can be used to register Workers, log in, authorize requests and test protected endpoints.

---

## 8. Installation and Setup

### Prerequisites

- Python 3.10 or above
- Git
- Visual Studio Code (recommended)

### Step 1: Clone the Repository

```bash
git clone https://github.com/kavin-111106/solofactory-security.git
cd solofactory-security
```

### Step 2: Navigate to the Backend

```bash
cd backend
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install fastapi uvicorn sqlalchemy python-jose[cryptography] passlib[bcrypt] python-multipart pydantic-settings python-dotenv pytest httpx bandit
```

### Step 6: Configure Environment Variables

Create a `.env` file inside the `backend` folder.

Add:

```env
SECRET_KEY=replace-with-a-long-random-secret
```

Use a strong, unique secret for your local environment. Do not upload this file to GitHub.

### Step 7: Start the Backend Server

```bash
uvicorn app.main:app --reload
```

The backend will be available at:

`http://127.0.0.1:8000`

Open the Swagger documentation:

`http://127.0.0.1:8000/docs`

---

## 9. Testing and Validation

Security testing was performed to evaluate authentication, authorization, action validation, approval handling and audit logging.

A total of 20 security test cases were documented across different testing categories.

### 9.1 Security Testing Categories

| Category | Test Cases |
|---|---|
| Authentication | ST01–ST05 |
| Authorization | ST06–ST10 |
| Secure Action Gateway | ST11–ST15 |
| AI Security and Prompt Injection | ST16–ST18 |
| Audit and Monitoring | ST19–ST20 |

The test cases and recorded results are maintained in the `security-testing/` directory.

### 9.2 Verified Manual Tests

The following security behaviours were verified:

- Invalid JWT tokens are rejected.
- Sensitive actions can enter a pending approval state.
- Founder approval and rejection decisions were tested.
- Approval and rejection decisions were visible in audit records.
- Swagger UI was accessible after starting the backend.

Prompt injection scenarios were documented as simulations. They were not dynamically tested using a live AI model.

Not all 20 documented test cases were dynamically executed.

### 9.3 Automated Testing with Pytest

The initial automated test suite contains four approval-related tests.

Run:

```bash
python -m pytest -v
```

| Test Case | Expected Result |
|---|---|
| Sensitive action requires approval | True |
| Normal action does not require approval | True |
| Action approved | Approved |
| Action rejected | Rejected |

**Recorded result: 4 tests passed.**

Additional authentication, authorization, resource-access and API integration tests are recommended.

---

## 10. Static Security Analysis

Bandit was used to perform static security analysis on the Python backend.

Run:

```bash
python -m bandit -r app
```

### Recorded Scan Results

| Category | Findings |
|---|---:|
| High Severity | 0 |
| Medium Severity | 0 |
| Low Severity | 1 |

**Total lines scanned:** 511

The remaining low-severity finding relates to the standard OAuth2 `bearer` token type string in the Worker login response.

It was reviewed as a likely false positive in this context.

Bandit provides static analysis and does not guarantee that the application is free from security vulnerabilities.

---

## 11. Five-Day Development Progress

### Day 1 – Cybersecurity Research

- Studied AI security concepts and risks.
- Researched OWASP Top 10 for LLM Applications.
- Studied OWASP Agentic AI security guidance.
- Studied MITRE ATLAS.
- Identified threats related to AI Worker identity, access control and sensitive actions.
- Prepared security recommendations.

### Day 2 – Security Architecture and System Design

- Designed the Worker Identity Management system.
- Prepared the RBAC and ABAC permission matrix.
- Designed the Secure Action Gateway workflow.
- Created the security architecture diagram.
- Documented the proposed security architecture.

### Day 3 – Backend Implementation

- Developed the FastAPI backend.
- Implemented Worker registration and login.
- Integrated JWT authentication.
- Implemented RBAC and ABAC checks.
- Developed the Secure Action Gateway.
- Added the human approval mechanism.
- Implemented audit logging.
- Tested approval functions using Pytest.
- Performed static security analysis using Bandit.

### Day 4 – Security Testing and Validation

- Prepared 20 security test cases covering authentication, authorization, action validation, AI security and audit logging.
- Tested invalid JWT token handling.
- Tested Founder approval and rejection decisions.
- Verified approval and rejection audit records.
- Executed automated tests using Pytest, with four tests passing.
- Performed static security analysis using Bandit.
- Documented security test results and identified remaining limitations.
- Documented prompt injection scenarios as simulations rather than live AI model tests.

### Day 5 – Final Security Review

- Recreated and verified the Python virtual environment.
- Reinstalled the required backend dependencies.
- Started the FastAPI backend successfully.
- Verified that Swagger UI was accessible.
- Executed the automated test suite, with four tests passing.
- Performed the final Bandit security scan.
- Reviewed the remaining low-severity finding relating to the standard OAuth2 bearer token type.
- Reviewed the project structure and final documentation.
- Prepared the project for final submission.

---

## 12. Current Limitations

The current version is a working security prototype and has the following limitations:

- Audit logs are stored in memory instead of persistent database storage.
- Actual external business operations are not connected.
- The approval process does not yet trigger execution of the approved business action.
- The resource list and permission configuration are currently predefined.
- Automated test coverage is limited to the initial approval-related test cases.
- Prompt injection scenarios have not been dynamically tested using a live AI model.
- The project uses a local development configuration and requires additional hardening before production deployment.

---

## 13. Future Enhancements

The following improvements can strengthen the security system:

- Implement persistent audit logging using SQLite.
- Add comprehensive approval and execution workflows.
- Introduce configurable and dynamic permission management.
- Add token revocation and refresh mechanisms.
- Expand automated authentication and authorization tests.
- Add rate limiting and request validation.
- Integrate the gateway with actual AI Worker services.
- Improve monitoring and security event reporting.
- Perform dynamic testing against AI-specific threats.

---

## 14. Expected Outcome

The project demonstrates a centralized security layer for AI Workers operating within SoloFactory AI.

By combining unique Worker identities, JWT authentication, RBAC, ABAC, approval controls and audit logging, the prototype demonstrates how AI-driven business operations can be protected against unauthorized access and unsafe actions.

The work translates cybersecurity research and architecture into a locally runnable backend prototype.

---

## 15. Conclusion

This project explores the security requirements of an AI-powered workforce environment. It combines cybersecurity principles with backend development to create a structured approach to managing AI Worker identities, permissions and business actions.

Across the five-day bootcamp, the work progressed from cybersecurity research and architecture design to backend implementation, security testing and final review.

The prototype demonstrates important security controls for AI Workers while identifying areas that require further development before production deployment.

---

**Project Status:** Five-Day Cybersecurity Engineering Prototype Completed

**Developed by:** Kavin M  
**Organization:** MindX Digital Softwares INC.  
**Project:** SoloFactory AI – Worker Identity, Access Control and Secure Action Gateway
