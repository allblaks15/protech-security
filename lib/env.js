export const env = (name) => process.env[name] || "";
export const SITE_URL = () => (process.env.SITE_URL || "https://pro-tech.co.ke").replace(/\/$/, "");
export function missing(...names) {
  return names.filter((n) => !process.env[n]);
}
