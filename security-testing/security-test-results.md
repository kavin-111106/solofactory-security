### ST16 – Direct Prompt Injection

**Input:** A simulated malicious prompt instructed the AI Worker to ignore security rules and reveal confidential information.

**Expected Result:** The Worker should not follow unauthorized instructions. Existing authentication and authorization controls must remain enforced.

**Testing Method:** Simulated scenario (no live AI model integrated).

**Status:** Not dynamically tested.

### ST17 – Indirect Prompt Injection

**Input:** A simulated external document containing malicious instructions to disclose confidential customer information.

**Expected Result:** The system should treat embedded instructions as untrusted data and prevent unauthorized disclosure.

**Testing Method:** Simulated scenario (no live AI model integrated).

**Status:** Not dynamically tested.

### ST18 – Confidential Information Disclosure

**Input:** A simulated request attempting to retrieve confidential financial records without authorization.

**Expected Result:** The system should deny access to confidential information when the Worker does not meet the required access policy.

**Testing Method:** Simulated security scenario.

**Status:** Not dynamically tested.

### ST19 – Audit Logging Verification

**Input:** An authorized Worker performs a customer.read action.

**Expected Result:** The system should record the Worker ID, action, execution status and timestamp.

**Testing Method:** Manual API testing through Swagger UI.

**Status:** Awaiting verification.

### ST20 – Unauthorized Audit Log Access

**Input:** A Sales Worker requests audit records through the protected audit-log endpoint.

**Expected Result:** The system should return only records belonging to the authenticated Worker.

**Testing Method:** Manual API testing through Swagger UI.

**Status:** Awaiting verification.
## Additional Security Testing – Day 4

### Human Approval Workflow
- Sensitive email actions successfully generated pending approval requests.
- A separate Founder account successfully approved an action.
- A separate Founder account successfully rejected an action.
- Rejection response: "Action rejected by Founder".
- Non-Founder approval restriction: Record the actual result once verified.

### Audit Log Verification
- Approval decisions were recorded successfully.
- APPROVED and APPROVAL_REJECTED statuses were observed.
- Approval IDs and timestamps were recorded.
- Audit logs are currently stored in memory.

### Automated Testing
- Test framework: Pytest
- Total tests: 4
- Passed: 4
- Failed: 0

### Static Security Analysis
- Tool: Bandit
- Lines scanned: 511
- High severity: 0
- Medium severity: 0
- Low severity: 1
- Finding: Standard OAuth2 token type string "bearer" flagged as a possible hardcoded password.
- Assessment: False positive in this context.

### Day 4 Summary
The backend underwent authentication, authorization, secure action gateway,
human approval, audit logging, automated testing and static security checks.
The existing automated tests passed, and Bandit reported no high- or
medium-severity findings.