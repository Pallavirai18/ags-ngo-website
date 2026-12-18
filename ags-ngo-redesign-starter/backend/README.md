# FastAPI backend starter

This is an API foundation only. It currently exposes `/`, `/health` and interactive API docs at `/docs`. It does not yet store members, process payments or issue documents.

## Setup (Windows PowerShell)
```powershell
cd backend
py -m venv .venv
.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs

Before real use, configure PostgreSQL, implement migrations, secure authentication, role permissions, input validation, audit logging, rate limits, backups and tests. Never store plaintext passwords or trust a payment success redirect; verify Razorpay signatures server-side and reconcile webhooks.

## Suggested roles
- `admin`: full organization control
- `manager`: approved member card/document operations and work reports
- `coordinator`: member referrals and own referral report
- `member`: own profile, documents, donation history and support requests

## Suggested next implementation order
1. PostgreSQL connection + SQLAlchemy models + Alembic migrations
2. Secure login/JWT + role permissions + audit trail
3. Member registration, admin verification and status changes
4. QR ID cards and appointment/certificate PDFs
5. Donation records + Razorpay orders/webhooks + receipts
6. Events, gallery uploads, projects, annual reports and contact tickets
7. CSV/XLSX reports, PWA, analytics and deployment


## Admin dashboard
See `../START-HERE-ADMIN-DASHBOARD.md` for private admin login setup and the contact enquiry inbox.
