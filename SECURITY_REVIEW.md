# Activity 6 — Short Security Review

## 1. Role-Based Access Control (RBAC)

| Role | Access level | Allowed actions |
|---|---|---|
| Member | Basic | View own profile |
| Manager | Elevated | View profile; read and create reports |
| Admin | Full administrative | All above; list users, delete users, and view audit logs |

## 2. Sensitive endpoints

| Endpoint | Member | Manager | Admin | Why sensitive? |
|---|---:|---:|---:|---|
| GET /profile | Yes | Yes | Yes | Personal account information |
| GET /reports | No | Yes | Yes | Business/report data |
| POST /reports | No | Yes | Yes | Creates or changes shared records |
| GET /users | No | No | Yes | Exposes user directory and account data |
| DELETE /users/{id} | No | No | Yes | Destructive account operation |
| GET /audit-logs | No | No | Yes | Reveals security and administrative events |

The executable policy is in security/rbac.py. It denies unknown roles, routes, and methods by default. This is a demonstration policy; a production API must also authenticate the caller and enforce record ownership where applicable.

## 3. Five security risks and mitigations

| # | Risk | Mitigation |
|---|---|---|
| 1 | Broken access control / privilege escalation: a Member invokes an Admin-only operation. | Enforce server-side RBAC on every request; deny by default; test each role against each sensitive endpoint. |
| 2 | IDOR (insecure direct object reference): a user changes an ID in the URL to read or delete another user's record. | Check resource ownership on the server for every object; never trust an ID supplied by the client; use authorization-scoped database queries. |
| 3 | SQL injection: untrusted input is concatenated into database queries. | Use parameterized queries or a safe ORM; validate input; give the database account least privilege. |
| 4 | Credential/session theft: passwords, API keys, or session tokens are exposed or reused. | Hash passwords with Argon2id or bcrypt; use HTTPS; store secrets outside source control; use short-lived, revocable tokens and secure, HttpOnly, SameSite cookies. |
| 5 | Brute-force attacks and account abuse: attackers repeatedly guess passwords or abuse endpoints. | Rate-limit login and sensitive endpoints; add progressive delays and monitoring; alert on repeated failures; use MFA for privileged accounts. |

## 4. Review conclusion

The sample applies least privilege: Member has the smallest access scope, Manager can work with reports, and Admin alone can manage users and inspect audit logs. The automated tests verify representative allow/deny decisions. Before production, add real authentication, per-record ownership checks, input validation, secure logging, rate limiting, and dependency/security scanning.

## 5. Run the security tests

    python -m pip install -r requirements.txt
    python -m pytest -v
