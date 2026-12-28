# FreshCart Grocers
## Access Control Security Review Report

**Project:** FreshCart Grocers Staff Portal  
**Task:** Task 4 – Security Report and Handover  
**Technology:** Python, Flask, SQLite, Pytest  
**Testing Environment:** Local training application  
**Data:** Generated sample data only  
**Review Period:** December 2026

---

## 1. Executive Summary

An access control security review was conducted on the FreshCart Grocers Staff Portal to identify and address weaknesses in authentication, role-based access control, order ownership and session management.

Initial testing identified a session invalidation weakness. Additional review was performed for IDOR and privilege escalation.

Security improvements were implemented, and an automated Pytest suite was used to verify the corrected access controls.

The latest automated test execution confirmed that all seven tests passed.

## 2. Scope of Review

The review covered:

- Authentication and login protection.
- Role-based access control for administrators, managers and cashiers.
- Staff record access restrictions.
- Order viewing and ownership restrictions.
- Order status update permissions.
- Session invalidation after logout.
- Secret key and session cookie configuration.

All testing was performed on a local Flask application using generated sample records. No real staff or customer information was used.

## 3. Roles and Permissions

| Function | Admin | Manager | Cashier |
|---|---|---|---|
| Dashboard | Allowed | Allowed | Allowed |
| View staff | Allowed | Allowed | Denied |
| Add staff | Allowed | Denied | Denied |
| View orders | Allowed | Allowed | Own orders only |
| Update order status | Allowed | Allowed | Denied |

Permissions are enforced through server-side authentication and role checks.

## 4. Security Findings

### F-01: Insecure Direct Object Reference (IDOR)

**Initial status:** Inconclusive

The available order routes were reviewed. No individual order access route was identified during the initial review.

Order ownership restrictions were subsequently implemented using an `owner_id` field.

Automated testing confirmed that cashiers can view their assigned orders only.

**Remaining action:** Further testing of direct object references and unauthorized order identifiers is recommended.

### F-02: Privilege Escalation

**Initial status:** Not observed

A cashier attempted to access the administrator-only staff creation functionality.

The application returned HTTP 403 Forbidden.

No privilege escalation was confirmed during this test.

### F-03: Session Invalidation After Logout

**Initial status:** Failed

Initial testing showed that an old session cookie could still access a protected page after logout.

**Fix implemented:**

- Added a `session_version` field to the users database table.
- Stored the session version during login.
- Validated the saved version on protected requests.
- Incremented the database session version during logout.
- Cleared the current session after logout.

**Retest status:** PASS

The automated test `test_old_session_invalid_after_logout` confirmed that the previous session is rejected after logout.

## 5. Security Improvements Implemented

The following improvements were implemented:

1. Added authentication checks for protected routes.
2. Added database-backed role verification.
3. Restricted staff access to authorized roles.
4. Added order ownership checks for cashiers.
5. Restricted order status updates to administrators and managers.
6. Implemented session version validation.
7. Invalidated previous sessions after logout.
8. Configured the Flask secret key through the `SECRET_KEY` environment variable.
9. Enabled HttpOnly and SameSite=Lax session cookie settings.
10. Disabled Flask debug mode.

## 6. Automated Testing Results

Automated security tests were developed using Python Pytest.

| Test ID | Description | Result |
|---|---|---|
| TC-01 | Anonymous access to orders | PASS |
| TC-02 | Cashier access to staff | PASS |
| TC-03 | Manager access to staff | PASS |
| TC-04 | Cashier views own orders only | PASS |
| TC-05 | Cashier cannot update orders | PASS |
| TC-06 | Manager can update orders | PASS |
| TC-07 | Old session invalid after logout | PASS |

**Latest test execution:**

- Total tests: 7
- Passed: 7
- Failed: 0
- Pass rate: 100%
- Execution time: 9.18 seconds

Command used:

`py -3.13 -m pytest -v`

## 7. Remaining Risks and Recommendations

Although the implemented access controls passed the automated tests, some additional improvements are recommended before production deployment:

- Perform further IDOR testing against individual order resources.
- Enable Secure session cookies when deploying over HTTPS.
- Implement CSRF protection for state-changing requests.
- Use a strong production secret key and protect environment variables.
- Configure HTTPS and production-grade server settings.
- Add security logging and monitoring.
- Introduce rate limiting and stronger account management controls.

The current application is a local training lab and is not intended for production use.

## 8. Conclusion

The FreshCart Grocers Staff Portal was reviewed for broken access control weaknesses.

The initial session invalidation issue was addressed through database-backed session version validation. Role-based access controls and order ownership restrictions were also implemented.

The latest automated test execution confirmed seven passing tests with no failures.

Further IDOR testing and production security improvements remain recommended.

The project is ready for technical handover as a local cybersecurity training application.

---

**Prepared for:** FreshCart Grocers Operations Lead  
**Project:** Access Control Review  
**Technology:** Cyber Security  
**Evidence:** Project evidence folder and automated Pytest results