// Public liveness check for the host and uptime monitors. Returns no configuration or internal detail.
export const dynamic = "force-dynamic";

export function GET(): Response {
  return Response.json({ status: "ok" }, { headers: { "Cache-Control": "no-store" } });
}
