// ONE-TIME database setup. Runs only the fixed migration in lib/schema-sql.js. Removed after use.
import pg from "pg";
import SQL from "../lib/schema-sql.js";

export default async function handler(req, res) {
  const token = process.env.MIGRATE_TOKEN;
  if (!token || req.headers.authorization !== `Bearer ${token}`) { res.statusCode = 401; return res.end("no"); }
  const url = (process.env.POSTGRES_URL_NON_POOLING || process.env.POSTGRES_URL || "").replace(/[?&]sslmode=[^&]*/, "");
  const client = new pg.Client({ connectionString: url, ssl: { rejectUnauthorized: false } });
  try {
    await client.connect();
    await client.query(SQL);
    await client.query("notify pgrst, 'reload schema'");
    res.end("ok");
  } catch (e) {
    res.statusCode = 500; res.end("error: " + e.message);
  } finally { await client.end().catch(() => {}); }
}
