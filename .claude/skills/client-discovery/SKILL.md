---
name: client-discovery
description: Turn a client's request into a testable project brief and requirements for a website or web app. Use when starting a new client project or when the user shares discovery-call notes, client emails, a questionnaire or an existing site, and whenever they ask for requirements, a PRD, user stories, acceptance criteria, project scope, or business and competitor research for a client, even if they only say a new client wants a site. Not for sitemaps or technical architecture (website-planning), visual design, code, or SEO audits.
---

# Client discovery

Stages 1–2 of the workflow in `CLAUDE.md`. Every later stage reads these files, so precision here prevents rework and fixed-price overruns later.

## Inputs
- The client's material: brief, call notes or transcript, emails, existing site URL, brand assets.
- The project folder `projects/<client>/`. Create `docs/plan/` if it is missing. Never open another client's folder.

## Outputs (in `projects/<client>/docs/plan/`)
| File | Built from |
|---|---|
| `brief.md` | `assets/brief-template.md` |
| `requirements.md` | `assets/requirements-template.md` |
| `research.md` | step 7 format |
| `stage-1-brief-and-requirements.pdf` | generated from the two files above, never edited by hand |

## Workflow
1. **Extract facts.** List what the client actually said. Keep their own words for goals, constraints and priorities.
2. **Find the gaps.** Compare the facts with `references/questionnaire.md`.
   - Ask only the 1–3 questions whose answers would change scope, cost or structure.
   - For everything else, write a labelled assumption and continue. Blocking on minor unknowns wastes the client's time; a visible assumption is cheap to correct.
3. **Classify the project.** Corporate, business, landing page, portfolio, web app, admin dashboard, or booking/management system. The type decides which template sections apply: user stories only for apps; booking adds availability, payments and notifications.
4. **Write `brief.md`.** Cover goals with a measurable success signal, audience, offer, brand and tone, content status, constraints (budget, deadline, compliance), integrations, and the competitors the client named.
5. **Write `requirements.md`.**
   - **Functional requirements:** IDs (`FR-01`…), one sentence each, testable by QA without asking anyone.
   - **Priority:** P0 means the site cannot launch without it, P1 is wanted in the same release, P2 can follow later. If P0 grows beyond a handful, ask the client what can wait, because an inflated P0 list hides the real launch scope.
   - **Non-functional requirements** carry a number or a named standard: performance targets from `coding-standards.md`, WCAG 2.2 AA, supported browsers and devices, languages, privacy (cookie consent, GDPR where relevant).
   - **Web apps:** user stories ("As a [role], I want [action] so that [benefit]") with Given/When/Then acceptance criteria.
   - **Websites:** acceptance criteria per page or feature.
   - **Always:** Out of scope, plus Open questions with who answers and by when.
6. **Separate facts from guesses.** Mark guesses `(assumption)`. Never invent client figures, testimonials, quotes or market data. Invented detail looks authoritative and misleads everyone downstream.
7. **Research (stage 2) → `research.md`.**
   - Competitor table: name, URL, positioning, strengths, weaknesses, what to adopt or avoid.
   - Then audience and market notes.
   - Cite a source you actually opened for every claim; label anything else an assumption.
   - Research needs web access. If the current agent has none, hand this step to the main session.
8. **Make the PDF.** When `brief.md` and `requirements.md` are final, the PostToolUse hook `plan-pdf.py` has already written `stage-1-brief-and-requirements.pdf` next to them, and it rebuilds it after every later edit of either file. Check the PDF exists. If the hook reported a missing tool (it needs pandoc and a Chromium-based browser), tell the user what to install, then run `python3 -I <hook folder>/plan-pdf.py docs/plan`. Never edit the PDF by hand.
9. **Hand off.** Report the files written, the assumptions to confirm and the open questions. Discovery output is a draft until the human approval at stage 6.

## Project type cheatsheet
| Type | Usually needs | Usually out of scope |
|---|---|---|
| Landing page | One conversion goal, form, analytics | CMS, accounts |
| Corporate / business | Services, about, contact, trust signals | Customer accounts |
| Portfolio | Case studies, filtering, contact | Payments |
| Web app / dashboard | Roles, auth, CRUD, audit needs | Native apps |
| Booking system | Availability rules, payments, reminders | Staff payroll |

## Quality checks
- [ ] Every FR has an ID and a priority, and QA could test it as written.
- [ ] Every NFR has a number or a named standard.
- [ ] Assumptions are labelled; nothing about the client is invented.
- [ ] Out of scope names the obvious adjacent requests (extra pages, languages, ongoing content, maintenance).
- [ ] Every claim in `research.md` has a source.
- [ ] Only this client's material was used.
- [ ] `stage-1-brief-and-requirements.pdf` exists and is newer than both `.md` files.

## Report (10 lines or fewer)
Files written · project type · P0 count · assumptions to confirm · open questions.
