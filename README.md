# SoloFactory AI – Worker Identity, Access Control & Secure Action Gateway

---

## 1. Project Overview

SoloFactory AI is an Autonomous AI Workforce and Business Brain Platform designed to support business operations through AI-powered workers.

As AI workers become capable of accessing business information and performing actions, it becomes important to ensure that every worker operates securely and only within its assigned permissions.

This project focuses on developing a security layer that manages AI worker identities, authenticates requests, controls access to resources, evaluates security policies, and requires human approval for sensitive actions.

The goal is to build a prototype of a secure action execution system that prevents unauthorized access and provides accountability for AI-driven operations.

## 2. Project Objectives

- Establish unique identities for AI workers.
- Implement secure authentication using JWT.
- Apply Role-Based Access Control (RBAC).
- Apply Attribute-Based Access Control (ABAC).
- Follow the principle of least privilege.
- Develop a Secure Action Gateway for validating requests.
- Introduce human approval for sensitive operations.
- Maintain audit logs for security monitoring.
- Identify and evaluate possible AI-related security threats.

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
| Automated Testing | Pytest |
| API Testing | Swagger UI |
| Static Security Analysis | Bandit |
| Version Control | Git and GitHub |

All components are based on a local development setup using free tools.

---

# 4. Development Progress

## Day 1 – Cybersecurity Research

The first day focused on understanding the security challenges associated with AI-powered workers and autonomous business systems.

### Research Areas

- Data Security Posture Management (DSPM).
- AI worker identity and access management.
- OWASP Top 10 for LLM Applications (2025).
- OWASP Top 10 for Agentic Applications (2026).
- MITRE ATLAS framework.
- Security risks associated with autonomous AI agents.

### Key Security Threats Identified

The research covered threats such as:

1. Prompt injection.
2. Unauthorized access.
3. Weak authentication.
4. Credential and secret exposure.
5. Broken Object Level Authorization (BOLA).
6. Excessive AI worker permissions.
7. Unsafe tool execution.
8. Unauthorized email operations.
9. Approval workflow manipulation.
10. Insufficient audit logging.
11. Data leakage.
12. Privilege escalation.
13. Insecure API access.
14. Malicious input handling.
15. Unauthorized resource modification.
16. Cascading agent failures.
17. Insecure inter-agent communication.
18. Inadequate monitoring.
19. Sensitive information exposure.
20. Uncontrolled autonomous actions.

### Research Outcome

The research established the need for unique worker identities, short-lived authentication tokens, least-privilege permissions, secure action validation, human approval, and proper audit logging.

## Day 2 – Security Architecture and Design

The second day focused on designing the architecture and defining how AI workers should interact with business resources securely.

### Architecture Components

- **AI Worker Identity:** Every worker has a unique identity.
- **Authentication Layer:** Validates worker credentials and JWT tokens.
- **RBAC:** Controls access based on assigned roles.
- **ABAC:** Evaluates resource ownership and sensitivity.
- **Secure Action Gateway:** Acts as the central validation layer before actions are executed.
- **Human Approval:** Requires authorization for sensitive operations.
- **Audit Logging:** Records security-related events for accountability.

### Worker Roles

| Worker Role | Assigned Permissions |
|---|---|
| Sales | Customer read and update |
| Marketing | Customer read and email draft |
| Engineering | Repository read and write |
| Founder | Access to all defined permissions |

### Secure Action Workflow

The designed workflow follows this sequence:

1. An AI worker initiates an action.
2. The authentication layer validates its identity.
3. The authorization layer checks assigned permissions.
4. The policy engine evaluates resource access.
5. Sensitive actions are forwarded for human approval.
6. The gateway allows or rejects the request.
7. Relevant events are recorded in audit logs.

### Documentation Created

- `architecture/worker-identity.md`
- `architecture/permission-matrix.md`
- `architecture/secure-action-workflow.md`
- `architecture/security-architecture.md`

An architecture diagram was also created to represent the overall security workflow.

## Day 3 – Backend Development

The third day focused on implementing the security architecture using Python and FastAPI.

### Implemented Features

**1. Worker Identity Management**

- Unique worker IDs.
- Worker registration.
- Role assignment.
- Permission assignment.
- Worker activation status.

**2. Authentication**

- Password hashing using bcrypt.
- Password verification.
- JWT access token generation.
- Token validation.
- Protected API endpoints.
- Token expiration configuration.

**3. Role-Based Access Control**

The backend checks whether the worker's assigned role permits the requested action.

**4. Attribute-Based Access Control**

The policy engine evaluates resource ownership and sensitivity.

Confidential resources are restricted to the Founder role in the current prototype.

**5. Secure Action Gateway**

The gateway combines role-based and attribute-based checks before allowing an action.

**6. Human Approval**

Sensitive operations such as email sending, repository writing, payment processing, and customer deletion are identified as actions requiring human approval.

**7. Audit Logging**

The prototype records security events, including worker identity, action, status, details, and timestamp.

### Backend Project Structure

```text
backend/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── authentication.py
│   ├── authorization.py
│   ├── policy_engine.py
│   ├── secure_gateway.py
│   ├── approval.py
│   ├── audit.py
│   │
│   └── routers/
│       ├── workers.py
│       └── actions.py
│
├── tests/
│   ├── conftest.py
│   └── test_approval.py
│
├── .env
└── solofactory.db
```

*Note: `.env`, the local database, and the virtual environment are excluded from Git tracking.*

### API Functionality

| Endpoint | Method | Purpose |
|---|---|---|
| `/` | GET | Backend health check |
| `/workers/register` | POST | Register a new AI worker |
| `/workers/login` | POST | Authenticate a worker |
| `/actions/execute` | POST | Submit an action request |
| `/actions/approve/{approval_id}` | POST | Process an approval decision |
| `/actions/audit-logs` | GET | Retrieve audit logs |

API requests can be tested through FastAPI Swagger UI:

`http://127.0.0.1:8000/docs`

## Day 4 – Security Testing and Vulnerability Assessment

The fourth day focused on evaluating the backend security mechanisms and identifying areas that require improvement.

### Security Testing Areas

- Authentication validation.
- Invalid and expired JWT token handling.
- Role-based permission enforcement.
- Resource access restrictions.
- Secure action gateway validation.
- Human approval and rejection.
- Audit log verification.
- AI-specific security threat scenarios.

### Security Test Documentation

The following files were created:

```text
security-testing/
│
├── security-test-cases.md
├── security-test-results.md
└── vulnerability-report.md
```

A total of 20 security test cases were documented across authentication, authorization, secure action execution, AI security, and audit monitoring.

### Observed Testing Results

**Authentication Testing**

An invalid JWT token was submitted to a protected endpoint. The backend rejected the request with:

`Invalid or expired token`

**Human Approval Testing**

The approval workflow was tested using separate Founder accounts. An authorized Founder successfully rejected a pending sensitive action.

Observed response:

`Action rejected by Founder`

**Audit Logging**

Audit logs were retrieved after approval testing. The recorded entries included worker IDs, action names, approval statuses, approval IDs, and timestamps.

**Automated Testing**

Command:

```bash
python -m pytest -v
```

Result:

`4 passed`

The automated tests covered approval requirements, normal actions, successful approval, and rejection.

**Static Security Analysis**

Command:

```bash
python -m bandit -r app
```

Results:

| Severity | Findings |
|---|---:|
| High | 0 |
| Medium | 0 |
| Low | 1 |

The single low-severity finding was related to the standard OAuth2 token type string `bearer`, reviewed as a false positive in this context.

### Testing Limitations

- Prompt injection scenarios were documented but not dynamically tested against a live AI model.
- Not all 20 planned security test cases were dynamically verified.
- Audit logs are currently stored in memory and are lost when the server restarts.
- Business operations are simulated rather than connected to real external services.
- Additional testing is required before production deployment.

---

# 5. Current Project Capabilities

At the end of Day 4, the prototype includes:

- AI worker registration and identity management.
- Password hashing and JWT authentication.
- Role-based access control.
- Attribute-based resource access policies.
- Secure Action Gateway.
- Sensitive action approval and rejection workflow.
- In-memory audit logging.
- Automated approval workflow tests.
- Static security analysis using Bandit.
- Documented security test cases and vulnerability assessment.

---

# 6. Future Improvements

The following improvements can be considered in the next development phase:

- Persistent audit logging using SQLite.
- More comprehensive automated security testing.
- Improved approval workflow with stronger separation of duties.
- Short-lived credentials and token revocation.
- Advanced ABAC policies.
- Prompt injection detection and mitigation.
- Secure integration with external AI tools.
- Rate limiting and API security enhancements.
- Improved monitoring and alerting.

# 7. Learning Outcomes

Through this project, I gained practical exposure to:

- AI worker identity and access management.
- Authentication using JWT.
- Password security using bcrypt.
- RBAC and ABAC implementation.
- Secure API development using FastAPI.
- Human-in-the-loop approval workflows.
- Security testing using Pytest.
- Static code analysis using Bandit.
- Threat identification and vulnerability documentation.
- Git and GitHub project management.

# 8. Conclusion

This project explores how security mechanisms can be applied to autonomous AI workers that interact with business resources and perform sensitive operations.

Across the first four days, the work progressed from cybersecurity research and architecture design to backend implementation and security testing.

The current prototype demonstrates the core concepts of worker identity, authentication, permission enforcement, secure action validation, human approval, and audit logging.

The remaining development phase will focus on reviewing the overall implementation, addressing limitations, and preparing the final project submission.

---


**Progress: Day 4 Completed**
