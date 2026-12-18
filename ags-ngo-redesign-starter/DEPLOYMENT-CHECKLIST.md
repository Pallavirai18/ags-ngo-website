# AGS website deployment checklist

## What is ready in this package
- Responsive static website pages and refreshed homepage.
- Organisation logo and supplied field photographs integrated locally.
- Navigation and gallery work without a build step.
- Contact form can target a same-origin API or a separately hosted API via `assets/config.js`.

## Before publishing the public website
1. Confirm the organisation has permission/consent to publish every identifiable person in the photographs.
2. Verify registered name, registration number, registered office, office phone, email, WhatsApp number and all legal disclosures.
3. Independently verify the donation QR and UPI recipient name. Confirm bank/payment ownership and tax-deduction claims; do not promise 80G or issue receipts unless authorised.
4. Replace any outdated event, programme or project descriptions with organisation-approved facts. No impact totals are invented in this redesign.
5. Add a privacy notice, data-retention policy and consent language for contact enquiries.
6. Configure a production API origin in `assets/config.js` if the API is on a separate domain. Use HTTPS for both frontend and API.
7. Configure production database, migrations, backups, monitoring, CORS allowlist, spam/rate limiting, secure secrets and error logging.
8. Complete a security review of the admin authentication and admin inbox before exposing them publicly. The current admin starter is documented as a development-only foundation and is not production-hardened.
9. Test every page, navigation link, form, donation instructions and phone/email link on desktop and mobile.
10. Connect the organisation's domain and deploy the static site to a static host (for example, Netlify, Cloudflare Pages or GitHub Pages). Deploy the API separately to a host that supports Python/FastAPI if contact storage is required.

## Contact API configuration
- Same domain/reverse proxy: leave `window.AGS_API_BASE = ""` in `assets/config.js` and route `/api` to FastAPI.
- Separate API domain: set `window.AGS_API_BASE = "https://YOUR-API-DOMAIN"` (no trailing slash). Add the final website origin to the backend `FRONTEND_ORIGINS` environment variable.

## Important current limitations
This ZIP is a redesigned website source package, not a live deployment. It does not provision a domain, hosting, production database, email delivery, payment gateway or verified admin accounts. The donation page displays the supplied QR/UPI details but does not process payments. The contact form requires a deployed and configured API. The admin dashboard/backend must be security-hardened before production use.
