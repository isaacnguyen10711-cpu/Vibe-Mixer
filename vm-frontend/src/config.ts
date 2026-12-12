//empty on vercel since the backend lives on the same site, local dev still uses the .env url
export const API_URL = import.meta.env.VITE_API_URL ?? "";
