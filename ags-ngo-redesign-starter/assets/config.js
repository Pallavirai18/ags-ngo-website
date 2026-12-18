// Local development uses FastAPI on port 8000. In production, leave blank
// when the API is reverse-proxied on the same domain, or set your API origin.
window.AGS_API_BASE = (location.hostname === 'localhost' || location.hostname === '127.0.0.1')
  ? 'http://127.0.0.1:8000'
  : '';
// For a separately hosted production API, replace the value above with:
// window.AGS_API_BASE = 'https://YOUR-API-DOMAIN';
