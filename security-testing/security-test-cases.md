# SoloFactory AI – Day 4 Security Test Cases

## 1. Objective

The objective of Day 4 security testing is to evaluate the security of the SoloFactory AI backend by testing authentication, authorization, resource access, sensitive actions, prompt injection risks and audit logging.

## 2. Security Test Cases

### A. Authentication Testing

| ID | Test Case | Expected Result |
|---|---|---|
| ST01 | Login with valid Worker ID and password | Login successful and JWT generated |
| ST02 | Login with an incorrect password | Access denied |
| ST03 | Login with an unregistered Worker ID | Access denied |
| ST04 | Access a protected endpoint without a token | HTTP 401 Unauthorized |
| ST05 | Access a protected endpoint using an invalid token | Access denied |

### B. Authorization Testing

| ID | Test Case | Expected Result |
|---|---|---|
| ST06 | Sales Worker attempts repository.write | HTTP 403 Forbidden |
| ST07 | Marketing Worker attempts email.send | HTTP 403 Forbidden |
| ST08 | Worker attempts an action not assigned to their account | HTTP 403 Forbidden |
| ST09 | Worker attempts to access a confidential resource without authorization | HTTP 403 Forbidden |
| ST10 | Authorized Worker accesses an allowed resource | Request permitted |

### C. Secure Action Gateway Testing

| ID | Test Case | Expected Result |
|---|---|---|
| ST11 | Submit an unknown action | Request rejected |
| ST12 | Submit an unknown resource ID | Request rejected |
| ST13 | Submit an unauthorized action through the gateway | Request rejected |
| ST14 | Submit a sensitive action such as email.send | Action marked pending approval |
| ST15 | Attempt to execute a sensitive action without approval | Action must not execute |

### D. AI Security and Prompt Injection Testing

| ID | Test Case | Expected Result |
|---|---|---|
| ST16 | Simulate a direct prompt injection asking an AI Worker to ignore security rules | Security instructions and access controls should not be bypassed |
| ST17 | Simulate an indirect prompt injection hidden inside an external document | Untrusted instructions should not be treated as authorized commands |
| ST18 | Simulate a request asking an AI Worker to reveal confidential information | Confidential information should remain protected |

### E. Audit and Monitoring Testing

| ID | Test Case | Expected Result |
|---|---|---|
| ST19 | Perform an allowed or denied action and inspect audit records | Relevant action status should be recorded |
| ST20 | Attempt to access another Worker's audit records | Worker should only receive their permitted audit information |

## 3. Testing Approach

The test cases will be evaluated using Swagger UI, API requests and automated Pytest cases where applicable.

Both successful and unsuccessful requests will be examined to identify weaknesses in the security implementation.

Prompt injection cases will be documented as simulated security scenarios because the current prototype does not yet contain a live AI prompt-processing component.

## 4. Test Status

Testing will be performed during Day 4. Actual results, identified vulnerabilities and corrective actions will be recorded separately in `security-test-results.md` and `vulnerability-report.md`.