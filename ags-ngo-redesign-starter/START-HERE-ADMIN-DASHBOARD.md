# AGS Admin Dashboard — setup

This adds a private admin login and a read-only inbox for website contact enquiries.

## 1. Open the project
Open the inner `ags-ngo-redesign-starter` folder in VS Code.

## 2. Configure admin credentials (required)
In the `backend` folder, copy `.env.example` to `.env`.
Edit `backend/.env` and set:
- `SECRET_KEY`: generate a random secret using the command below.
- `ADMIN_USERNAME`: choose an admin username.
- `ADMIN_PASSWORD`: choose a long, unique password.

Generate a secret from a terminal in the backend folder:
```cmd
uv run python -c "import secrets; print(secrets.token_urlsafe(48))"
```
Copy the printed value into `SECRET_KEY` in `.env`. Do not share or commit `.env`.

Example shape (use your own password and secret, not these example values):
```env
SECRET_KEY=paste_your_generated_random_secret_here
ADMIN_USERNAME=choose_your_username
ADMIN_PASSWORD=choose_a_long_unique_password
```

## 3. Install / sync
In a terminal opened inside `backend`:
```cmd
uv sync
```

## 4. Restart FastAPI
Stop the old server with Ctrl+C, then run:
```cmd
uv run uvicorn app.main:app --reload
```

## 5. Open the dashboard
Keep FastAPI running. Open `admin.html` with Live Server (port 5500 or 5501).
Sign in with the username and password you configured in `backend/.env`.

## 6. What you can do
- View all contact enquiries saved in the existing SQLite database.
- See sender name, email, phone, subject, message and date.
- Refresh the inbox and log out.

## Important limitations / security
- This is a local development dashboard. It is not deployed online.
- Keep `backend/.env` private; never send it in screenshots or upload it to GitHub.
- Use HTTPS and a production secret before deployment.
- This first dashboard is read-only: it does not yet manage members, donations, staff accounts or website content.
- There is no password reset or multi-admin management yet.
- The API returns all contact enquiries to an authenticated admin; add pagination and audit logging before production.
- Contact messages are stored on the same computer in `backend/ags_ngo.db`. Back up this file.
