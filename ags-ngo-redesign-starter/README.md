# Atulya Gramoday Sangathan — redesigned website starter

This project combines public information visible on the previous `agsags.org` website with the requested NGO website and management-system feature list.

## Run the public website
1. Extract the ZIP.
2. Open this folder in VS Code.
3. Install the VS Code extension **Live Server** (Ritwick Dey), if needed.
4. Right-click `index.html` → **Open with Live Server**.

No Node installation is required for the static public pages.

## Included pages
- Home, Who We Are, Our Work, Projects, Gallery, News & Events, Contact, Donate, Login
- Responsive mobile navigation
- English/Hindi toggle for the hero copy (translation coverage must be expanded)
- WhatsApp contact shortcut
- Demo contact/donation enquiry forms
- Initial FastAPI backend scaffold in `/backend`

## Important: demo vs production
This is a starter, not a finished production NGO platform. The forms currently show a demo message and do not save data. The login page does not authenticate users. Do not collect real member data or publish it as a live payment system yet.

Not yet implemented:
- Production database models/migrations and role-based authentication
- QR membership cards, appointment letters, certificates and donation receipts
- Razorpay live checkout and webhook verification
- Admin / Manager / Coordinator permissions and audit logs
- Member blocking, deactivation and verification workflows
- Excel exports, media uploads, event management and reports
- PWA install/offline support, analytics, automated birthday banners
- Deployment, backups, monitoring and security review

## Backend scaffold
See `backend/README.md`. Keep secrets in environment variables; never commit `.env`.


## Organization photographs and logo
The homepage, gallery, header/footer branding, and donation page now use the
organization logo, two organization photographs, and donation QR screenshot
provided by the organization. Confirm permission to publish all photographs
and independently verify the donation QR/UPI recipient before making the
website public. The QR image is a visual payment aid only; payment confirmation,
receipts, and Razorpay integration are not implemented.


## Contact form backend
See `START-HERE-CONTACT-FORM.md`. The Contact page is wired to the FastAPI
`POST /api/contact` endpoint and saves enquiries to a local SQLite database
for development. This does not yet include an authenticated admin inbox.


## Admin dashboard
A local admin dashboard is available at `admin.html`. Configure credentials in `backend/.env` and follow `START-HERE-ADMIN-DASHBOARD.md` before signing in.


## Homepage refresh and deployment
The homepage and gallery have been redesigned using the organisation-provided Jalalpur community photographs. Review `DEPLOYMENT-CHECKLIST.md` before publishing. This is source code, not a live hosted website; donation processing and production admin services are not connected.


## Latest homepage update
- The homepage hero now uses the Jalalpur workshop photograph as one single rectangular image; the overlapping thumbnail has been removed.
- Added the supplied women’s awareness-display photograph to the homepage and gallery.
- Added the Secretary’s portrait and a proposed message. **The message is draft copy and must be reviewed and approved by the Secretary before publication as his statement.**
- The language control now switches homepage content between English and Hindi and remembers the selection in the browser.
