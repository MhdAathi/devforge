import "server-only";

// One server logger. It records what happened (event, route, status, request id), never request bodies,
// and masks any field whose name looks sensitive. Extend SENSITIVE for project-specific fields.
const SENSITIVE = /pass(word)?|secret|token|authorization|cookie|api[-_]?key|email|phone|session/i;

type Fields = Record<string, unknown>;

export function redact(fields: Fields): Fields {
  return Object.fromEntries(
    Object.entries(fields).map(([key, value]) => [key, SENSITIVE.test(key) ? "[redacted]" : value]),
  );
}

export function logEvent(level: "info" | "warn" | "error", event: string, fields: Fields = {}): void {
  const line = JSON.stringify({ time: new Date().toISOString(), level, event, ...redact(fields) });
  if (level === "error") console.error(line);
  else console.info(line);
}
