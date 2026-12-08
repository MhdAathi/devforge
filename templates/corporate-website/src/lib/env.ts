import "server-only";
import { z } from "zod";

const contactEmailSchema = z.email();

// Returns the contact recipient, or null when it is missing or not an email address.
// Callers log the variable NAME only, never its value.
export function getContactEmail(): string | null {
  const parsed = contactEmailSchema.safeParse(process.env.CONTACT_TO_EMAIL);
  return parsed.success ? parsed.data : null;
}
