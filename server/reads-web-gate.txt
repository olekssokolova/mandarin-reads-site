/**
 * reads-web-gate: lets signed-in subscribers read paid stories on mandarinreads.com.
 *
 *   GET /me/<ed>          -> {"premium": true|false}
 *   GET /text/<ed>/<id>   -> the story's JSON (free, or paid with an active subscription)
 *   both need  Authorization: Bearer <Firebase ID token>
 *
 * <ed> = mr | ck | vi | ko. The Firebase token is checked here (signature, project,
 * expiry). Whether the account is a subscriber is decided by each app's own content
 * gate, reached through a service binding, so no RevenueCat key is needed here.
 */
const ED = {
  mr: { project: "mandarin-reads", bind: "MR" },
  ck: { project: "chitay-kitay", bind: "CK" },
  vi: { project: "doc-hoa", bind: "VI" },
  ko: { project: "dokseo-haneo", bind: "KO" },
};
const PROBE = "tea03.json"; // a paid story in every edition: opening it proves the subscription
const ORIGINS = ["https://mandarinreads.com", "https://www.mandarinreads.com"];
const JWKS = "https://www.googleapis.com/service_accounts/v1/jwk/securetoken@system.gserviceaccount.com";
let keys = null, keysAt = 0;

export default {
  async fetch(req, env) {
    const o = req.headers.get("origin");
    const cors = {
      "access-control-allow-origin": ORIGINS.includes(o) ? o : ORIGINS[0],
      "access-control-allow-headers": "authorization",
      "access-control-allow-methods": "GET, OPTIONS",
      "access-control-max-age": "86400",
      vary: "origin",
    };
    const out = (b, status = 200) =>
      new Response(typeof b === "string" ? b : JSON.stringify(b), {
        status,
        headers: { ...cors, "content-type": "application/json; charset=utf-8", "cache-control": "private, no-store" },
      });
    if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: cors });
    if (req.method !== "GET") return out({ error: "method" }, 405);
    try {
      const m = new URL(req.url).pathname.match(/^\/(me|text)\/(mr|ck|vi|ko)(?:\/([a-zA-Z0-9_-]+))?$/);
      if (!m || (m[1] === "text") !== !!m[3]) return out({ error: "not-found" }, 404);
      const ed = ED[m[2]];
      const uid = await uidOf(req.headers.get("authorization") || "", ed.project);
      if (!uid) return out({ error: "sign-in" }, 401);
      const r = await env[ed.bind].fetch(
        `https://gate.internal/texts/${m[3] ? m[3] + ".json" : PROBE}?uid=${encodeURIComponent(uid)}`);
      if (m[1] === "me") {
        await r.body?.cancel();
        if (r.status >= 500) return out({ error: "try-later" }, 502);
        return out({ premium: r.ok });
      }
      if (!r.ok) return out({ error: r.status === 404 ? "not-found" : "subscription" }, r.status >= 500 ? 502 : r.status);
      return out(await r.text());
    } catch (e) {
      console.error("web-gate", e && e.message);
      return out({ error: "server" }, 500);
    }
  },
};

const b64 = (s) => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/")), (c) => c.charCodeAt(0));
const obj = (s) => JSON.parse(new TextDecoder().decode(b64(s)));

async function uidOf(header, project) {
  const p = header.replace(/^Bearer /, "").split(".");
  if (p.length !== 3) return null;
  let head, c;
  try { head = obj(p[0]); c = obj(p[1]); } catch { return null; }
  const now = Date.now() / 1000;
  if (head.alg !== "RS256" || c.aud !== project || c.iss !== `https://securetoken.google.com/${project}`) return null;
  if (!(c.exp > now) || !(c.iat <= now + 300) || typeof c.sub !== "string" || !/^[A-Za-z0-9_-]{1,128}$/.test(c.sub)) return null;
  const jwk = await findKey(head.kid);
  if (!jwk) return null;
  const key = await crypto.subtle.importKey("jwk", jwk, { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["verify"]);
  const ok = await crypto.subtle.verify("RSASSA-PKCS1-v1_5", key, b64(p[2]), new TextEncoder().encode(p[0] + "." + p[1]));
  return ok ? c.sub : null;
}
async function findKey(kid) {
  const hit = () => keys && keys.find((k) => k.kid === kid);
  if (Date.now() - keysAt > 3600e3 || (!hit() && Date.now() - keysAt > 60e3)) {
    const r = await fetch(JWKS);
    if (r.ok) { keys = (await r.json()).keys; keysAt = Date.now(); }
  }
  return hit();
}
