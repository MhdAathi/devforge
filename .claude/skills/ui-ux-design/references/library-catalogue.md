# Frontend library catalogue

The vetted list of UI, animation, 3D, utility and test libraries for client projects. Read it before choosing a component source, a motion approach or any new package. Nothing here is preinstalled; each project adds only what its brief needs.

Checked 2026-12-01 against npm and the official sites. OGL, PixiJS, p5.js, Babylon.js and Anime.js were added 2026-12-03: versions and licences from npm, sizes measured as the minified gzip of a minimal import with esbuild (not in a Next project, so treat them as a floor and re-measure in the project). Sizes were measured in a scratch Next.js app (Next 16.4, React 19.3, Tailwind 4): the extra gzip first-load JavaScript of a route with a minimal client demo, over a baseline of 174.5 KB (React, Next and one client component).

## How to use it
- **Tiers.** P1: use when the need appears. P2: needs a reason from the brief. P3: copy one component at a time after review. Avoid: do not add.
- **One per job.** One component system, one motion engine, one icon set, one carousel, one vector-animation runtime and one graphics engine (Three.js, Babylon.js, PixiJS or OGL) per project.
- **Approval.** P2 and P3 additions need the user's approval (`design-standards.md`, `coding-standards.md`). Record every library in the project's `docs/plan/architecture.md` under "Libraries" with tier, reason, licence and version.
- **Platform first.** CSS transitions, `<dialog>`, `details`, scroll-snap and Server Actions often remove the need for a package.

## Pick by need
Start from the brief, find the row, take the first option that covers it. Tiers and approval rules above still apply. Every choice goes in `design-system.md` and `architecture.md`.

| Need in the brief | Options, in order |
|---|---|
| Buttons, forms, dialogs, menus, tabs, tables | shadcn/ui on Base UI, restyled with project tokens. Complex pickers or comboboxes: React Aria |
| Hover, focus, small reveals, page-load fade-in | CSS transitions and `@keyframes` |
| Presence, layout, gesture, shared-element animation | Motion with `LazyMotion` |
| Scroll storytelling, pinned sections, split-text headlines | GSAP + `@gsap/react` (not alongside Motion without a reason) |
| Smooth scroll on brand showcase sites | Lenis |
| Animated text, headline effects, backgrounds | React Bits, then Magic UI (copy one, review, restyle) |
| Bento grids, full-width sections, marquees, device mockups | Tailwind grid and CSS first. Magic UI or Aceternity for a specific effect |
| Designer-supplied motion graphics, icons, loaders | dotLottie |
| Interactive vector animation with states (hover, toggle, mascot) | Rive |
| 3D product or hero scene | Three.js + React Three Fiber (+ drei) |
| Custom shader or WebGL effect (gradient, distortion, particles) | OGL for a small standalone effect. Three.js `ShaderMaterial` when Three.js is already in the project. Hand-written GLSL only with a static fallback image and a pause offscreen |
| 2D canvas scene, interactive illustration, 2D game | PixiJS |
| Full 3D engine: physics, many models, game-like app | Babylon.js. Otherwise Three.js |
| Generative or creative-coding visual | OGL or Three.js first. p5.js only with approval (LGPL, large) |
| Timeline animation without React, SVG or DOM sequences | Anime.js, chosen instead of Motion and GSAP, never alongside |
| Carousel or slider | CSS scroll-snap, then Embla |
| Inspiration and ready blocks | 21st.dev (licence stated per component only), Dribbble and Mobbin as reference, never a dependency |
| SVG backgrounds and shapes | Haikei, exported into the repo |
| Dashboard charts and tables | Recharts, TanStack Table |
| Complex forms, shared client state, polling | React Hook Form, Zustand, TanStack Query |
| Toasts, icons | Sonner, Lucide (Tabler for gaps) |

## Components and primitives
| Library (site) | Use for | Tier | Licence | Size | Rule |
|---|---|---|---|---|---|
| shadcn/ui CLI 4.23 (ui.shadcn.com) | Accessible components copied into `src/components/ui/` | P1 | MIT | per component | Base UI is the default primitive layer since July 2026 (`-b base`; `radix` and `aria` also offered). See "shadcn in DevForge projects" |
| Base UI 1.9 (base-ui.com) | Primitives under shadcn | P1 via shadcn | MIT | +19.9 KB (dialog) | Package is `@base-ui/react` (the old `@base-ui-components/react` is renamed) |
| Radix UI 1.8 (radix-ui.com) | Primitives in projects already on Radix shadcn | P2 | MIT | +12.3 KB (dialog) | Do not mix with Base UI in one project |
| React Aria Components 1.22 (react-spectrum.adobe.com) | Complex accessible widgets: date picker, combobox, drag and drop | P2 | Apache-2.0 | +12.1 KB (button) | Also a shadcn base (`-b aria`). Choose one primitive layer |
| Magic UI (magicui.design) | Copy-in effects and sections | P3 | MIT (free); Pro is proprietary, no resale | per component | Review checklist below |
| React Bits (reactbits.dev) | Copy-in animated text and backgrounds | P3 | MIT + Commons Clause (free); Pro is per developer | per component | Review checklist below |
| Aceternity UI (ui.aceternity.com) | Copy-in effects | P3 | Read ui.aceternity.com/licence per use; Pro has its own licence | per component | Many items are the effects `generic-tells.md` warns about |
| 21st.dev (21st.dev) | Inspiration; shadcn-format registry | P3 | Varies per component, some "unknown" | per component | Use only components with a stated licence; some pull in GSAP |

## Motion, interaction and 3D
| Library (site) | Use for | Tier | Licence | Size | Rule |
|---|---|---|---|---|---|
| CSS transitions and `@keyframes` | Hover, focus, small reveals | P1 | | 0 | First choice for every motion |
| Motion 14 (motion.dev) | Layout, gesture and presence animation beyond CSS | P1 | MIT | +49.7 KB; +34.5 KB with `LazyMotion` + `m` | Import from `motion/react`; use `LazyMotion` with `domAnimation` |
| GSAP 3.15 + @gsap/react (gsap.com) | Timelines, scroll storytelling, SplitText | P2 | GSAP Standard "No Charge" licence (Webflow): free commercially, not open source, revocable; bars no-code tools that compete with Webflow | +26.7 KB | `useGSAP` for cleanup. Never alongside Motion without a reason |
| Lenis 1.3 (lenis.darkroom.engineering) | Smooth scroll on brand showcase sites | P2 | MIT | +6.3 KB | Overrides native scroll: off under `prefers-reduced-motion`, test keyboard and anchors |
| Embla Carousel 8.6 (embla-carousel.com) | Carousels | P2 | MIT | +6.9 KB | shadcn's Carousel uses it. Prefer CSS scroll-snap when no controls are needed |
| Three.js 0.187 + React Three Fiber 9.8 (+ drei 10.7) (threejs.org, r3f.docs.pmnd.rs) | 3D the brief asks for | P2 | MIT | +237 KB (+241 KB with drei) | `next/dynamic` with `ssr: false`, static fallback image, pause offscreen. R3F needs React `>=19 <19.4`: pin React |
| OGL 1.0 (github.com/oframe/ogl) | Small WebGL effects, shaders, backgrounds | P2 | Unlicense (public domain) | +12.6 KB (Renderer, Program, Mesh, Triangle; minimal-import estimate) | Last release Jan 2025: small and stable, but confirm it still fits before relying on it. `next/dynamic` with `ssr: false`, static fallback, pause offscreen. Three.js is the fallback |
| PixiJS 8.23 (pixijs.com) | 2D canvas and WebGL scenes, interactive illustrations | P2 | MIT | +154.6 KB (Application, Sprite; minimal-import estimate) | `next/dynamic` with `ssr: false`, static fallback, pause offscreen, text alternative for the canvas |
| Babylon.js `@babylonjs/core` 9.38 (babylonjs.com) | Full 3D engine for game-like or physics-heavy scenes | P2 | Apache-2.0 | at least +173.9 KB (Engine and Scene only; a real scene is far larger) | Import from sub-paths so it tree-shakes. One 3D engine per project: Three.js is the default. `ssr: false`, static fallback |
| p5.js 2.4 (p5js.org) | Generative and creative-coding visuals | P2, needs approval | LGPL-2.1 | +382.5 KB (default import; minimal-import estimate) | LGPL and a large bundle: record the licence in `architecture.md`, load only on the page that needs it, prefer OGL or Three.js |
| Anime.js 5.0 (animejs.com) | Timeline, SVG and DOM animation outside React | P2 | MIT | +14.2 KB (`animate`; minimal-import estimate) | Duplicates Motion and GSAP: choose it instead of both, never alongside. Off under `prefers-reduced-motion` |
| Rive 4.41 (rive.app) | Interactive vector animation with state machines | P2 | MIT runtime | +96.6 KB, plus WASM | Fetches WASM from jsDelivr/unpkg by default: self-host it or allow it in the CSP |
| dotLottie 0.22 (lottiefiles.com) | Designer-supplied Lottie animations | P2 | MIT | +13.2 KB, plus WASM | Same WASM-from-CDN rule as Rive. Prefer `.lottie` over `lottie-react` JSON |

## Utilities
| Library (site) | Use for | Tier | Licence | Size | Rule |
|---|---|---|---|---|---|
| Lucide React 1.84 (lucide.dev) | Default icon set | P1 | ISC | +1.4 KB (one icon) | Import each icon by name |
| Tabler Icons 3.54 (tabler.io/icons) | Icons Lucide lacks | P2 | MIT | +0.4 KB (one icon) | Never two icon sets for the same purpose |
| Sonner 2.0 (sonner.emilkowal.ski) | Toasts in web apps | P1 (web apps) | MIT | +9.1 KB | One `<Toaster />` in the root layout |
| Zod 4.6 (zod.dev) | Validation at every boundary | P1 | MIT | per project | Server side first; client bundle only when a client form needs it |
| React Hook Form 7.92 + resolvers 7.0 (react-hook-form.com) | Complex client forms (dynamic fields, wizards) | P2 | MIT | +41.8 KB with Zod | Simple forms use Server Actions, `useActionState` and Zod |
| Zustand 5.1 (zustand.docs.pmnd.rs) | Client state shared across distant components | P2 | MIT | +0.3 KB | URL state and props first |
| TanStack Query 5.108 (tanstack.com/query) | Client polling, optimistic mutations | P2 | MIT | +9.4 KB | Server Components fetch by default; rarely needed |
| TanStack Table 9.3 (tanstack.com/table) | Sortable, filterable data tables | P2 | MIT | +8.1 KB | **v9 API**: `useTable({ features, columns, data })` and `columnHelper.columns([...])`; v8 code (`useReactTable`) does not build |
| Recharts 3.11 (recharts.org) | Dashboard charts (shadcn charts) | P2 | MIT | +96.7 KB | `next/dynamic` below the fold; give each chart a text summary |

## Design resources and testing
| Resource | Use for | Tier | Licence | Rule |
|---|---|---|---|---|
| Google Fonts via `next/font/google` | Web fonts | P1 | mostly OFL | Self-hosted at build; limit weights and axes |
| Fontsource 5.3 (fontsource.org) | Fonts not on Google Fonts | P2 | per font (often OFL) | Load with `next/font/local` |
| Haikei (haikei.app) | Generating SVG backgrounds and shapes at design time | P2 | free; commercial and client use allowed; not for building a competing generator | Export SVG into the repo; it is never a dependency |
| Playwright 1.65 + @axe-core/playwright 4.14 | End-to-end, responsive, accessibility | P1 | Apache-2.0 / MPL-2.0 | See `responsive-testing` |
| Lighthouse 13.6 | Performance and SEO audits | P1 | Apache-2.0 | See `seo-optimization` |
| Vitest 5.1 + React Testing Library 16.3 | Unit tests for logic, schemas, complex components (web apps) | P2 | MIT | Optional layer; does not replace Playwright |

## Avoid
| Library | Why |
|---|---|
| Mantine 9, Chakra UI 3, Park UI | A second styling system (PostCSS and CSS modules, Emotion, Panda) beside Tailwind and our tokens. Mantine needs React `^19.2` and its reset clashes with Tailwind |
| Swiper 14 | Duplicates Embla and ships its own CSS |
| Iconify | Duplicates Lucide; fetches icon data from its API at runtime by default |
| Theatre.js 0.7 | No release since May 2024; the Studio package is AGPL-3.0 |
| Spline | No licence on npm and no published runtime terms found; heavy runtime. Use only if the client supplies a scene and accepts Spline's terms |
| `lottie-react` | Prefer dotLottie |

## shadcn in DevForge projects (tested on a scratch Next.js app)
- `shadcn init` rewrites `src/app/globals.css` with its own tokens, adds its own font (Geist) to `layout.tsx`, and adds `shadcn` itself as a runtime dependency. Run it only at project start, then restore the designer's tokens and fonts, and move `shadcn` to `devDependencies`.
- A project may already have `src/components/ui/button.tsx`. `shadcn add dialog` could overwrite it. Always run `shadcn add <name> --dry-run` first and never accept an overwrite of a project file without reading `--diff`.
- `cn` (class-name merging) is shadcn's own package (`shadcn-ui/cn`); `class-variance-authority` and `tw-animate-css` arrive with init.
- Restyle every added component with the project tokens. Unchanged shadcn defaults are a generic tell.

## Copy-in review checklist (P3)
1. Licence: free tier licence confirmed on the official page; record it in `architecture.md`.
2. Code: no external scripts, no analytics, no API keys; dependencies are on this list or approved.
3. Accessibility: keyboard, focus, contrast, and a reduced-motion version.
4. Performance: client code at the leaf, animates only `transform` and `opacity`, cleans up on unmount.
5. Design: passes the swap test and the tells list; restyled with the project tokens.
