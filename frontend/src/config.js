// Same-origin by default: in production Flask serves both the app and /api,
// and in development Vite proxies /api to the Flask server (see vite.config.js).
export const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || '/api';
