# Secure Action Gateway – Workflow Design

## 1. Introduction

The Secure Action Gateway is a centralized security layer in SoloFactory AI. It controls sensitive actions requested by AI Workers before they are executed.

Instead of allowing workers to directly interact with external applications or sensitive business resources, their requests are first checked by the gateway.

The gateway verifies worker identity, checks permissions, evaluates security policies and requests human approval whenever necessary.

## 2. Secure Action Workflow

The proposed workflow contains the following steps:

### Step 1: AI Worker Requests an Action
An AI Worker sends an action request to the Secure Action Gateway.

Example: A Sales Worker requests permission to send an email to a customer.

### Step 2: Identity Verification
The gateway verifies the identity of the requesting worker.

It checks whether:
- The worker is registered.
- The authentication token is valid.
- The worker account is active.

If verification fails, the request is rejected.

### Step 3: Permission Check
The authorization engine checks whether the worker has permission to perform the requested action.

It considers the worker's role, assigned permissions and requested resource.

### Step 4: Policy Evaluation
The policy engine evaluates additional security conditions, such as:
- Data sensitivity.
- Requested action type.
- Resource access scope.
- Business rules.
- Approval requirements.

### Step 5: Human Approval
If the requested action is sensitive, the gateway sends it for human approval.

The action remains pending until an authorized person approves or rejects it.

The approval must be linked to the exact requested action and resource. If the request changes or the approval expires, a new approval is required.

### Step 6: Action Execution
The gateway executes the action only when all required checks have passed.

If authorization or approval fails, the action is not executed.

### Step 7: Audit Logging
Every request is recorded in the security audit log.

The log includes:
- Worker ID.
- Requested action.
- Target resource.
- Timestamp.
- Authorization result.
- Approval status.
- Execution result.

Passwords, authentication tokens and sensitive business data should not be stored in plain text in the logs.

## 3. Example Scenario – Sales Worker Sending an Email

Consider a Sales Worker that wants to send a promotional email to a customer.

1. The Sales Worker submits an email request.
2. The gateway verifies the worker's identity.
3. The authorization engine checks its email permissions.
4. The policy engine evaluates the recipient and email content against configured rules.
5. If human approval is required, the request is sent to an authorized reviewer.
6. After approval, the gateway sends the email through the permitted email service.
7. The result is recorded in the audit log.

If the request is rejected or the approval expires, the email is not sent.

## 4. Benefits of the Secure Action Gateway

- Prevents direct unauthorized access to sensitive resources.
- Provides centralized authorization.
- Enforces security policies consistently.
- Adds human supervision for sensitive actions.
- Maintains an audit trail of worker activities.
- Helps identify suspicious or unexpected behaviour.

## 5. Conclusion

The Secure Action Gateway acts as a protective layer between AI Workers and business resources. By combining identity verification, permission checks, policy evaluation, human approval and audit logging, it provides a controlled approach to executing sensitive AI Worker actions.