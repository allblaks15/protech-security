// ONE-TIME database setup. Runs only the fixed migration in lib/schema-sql.js,
// or deletes a single test order (business = 'TEST ORDER - delete'). Removed after use.
import pg from "pg";
import SQL from "../lib/schema-sql.js";

export default async function handler(req, res) {
  const token = process.env.MIGRATE_TOKEN;
  if (!token || req.headers.authorization !== `Bearer ${token}`) { res.statusCode = 401; return res.end("no"); }
  const ref = new URL(req.url, "http://x").searchParams.get("cleanup");
  const url = (process.env.POSTGRES_URL_NON_POOLING || process.env.POSTGRES_URL || "").replace(/[?&]sslmode=[^&]*/, "");
  const client = new pg.Client({ connectionString: url, ssl: { rejectUnauthorized: false } });
  try {
    await client.connect();
    if (ref) {
      if (!/^PD-[A-Z0-9]{6}$/.test(ref)) { res.statusCode = 400; return res.end("bad ref"); }
      const r = await client.query("delete from orders where ref = $1 and business = 'TEST ORDER - delete'", [ref]);
      return res.end("deleted " + r.rowCount);
    }
    await client.query(SQL);
    await client.query("notify pgrst, 'reload schema'");
    res.end("ok");
  } catch (e) {
    res.statusCode = 500; res.end("error: " + e.message);
  } finally { await client.end().catch(() => {}); }
}
