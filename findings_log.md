# FreshCart Grocers - Task 2
## Broken Access Control Findings Log

### Project Information
- Project: FreshCart Grocers Staff Portal
- Task: Task 2 - Find Broken Access Control
- Testing Environment: Local Flask Application
- URL: http://127.0.0.1:5000
- Data: Generated Sample Data Only

### 1. Testing Summary

Six initial access control test cases were executed.

| Test ID | Test Description | Actual Status | Result |
|---|---|---|---|
| T2-01 | Cashier Access to Staff | 403 | PASS |
| T2-02 | Cashier Access to Orders | 200 | PASS |
| T2-03 | Cashier Update Order Status | 403 | PASS |
| T2-04 | Manager Access to Staff | 200 | PASS |
| T2-05 | Manager Update Order Status | 200 | PASS |
| T2-06 | Anonymous Access to Orders | 302 | PASS |

**Summary:**
- Total Test Cases: 6
- Passed: 6
- Failed: 0
- Pass Rate: 100%

### 2. Security Areas Reviewed

| Finding ID | Vulnerability Type | Status |
|---|---|---|
| F-01 | IDOR | Further review required |
| F-02 | Privilege Escalation | Not observed |
| F-03 | Session Invalidation | Fixed and successfully retested |

#### F-01: IDOR Review

- Test: Reviewed available order routes for individual order access.
- Observation: No individual order access route was identified.
- Result: Further testing required.
- Status: Inconclusive.

#### F-02: Privilege Escalation

- Test: Cashier attempted to access the admin-only staff-add function.
- Login Status: 302
- Staff Add Status: 403
- Expected Result: Access denied.
- Actual Result: HTTP 403 Forbidden.
- Result: PASS — Cashier could not access the admin-only function.
- Evidence: evidence/F-02.png

#### F-03: Session Invalidation After Logout

**Original Finding:** Old session cookie remained valid after logout and allowed access to `/staff` (HTTP 200).

**Remediation:** Added session version validation. The session version is incremented in the database during logout, invalidating previously issued sessions.

**Retest Results:**
- Login Status: 302
- Session Cookie Received: Yes
- Logout Status: 302
- Old Session Access Status: 302
- Result: PASS — Old session rejected.
- Evidence: evidence/F03_retest_PASS.png

**Status:** Fixed and Successfully Retested.

### 3. Secret Key Configuration

- Issue: A predictable fallback secret key was present in the application configuration.
- Recommendation: Configure a randomly generated secret key through the SECRET_KEY environment variable and avoid using a predictable fallback.
- Status: Configuration should be verified before claiming the issue is fully resolved.

### 4. Initial Observations

- Cashier access to the staff page was denied.
- Cashier access to the orders page was allowed.
- Cashier order status update was denied.
- Manager access to the staff page was allowed.
- Manager order status update was successful.
- Anonymous access to orders was redirected to the login page.

### 5. Conclusion

All six initial access control test cases passed successfully.

The cashier was denied access to restricted staff and order update functions, while the manager was allowed to perform authorized actions.

The cashier staff-add test did not show privilege escalation. No individual order access route was identified for IDOR testing.

An additional session invalidation test confirmed that an old session cookie remained valid after logout. Session version validation was implemented, and the retest successfully rejected the old session cookie.

Further review is required for IDOR and secret key configuration.

All tests were performed on the local FreshCart training application using generated sample data.
