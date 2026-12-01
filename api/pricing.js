import { PRICING } from "../lib/pricing.js";

export default function handler(req, res) {
  res.setHeader("Cache-Control", "public, max-age=300");
  res.setHeader("Content-Type", "application/json");
  res.end(JSON.stringify(PRICING));
}
