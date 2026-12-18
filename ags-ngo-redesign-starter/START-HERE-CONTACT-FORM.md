# AGS website — contact form connected to backend

The Contact page now sends enquiries to FastAPI and saves them in a local SQLite database.
This is a development build; do not publish it as a production system yet.

## 1. Open the project
Open the inner `ags-ngo-redesign-starter` folder in VS Code.

## 2. Install backend dependencies
Open a terminal in the `backend` folder and run:

```cmd
uv sync
```

If you have already created a `.venv` in this backend, `uv sync` will install the additional packages.

## 3. Start the backend
Still inside `backend`, run:

```cmd
uv run uvicorn app.main:app --reload
```

Keep this terminal running. API documentation is at http://127.0.0.1:8000/docs.

## 4. Start the website
Open `index.html` or `contact.html` with VS Code Live Server. The default Live Server port 5500 is allowed by the backend.

## 5. Test
Open Contact, fill every field, and submit. You should see:
"Thank you! Your message has been received."

The database file `ags_ngo.db` is created inside the backend folder. The table is `contact_messages`.

## What is and isn't connected
- Connected: Contact form -> FastAPI -> SQLite database.
- Not connected yet: member registration, login, donation processing, admin dashboard, email/WhatsApp notifications.
- The donation QR is only the supplied image. Verify its payee before publishing.
- There is not yet a secure admin screen to view enquiries. Do not expose this local development API to the public.

## Production work still required
Add secure admin authentication and message management, HTTPS, spam/rate limiting, database backups, privacy notice/consent, deployment configuration, and test coverage before real public use.
