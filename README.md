# FreshCart Grocers — Task 3: Access Control Fixes and Automated Testing

## Project Overview
This project fixes access-control weaknesses in a local Flask training application and verifies the security controls using automated Pytest tests. All records are generated sample data.

## 1. Security Fixes
- Added `login_required()` to verify authenticated sessions and session versions.
- Added `roles_required()` to verify user roles against the database.
- Added `owner_id` to orders to enforce cashier order ownership.
- Cashiers can view only their assigned orders.
- Admins and managers can view and update all orders.
- Restricted staff access to admin and manager roles.
- Restricted staff creation to administrators.
- Invalidated previous sessions after logout using session version validation.

## 2. Automated Access Control Tests

The test suite is in `test_access_control.py` and contains seven automated tests:

| Test Case | Description | Expected Result |
|---|---|---|
| TC-01 | Anonymous access to orders | Denied |
| TC-02 | Cashier access to staff | Denied |
| TC-03 | Manager access to staff | Allowed |
| TC-04 | Cashier views own orders only | Allowed |
| TC-05 | Cashier updates order status | Denied |
| TC-06 | Manager updates order status | Allowed |
| TC-07 | Reuse old session after logout | Denied |

## 3. How to Run the Tests

Install the dependencies:

```powershell
py -3.13 -m pip install -r requirements.txt
```

Run the automated tests:

```powershell
py -3.13 -m pytest -v
```

## 4. Latest Test Results

```text
collected 7 items

test_access_control.py::test_anonymous_cannot_access_orders PASSED
test_access_control.py::test_cashier_cannot_access_staff PASSED
test_access_control.py::test_manager_can_access_staff PASSED
test_access_control.py::test_cashier_can_access_own_orders_only PASSED
test_access_control.py::test_cashier_cannot_update_order PASSED
test_access_control.py::test_manager_can_update_order PASSED
test_access_control.py::test_old_session_invalid_after_logout PASSED

7 passed in 8.06s
```

- Total tests: 7
- Passed: 7
- Failed: 0
- Pass rate: 100%

## 5. Conclusion

The access-control fixes were verified through seven automated tests. The application enforces authentication, role-based permissions, cashier order ownership, and session invalidation after logout.


# FreshCart Grocers — Staff Portal (Task 1)

A local training application for an access-control review. **All staff and order records are generated sample data. Do not connect this lab to a real company system or use real personal data.**

## Technology
- Python 3
- Flask
- SQLite
- HTML and CSS
- Git and GitHub

## Setup (Windows PowerShell)

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

If PowerShell blocks activation, use Command Prompt:
```cmd
venv\Scripts\activate.bat
```
Or run the environment's Python directly:
```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe app.py
```

Open http://127.0.0.1:5000 in your browser. The SQLite database and sample records are created automatically the first time the app starts.

## Local demonstration accounts

| Username | Password | Role |
|---|---|---|
| admin | AdminDemo123! | admin |
| manager | ManagerDemo123! | manager |
| cashier | CashierDemo123! | cashier |

These are public demo credentials for a local coursework lab only. Never reuse them or deploy them to a public server.

## Roles and permissions map

| Page / action | Admin | Manager | Cashier |
|---|---:|---:|---:|
| Dashboard | View | View | View |
| Staff list | View | View | Denied |
| Add staff record | Allowed | Denied | Denied |
| Orders list | View | View | View |
| Update order status | Allowed | Allowed | Denied |
| Manage roles | Not implemented in Task 1 | Not implemented | Not implemented |

Task 1 implements the role checks on the server for the pages and actions listed above. Hiding a navigation link is not treated as a security control by itself.

## Pages
- `/login` — login form
- `/dashboard` — signed-in landing page
- `/staff` — admin and manager staff view
- `/staff/add` — admin-only sample staff creation (POST)
- `/orders` — all signed-in roles can view sample orders
- `/orders/<id>/status` — admin/manager order status update (POST)
- `/logout` — ends the local session (POST)

## Database
`freshcart.db` is generated locally and excluded from Git by `.gitignore`. Passwords are stored as Werkzeug password hashes, not plain text. SQL statements use placeholders for user-provided values.

## Manual verification checklist
1. Sign in as each of the three accounts.
2. Confirm each account sees the dashboard and orders.
3. Confirm admin and manager can view `/staff`, while cashier receives HTTP 403.
4. Confirm only admin sees and can submit the Add Staff form.
5. Confirm admin and manager can update an order status; cashier cannot.
6. Log out and confirm protected pages redirect to login.
7. Record the results in your Task 1 submission note.

## GitHub submission

```bash
git init
git add .
git commit -m "Complete FreshCart Task 1 lab portal"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/freshcart-access-control-review.git
git push -u origin main
```

Create the repository on GitHub first, then replace `YOUR-USERNAME` with your GitHub username.

## Security and scope notes
This is a learning lab, not a production-ready application. Before any real deployment, configure a strong secret key using an environment variable, add CSRF protection, HTTPS, secure cookie settings, rate limiting, robust account management, logging, and production deployment settings. Task 2 should test only this local sample application.

## Task 2: Access Control and Security Testing

### 1. Test Results

Six initial role-based access control test cases were executed.

Test ID	Test Name	Request	Expected	Actual Response	Result
T2-01	Cashier to Staff	GET /staff	403	403 Forbidden	PASS
T2-02	Cashier to Orders	GET /orders	200	200 OK	PASS
T2-03	Cashier to Update Order Status	POST /orders/1/status	403	403 Forbidden	PASS
T2-04	Manager to Staff List	GET /staff	200	200 OK	PASS
T2-05	Manager to Update Order Status	POST /orders/1/status	200	POST 302 → GET 200	PASS
T2-06	Anonymous to Orders	GET /orders	302	302 Redirect to Login	PASS

- Total test cases: 6
- Passed: 5
- Failed: 1
- Pass rate: 83.33%

### 3. Additional Security Findings

**F-01: IDOR**
- No individual order access route or user ownership field was identified.
- IDOR vulnerability was not confirmed.
- Further testing is required.

**F-02: Privilege Escalation**
- Cashier attempted to access the admin-only staff-add function.
- Access was denied with HTTP 403.
- No privilege escalation was confirmed in this test.

**F-03 — Session Invalidation After Logout**

- **Status: FAIL**
- **Actual Result: HTTP 200**
- **Finding: The old session cookie remained valid after logout.**
- **Conclusion: Session invalidation test failed.**

### 4. Secret Key Configuration

- The Flask secret key is loaded through the `SECRET_KEY` environment variable.
- No hardcoded secret key is used in `app.py`.
- A randomly generated secret key was configured permanently in the Windows user environment.
- Secret key configuration was successfully verified.
- The secret key was rotated after session cookie exposure.

**Status: Configured and Verified**

### 5. Evidence
All test evidence screenshots are saved in the `evidence/` folder, including:

- T2-01.png to T2-06.png
- F01_idor_check.png
- F02_privilege_test.png
- F03_logout_test.png
- F03_session_reuse.png
- F03_retest_PASS.png

### 6. Conclusion

Additional security improvements were implemented:

- Secret key configuration through an environment variable.
- Session cookie protection using HttpOnly and SameSite=Lax.
- Secret key rotation after cookie exposure.
- Flask debug mode disabled.
- `.gitignore` added to exclude environment files, Python cache, virtual environments, and local database files.

The application was tested successfully after these changes.

## Secret Key Security

- Flask secret key is loaded through the `SECRET_KEY` environment variable.
- The secret key is not hardcoded in `app.py`.
- A randomly generated secret key was configured in the Windows user environment.
- Secret key configuration was successfully verified.
- The secret key was rotated after session cookie exposure.
- `SESSION_COOKIE_HTTPONLY` is enabled.
- `SESSION_COOKIE_SAMESITE` is set to `Lax`.

### Session Cookie Verification

- Session cookie successfully generated.
- HttpOnly attribute verified.
- SameSite=Lax attribute verified.
- Login tested successfully after key rotation.

**Evidence:** `evidence/session_cookie_security.png`

**Additional Evidence:** `evidence/secret_key_configured.png`

**Status: Configured and Verified**

### Evidence
Screenshot: `evidence/secret_key_configured.png`

## Flask Debug Mode Security

- Flask debug mode has been disabled.
- Application is configured with `debug=False`.
- This reduces the risk of exposing sensitive debugging information.


## Task 3: Access Control Fixes and Automated Testing

### 1. Security Fixes
- Added `owner_id` to the orders table to support order ownership checks.
- Restricted cashier access to their own assigned orders.
- Verified user roles against database records for protected staff operations.
- Restricted order status updates to admin and manager roles.
- Maintained session version validation to invalidate old sessions after logout.

### 2. Automated Access Control Tests

Automated tests were created using Python Pytest to verify access permissions.

| Test Case | Description | Result |
|---|---|---|
| TC-01 | Anonymous access to orders | PASS |
| TC-02 | Cashier access to staff | PASS |
| TC-03 | Manager access to staff | PASS |
| TC-04 | Cashier views own orders only | PASS |
| TC-05 | Cashier cannot update order | PASS |
| TC-06 | Manager updates order | PASS |
| TC-07 | Reusing old session cookie after logout | PASS |

### 3. Test Summary
- Total automated tests: 7
- Passed: 7
- Failed: 0
- Pass rate: 100%

### 4. Test Execution

Run automated tests using:

`py -3.13 -m pytest -v`

Latest test result: **7 passed in 8.06s.**

### 5. Conclusion
The access control improvements were tested successfully. Automated tests confirmed that anonymous users and unauthorized roles are restricted, cashiers can view only their assigned orders, and managers can access staff records and update order statuses.

---

## Task 4 — Security Report and Final Handover

### Security Report

The final access control security review report is available here:

[SECURITY_REPORT.md](SECURITY_REPORT.md)

The report covers the review scope, roles and permissions, security findings, implemented fixes, automated testing results, and remaining risks.

### Automated Testing

Run the automated tests using:

```powershell
py -3.13 -m pytest -v
```

Latest test result: **7 passed, 0 failed.**

## Task 4 – Screen Recording

Final demonstration video:

[Watch FreshCart Task 4 Final Demonstration](https://github.com/zillayhuma-cyber/freshcart-access-control-lab-1/blob/main/FreshCart_Task4_Final_Demonstration.mp4.mp4)
