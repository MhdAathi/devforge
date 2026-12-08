# [Client] — Sitemap and structure

**Site type:** [corporate website | web application | other] · **Status:** Draft, awaiting stage 6 approval

## Route table
| Path | Purpose | Covers | Rendering | Auth | Data | SEO type | Scope |
|---|---|---|---|---|---|---|---|
| `/` | [Value proposition, main CTA] | FR-01 | static | public | — | WebSite / Organization | MVP |
| `/services/[slug]` | [Service detail] | FR-02 | ISR 1 day | public | CMS / DB | Service | MVP |
| `/dashboard` | [Signed-in overview] | FR-07 | dynamic | role: client | Supabase | noindex | MVP |

Rendering: static · ISR [interval] · dynamic [reason]. Auth: public · signed-in · role: [name].

## App Router layout
```
src/app/
├── (marketing)/   public pages, shared marketing layout
├── (auth)/        login, signup, reset
└── (app)/         signed-in area, shared app layout
```

## Navigation
- **Primary (≤7):** [Home, Services, About, Contact]
- **Footer:** [Privacy, Terms, Cookies, Contact details]
- **Utility:** [Login, Book now]
- **Mobile:** [e.g. menu button with persistent "Book now" CTA]

## User journeys
### [Goal, e.g. Book a first appointment]
Entry: [search → `/services/physio`, Instagram → `/`]
Steps: `/services/[slug]` → `/book` → `/book/confirm`
Conversion: [booking created, deposit paid] · Friction: [deposit step, account creation]

## Later (not in MVP)
- [Route or feature] — [why it waits]
