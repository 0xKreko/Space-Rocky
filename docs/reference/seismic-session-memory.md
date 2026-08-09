# Seismic Project — Session Memory & Handoff (backup)

Full state of the Seismic web project so a new chat can continue seamlessly. Folder: `Web for Seismic`.

## What this project is
A community-built web project promoting **Seismic** (a privacy-first, EVM-compatible Layer 1 blockchain; mission "Encrypt all chains"; uses TEEs not ZK; raised ~$17M across two a16z-led rounds; founder Lyron Co Ting Keh). Built by **Kreko (@0xKreko)** — credit must stay. Dark plum, premium aesthetic. Two pages:

1. **`index.html`** — marketing page. Hero = WebGL (Three.js) faceted stone with a **click-and-hold "encrypt"** interaction → shockwave → reveals `SeismicHero.mp4`. Then how-it-works (3 explainer videos), facts, Kreko credit.
2. **`seismic-explained.html`** — the main **dApp / educational workshop** (most work lives here). Crisp gem hero with cursor light/tilt; sections: problem → what → how (3 Remotion clips) → tech → use cases → backers → team → glossary; then a **Seismic 101 certification flow**.

## Design tokens (CSS `:root` in each file)
plum `#825A6D`, plum-l `#9e8b92`, plum-d `#5a3d49`, bg `#070405`, text `#ECECEC`, dim `#A4A3A1`, card-b `rgba(158,139,146,.18)`. Fonts: Spectral (serif headings), Inter (UI), JetBrains Mono (code), EB Garamond (certificate recipient text).

## The certification flow (in `seismic-explained.html`)
Full-screen overlay: **quiz → Discord claim → certificate**.

- **Entry:** nav "Get certified" button + a "Get Seismic 101 certified" card (#certify) with eye-catching effects (aurora glow + rotating shine border + breathing glow + cursor spotlight + button sheen; all respect `prefers-reduced-motion`). Single big CTA "Take the exam".
- **Quiz:** `POOL` = 20 questions (`{m,q,o,a,why}`), pulls 8 at random (`QUIZ_DRAW=8`), shuffles options, pass = `QUIZ_PASS=7` (≥7/8). Exam mode (wrong answers count). Questions were just rewritten to remove answer "tells" (no explanatory parentheticals in the correct option; plausible same-domain distractors; explanations live in `why` feedback).
- **Discord OAuth (reused from `Kreko-seismic_cards.html`):** implicit flow. Current config:
  - `CLIENT_ID = '1514362882589200395'` (app "Kreko's Seismic")
  - `GUILD_ID = '1343751435711414362'`
  - `SCOPES = 'identify guilds.members.read'`, `REDIRECT_URI = location.origin + location.pathname`
  - `DISCORD_INVITE = 'https://discord.gg/7NrTZKqPxE'`
  - `MAG_ROLE_IDS`: Mag 1 `1346572377470795966`, Mag 2 `1346572773656367114`, Mag 3 `1346572989654765691`, Mag 4 `1346583232220500051`, Mag 5 `1346583465704951879`, Mag 6 `1346583601025781760`, Mag 7 `1346583708018278481`, Mag 8 `1346583804630011914`, Mag 9 `1346583929473335429`.
  - Eligibility = **any** Seismic server member (no minimum tier); highest Magnitude role is shown.
- **Certificate:** Kreko's ornate art at `assets/img/cert-frame.png` (1549×993, white margin trimmed). Four live fields overlaid as %-positioned text via `CERT_POS` (tweakable constants):
  - recipient x50.0 y51.4 size4.0 maxW46 · date x51.5 y67.9 size2.4 maxW26 · magnitude x30.2 y75.7 size2.1 maxW15 · score x69.7 y75.6 size2.5 maxW14
  - Fields: recipient (Discord nick, italic), date, magnitude (tier color), score (`X / 8`). Ink `#1a1208`.
  - Magnitude tier colors (`MAG_META.color`) — darkened for cream legibility ONLY on Mag I `#615157`, IV `#3D5B00`, V `#23611C`; the rest keep originals (III `#3BEB3B` and VI `#F5C400` are low-contrast on cream but left per Kreko's choice).
  - Actions: **Download** (html2canvas), **Copy** (html2canvas → clipboard ClipboardItem), **Share on X** (`#SeismicCertified`, tags @SeismicSys, credits @0xKreko).

## Nav / footer
- Nav: official gem `assets/img/seismic-logo-transparent.png` + "Seismic" wordmark; links What/How/Tech/Backers/Team/Glossary; "Get certified" (→#certify) + "Read the docs" buttons.
- Removed the old "Curious? Go deeper" (#start) section; the accuracy disclaimer was moved into the footer (keep it). Footer credits Kreko.

## Assets (`assets/`)
img: `cert-frame.png` (ornate, trimmed), `cert-frame-withmargin-backup.png`, `cert-frame-placeholder-backup.png`, `seismic-logo-transparent.png`, `mark.svg`, `wordmark-light.svg`, `stone-render.png`, posters (`tee/state/mem/hero-poster.png`).
video: `SeismicHero.mp4`, `SeismicHeroVertical.mp4` (9:16), `ExplainerTEE/State/Memory.mp4`.
Also: `remotion/` (Remotion source for the videos), `brandkit/`, `Kreko-seismic_cards.html` (OAuth reference), several `.md` docs (handoff, design-system-prompt, quiz pool, cert prompt, site guide), `_refframes/` (preview images — safe to delete).

## Local testing (important)
- Serve over **http**, not `file://`: in the folder run `python -m http.server 8000`, open `http://localhost:8000/seismic-explained.html`.
- Discord OAuth redirect `http://localhost:8000/seismic-explained.html` is registered in the portal (OAuth2 → Redirects). Must match the URL/port exactly. Hard-refresh (Ctrl+Shift+R) after edits to beat browser cache.

## Open / pending
- **Raffle (designed, NOT built):** one-time, 14-day window, 1 winner — a custom Kreko banner. Entry = share your certificate on X with #SeismicCertified. Show a gold raffle strip on the pass/claim screen with a countdown; announce winner on X. (Sketches approved.)
- Confirm certificate field alignment **in-browser** (page uses EB Garamond; earlier checks used a proxy serif — centers hold, small width shifts possible).
- Optional: darken Mag III/VI for cream legibility; optionally show magnitude as numeral only.
- Optional: split the page into gated modules so the exam CTA only unlocks after reading.
- Deploy: register the production redirect URI in Discord; client-side OAuth is fine for now (a backend would make the cert tamper-proof later).
- Verify funding/team/investor facts against official Seismic channels before public launch.

## Verify-facts disclaimer
All Seismic facts (funding, team, investors, tech) reflect public reporting ~mid-2026 and may change.
