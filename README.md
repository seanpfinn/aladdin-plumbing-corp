# Aladdin Plumbing Corp. — redesign proposal

[![Aladdin social preview: a Brooklyn brownstone in cross-section springs in, the headline "Your wish of quality is granted." rises, gold smoke from a genie lamp in the cellar travels from the boiler up the riser to every radiator, and the mobile tab bar rises last](og/og-preview.gif)](og/og-video.mp4)

<sub>Social preview video, 1200×630 at 60 fps. Click for the full-quality mp4.</sub>

**Live:** https://aladdin-plumbing-corp.vercel.app/

A single-file concept homepage for **aladdinplumbingcorp.com**, the website of Aladdin Plumbing Corp., a family-owned plumbing, heating and cooling company in Park Slope, Brooklyn, founded in 1976 by Gerald “Jerry” Gitli and run by his sons Randy and Erik ((718) 783-4621). Replaces the current WordPress/Divi site.

## Concept

**Your wish of quality is granted.** That's the line on Aladdin's own logo card, and the company already sells "One Wish", "Two Wishes" and "Three Wishes" plans. The site makes the wish literal, inside the building Aladdin knows best: a Brooklyn brownstone.

- **Hero:** a brownstone in cross-section (cellar, garden kitchen, parlor, bath floor, bedroom, roof) with real copper pipe runs. The genie lamp sits in the cellar next to the boiler. Pick a wish (No heat · A leak or clog · No hot water · Renovating · Cooling · Building checks) and gold smoke leaves the lamp's spout and travels the actual route: boiler → riser → every radiator for heat; water main → tub and kitchen sink for a leak (the drips stop); roof condenser → ceiling vents for cooling; gas meter → boiler with an inspection tag for Local Law 152. On load it plays the heat wish.
- **Services** are the same six wishes as tabs, each listing the real services from the live residential/commercial pages and naming who you'll likely meet (Randy for steam, David Holder for boilers, Munchin for renovations, Jerry Nesmith for troubleshooting, Lydia for filings).
- **Wish plans** keep the client's naming: one, two or three gold smoke wisps over each card, with the real features and prices from each plan page.
- **The family**: a copper-pipe timeline from 1955 to today, a respectful memorial card for Jerry Gitli (1933–2026, as on the live homepage), and the long-tenured crew.

**Page order:** hero (wish map) → proof band → services tabs → our work (their photos) → This Old House → wish plans → family & crew → reviews → FAQ → contact & request form → footer.

**Carried over from the live brand:** the gold genie lamp and the drop / heat / snowflake icons from the logo (redrawn as vectors), the brand teal `#12876F` (sampled from the live site's computed styles; `#0F7A64`/`#0D6B58` for text and buttons) and lamp gold `#E09900`, Poppins (display) and Open Sans (body) from the live site, and the phrases "Your wish of quality is granted", "brownstone specialists" and the Wishes plan names.

**Type:** Poppins 600/700/800, Open Sans 400/600/700, Newsreader italic 500/600 for the accent words (granted., here., frame.).

## Audit summary (live site, December 2026)

1. **The years in business contradict each other on every page.** Homepage meta: "over 75 years". Footer: "over 45 years". History meta: "over 35 years". History title: "Since 1955". About and services: "since 1976". The Brownstoner release says "more than 35 years". → One fact, computed from 1976 in this build (Jerry's career started in 1955; that's in the timeline, not the headline).
2. **The reviews page is hidden from Google.** `/testimonials-reviews/` has `meta robots: noindex` and the title "Archives - Aladdin Plumbing Corp.". The newest testimonial is from 2013. → Index it, retitle it, and pull fresh Google / Housecall Pro reviews.
3. **The site still reads like 2020.** "Zero contact COVID service calls", "full PPE" and a COVID GIF appear on the homepage and both service pages; © 2021 in the footer. → Removed; copyright computed.
4. **The "(718) ALADDIN" vanity number is a different line.** ALADDIN dials 718-252-3346, but the footer shows it under (718) 783-4621 as if they were the same; the contact page lists three numbers. → All three shown separately here with correct `tel:` links. **Confirm all three ring the office.**
5. **Hours conflict.** Footer: Mon–Fri 8–4:30, Sat/Sun "As Per schedule". Contact page: Monday–Saturday 8–5, Sunday by appointment. Online booking: Mon–Fri 8:30–4. → This build uses the footer hours plus "Sunday by appointment"; **confirm**.
6. **No street address anywhere**, only an embedded map. Local search and structured data need it. → **Add the Park Slope address** (left out of this build).
7. **Plan pages, residential services and other key pages have no meta description**; the homepage has two H1s; the Instagram icon links to `#` in the header and footer.
8. **Expired credentials on display.** The lead-safe certificate image is named "Expires-2025" and the NJ backflow certificate "Expires-2023". → Left out of this build; **re-upload current certificates**.
9. **Typos in trust copy:** "Locknivar partner" (Lochinvar), "Member NYMPC" (NYCMPC), "Ownder" in team photo alt text, "ploblems" in the hero video filename.
10. **Forms:** the appointment, contact and plan forms ask for state from a 59-item list (including Armed Forces Pacific) for a Brooklyn plumber; the plan application collects payment in a 3-step form under a wall of terms. The newsletter "Submit" is a `#` link.
11. **Accessibility:** the viewport blocks zoom (`maximum-scale=1, user-scalable=0`); most logos and badges have empty alt text; a full-screen orange popup covers the header on load. → axe-core: **0 violations** (WCAG 2.2 AA + best practice) at 1440 and 390px in this build.
12. **Stock hero video** (a model in a plaid shirt), while the site has excellent real job photos buried on inner pages. → The real photos lead the "Our work" section here.
13. **Hygiene (raise privately, not in writing):** team page links point to the `aladdinplumdev.wpengine.com` staging site; the "virtual estimate" link goes to Housecall Pro's marketing page instead of Aladdin's booking.

## What's in the redesign

- Labeled utility `aside`, sticky header with a working mobile menu (`aria-expanded`, focus to first link, Escape returns focus).
- Hero wish map: one deterministic `renderWish(svg, wish, progress)` shared with the OG video; chips use `aria-pressed`; the caption is `aria-live` and reserves the tallest wish's height.
- Services tabs: `role=tablist`, arrow/Home/End, `aria-selected`, `hidden` panels, `aria-orientation` switching to horizontal on phones; panel area reserves the tallest panel's height.
- Reviews carousel with Pause/Play (`aria-pressed`), hover/focus pause, `aria-live` off while playing; slides stacked in one grid cell.
- FAQ (7 `<details>`, mirrored exactly in `FAQPage` JSON-LD), request form (demo handler), hours table that highlights today in New York time.
- Mobile tab bar (≤980px): lamp · Services · Plans · Call (sheet with all three numbers) · **Book a visit** pill ("Book" under 430px). Scroll-spy selected states; rises after the heat wish plays; visible through the footer.

## Spacing & performance

- Spacing tokens 8/12/16/24/32/48/64, fluid section padding `clamp(64px,9vw,112px)`; type tokens `--lh-body:1.65`, `--track-label:.12em`.
- One `backdrop-filter` (header), one rAF-throttled scroll handler, no blend modes, pre-tinted grain, only the font weights used.
- Load sequence: header → headline lines rise from padded masks → lede, chips → house springs in → wish smoke travels → tab bar rises. Reduced motion shows the finished state.
- Verified at 1440, 390 and 360px: no horizontal overflow, no console errors, one tab-bar item selected per mapped section and none at the hero.

## Notes before launch

- **Logo:** the lamp and icons are redrawn vectors based on the live logo; the wordmark is set in Poppins. Swap in the master vector if Aladdin has one.
- **Photos** are hotlinked from the current WordPress uploads with rewritten alt text. Move them to the new host at launch.
- **No invented claims.** Prices, plan features, years, licenses and staff tenures are from the live site. Items to confirm: address, hours, the three phone lines, current lead-safe and backflow certificates, Lochinvar VIP status.
- **Request form** is a demo (no backend). Wire it to email or Housecall Pro.

## Files

`index.html` (built) · `src/` (template, house SVG, wish engine, build script, OG composition) · `logo.svg`, `favicon.svg`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `site.webmanifest` · `og/og-video.mp4`, `og/og-image.jpg`, `og/og-preview.gif`, `og/og-video.html`

## Social preview & metadata

`og:url`, canonical, `og:image`, `og:video` and JSON-LD point at **https://aladdin-plumbing-corp.vercel.app/** so link previews show the video. At launch, find-and-replace `https://aladdin-plumbing-corp.vercel.app` with `https://www.aladdinplumbingcorp.com` (or rebuild with `python3 src/build.py https://www.aladdinplumbingcorp.com`) and re-scrape in the Facebook Sharing Debugger.
