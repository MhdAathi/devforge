import "server-only";
import type { ContactInput } from "@/lib/contact-schema";
import { getContactEmail } from "@/lib/env";

type DeliveryResult = { ok: true } | { ok: false };

// Delivery is deliberately NOT implemented: the template does not choose an email
// provider for the client. Wire one in here (for example Resend or Postmark), read
// its API key from a server-only environment variable, and return { ok: true }
// only when the provider accepts the message. Never log the message or the sender.
export async function sendContactMessage(input: ContactInput): Promise<DeliveryResult> {
  void input;
  if (process.env.NODE_ENV !== "production") {
    console.info("[contact] message accepted in development; not delivered (no provider configured)");
    return { ok: true };
  }
  // Fail clearly and early when the recipient is not configured: the visitor sees an error and keeps their input.
  if (!getContactEmail()) {
    console.error("[contact] CONTACT_TO_EMAIL is missing or invalid");
    return { ok: false };
  }
  return { ok: false };
}
