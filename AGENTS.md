# AGENTS.md

Guidance for AI coding agents working on this repo. See `README.md` for structure, local run and deploy.

## Working rules

- **Edit locally, then stop.** Commit and push only when the owner says "push". Every push to `main` goes live.
- **Git identity:** commits and pushes must use the personal account, `kushalgangan <kushal.gangan@gmail.com>`.
  The repo-local git config sets this, including `core.sshCommand` pointing at `~/.ssh/id_ed25519_personal_github`.
  The machine's default SSH key belongs to a different (work) account, so don't remove that setting.
- **No AI attribution** in commits, PRs or files (no `Co-Authored-By: Claude`, no "Generated with" lines).
- **Keep it plain HTML/CSS.** No frameworks, build tools or dependencies. Header and footer are duplicated in every
  page, so update every HTML file (`index.html`, `services/`, `about/`, `contact/`, `thank-you/`, `privacy/`, `blog/` and each post).
- Use root-absolute links and asset paths (`/style.css`, `/contact/`).
- **Clean URLs:** every page is a folder with an `index.html` (`/services/`, `/about/`, `/contact/`), never `name.html`, so the address bar shows `jarvix.in/services/`. Link to `/services/#anchor`, not `/services.html#anchor`. Don't add root `about.html` or `services.html` stubs: GitHub Pages serves them for `/about` and `/services` (a noindex page instead of the real one). `404.html` forwards the old `.html` links.
- Run `python3 check.py` before reporting a change as done; it must print `OK`. Fonts are self-hosted (`assets/fonts/`), so don't add Google Fonts or other third-party requests (the privacy policy says there are none).
- Before reporting a change as done, serve locally (`python3 -m http.server`) and check the pages load. Screenshot
  with headless Chrome when the layout changes.

## Content rules

- **Brand:** "Jarvix" in copy. "Jarvix Technology Solutions Private Limited" for the legal entity (footer, privacy, office).
  Domain `jarvix.in`, email `contact@jarvix.in`, office "Wing C1, 7th Floor, Sancheti Belcastel, Lonkar Nagar, Keshav Nagar, Mundhva AV, Pune City, Pune - 411036, Maharashtra, India".
  Show the location only in the address blocks (footer, contact page, privacy contact). Don't write "based in Pune" in body copy or meta descriptions.
- **Positioning:** a cloud-native engineering consultancy covering the full range below. Don't let the hero or intro
  read as Kubernetes-only or AI-only.
- **Canonical service names.** Use these exact names everywhere: cards, headings, footer, meta descriptions, contact list.
  1. Platform Engineering
  2. DevOps & CI/CD
  3. Cloud Migration & Optimisation (multi-cloud, hybrid, on-prem to cloud, FinOps)
  4. Site Reliability Engineering (SRE)
  5. Observability
  6. DevSecOps & Cloud Security (secure pipelines, secrets, identity and access, cluster and cloud hardening, policy as code; name no compliance standards or certifications)
  7. AI Platforms & Agents (includes agentic AI for incident analysis)
  8. MLOps
  9. Engineering Maturity Assessment (Jarvix's own five-level scale where level 5 is engineering with AI; levels are numbered, not named. Never call it a CMMI appraisal: CMMI is an ISACA trademark and formal appraisals need authorised appraisers. Do not reuse Caizin's level names, domain names or AI-lens names.)
  The services are shown in three groups, in this order: **Build & deliver** (1 to 3), **Run & secure** (4 to 6), **AI & advisory** (7 to 9). On the home page each group is a column of three compact cards; on `/services/` the same groups sit under a jump menu. To add a tenth or later service, put it in the group it fits (each group can hold four cards before it gets crowded), give it an anchor, and update the home cards, the Services page and its jump menu, the numbering, the meta descriptions and JSON-LD `knowsAbout`, the contact "We can help with" list, this list and the README. Don't add a service the owner hasn't confirmed they deliver.
- **No invented proof.** No fake case studies, client logos, testimonials, metrics, certifications or partner badges.
  Add them only when the owner supplies real ones.
- Avoid claims that can't be backed up yet: 24x7 on-call, named compliance standards, "before customers notice".
- **Spelling:** British/Indian English (optimisation, organisation, prioritised). Professional tone, no slang.
- **Reply time:** "within 1 business day". This is the owner's deliberate choice; don't change it without asking.
- **Main button:** "Book a consultation".
- **Tagline:** "Engineering at the intersection of cloud and AI" (a nod to the X in the logo). It appears under the
  footer logo on every page.

## Assessment page and engagement models

- `/assessment/` holds the detail of the Engineering Maturity Assessment; the home page and the Services block summarise it and link there. No price or duration until the owner gives them.
- Engagement models live on `/services/#engagements`, not on About.
- The example engagements on Services are illustrative: keep the "not client case studies" line, with no timelines or results.

## Blog

- Posts live in `blog/<slug>/index.html`; follow "Adding a blog post" in README.md and keep `blog/index.html`, the home page "Latest from the blog" section, `sitemap.xml`, `feed.xml` and `llms.txt` in sync. When a post's content is corrected, set `dateModified`, the visible "Updated" date and the sitemap `<lastmod>`.
- Byline: Kushal Gangan with photo and LinkedIn link (`.author` in each post, `Person` in the JSON-LD). The first eight posts were deliberately back-dated (1 Sep to 26 Nov 2026) at the owner's request.
- Each post has a "Tools covered" row and at least one diagram. Diagrams are inline SVG in site colours (see "Theme" for the dark-mode palette rules) (min-width 620px, scrolling sideways on small screens).
- Tool logos live in `assets/logos/`. CNCF project logos come from the official github.com/cncf/artwork repo. Other brands come from Simple Icons, coloured with the official brand colour. Use logos only in diagrams and tool rows, not scattered through text. Scan new SVGs for scripts or external links before adding them.
- Write genuinely useful, specific, practical content: no filler, no invented client stories or statistics, no long dashes.
- Every post ends with a call-to-action linking to the matching `/services/#<anchor>` and `/contact/`.

## SEO and discoverability

Titles, descriptions and structured data were reviewed on 9 Dec 2026. Keep to these rules when adding or editing any page.

- **Title tag:** 60 characters or fewer, keyword first, ending ` | Jarvix`. `<title>` and `og:title` must match. Blog posts use a shortened title (the H1 can stay long). Home: "Jarvix | Cloud-Native Engineering and AI Consultancy".
- **Meta description:** 160 characters or fewer, plain and factual, set in `description` and `og:description` together. No location, no unbacked claims, canonical service names only.
- **Structured data (JSON-LD, one `<script type="application/ld+json">` before the favicon link):** Home `ProfessionalService`; Services a `Service` per service; About `AboutPage` plus a `Person` for each founder (`sameAs` only where the person has a public profile on the page); Contact `ContactPage`; Blog index `Blog`; each post `BlogPosting`, `BreadcrumbList` and `Organization`. Keep it valid JSON, and keep it in step with what the page says. When a service is added or renamed, update the Services `Service` list and the home `knowsAbout`/description too.
- **`sitemap.xml`:** every public page, with `<lastmod>` on blog pages. `robots.txt` allows all and points to the sitemap.
- **`llms.txt`** (site root, plain Markdown for AI tools): company summary, main pages, the nine services with anchors, and every blog post with one line. Update it whenever a service or post is added or renamed. No claims beyond the site.
- **Verification files stay in the repo root permanently:** `googleea39a26b117cda4b.html` (Google Search Console) and `BingSiteAuth.xml` (Bing Webmaster Tools). Never delete or rename them. `check.py` skips the Google file.
- **Search Console and Bing:** both are verified. Submit `sitemap.xml` in each; "Couldn't fetch" right after a first submission is normal and clears within days.
- **Still to do for search:** blog posts on the maturity assessment and on DevSecOps, so those two services have supporting content; a post about every fortnight; a per-post `og:image`; the owner's off-site work (Google Business Profile, LinkedIn company page, directory listings), which no file can replace.

## Theme: every page and component must work in light and dark

The site has a light and a dark theme with a sun/moon switch in the header. Anything new (page, section, component, diagram) must look right in **both**, and you must check both before reporting done.

- `/theme.js` sets `data-theme="dark|light"` on `<html>` (default dark, saved in `localStorage` as `jarvix-theme`) and adds the switch button to the header. Every HTML page must load it with `<script src="/theme.js"></script>` in `<head>`; `check.py` fails if one doesn't.
- Colours come from CSS variables in the "theme: light and dark" block at the end of `style.css` (`--bg`, `--panel`, `--edge`, `--ink`, `--muted`, `--head`, `--link`, `--soft`, `--btn-bg`, `--btn-text`, plus `--hbg`, `--hink`, `--hact`, `--hline` for the header). Use them. Don't hard-code navy text or white backgrounds in new CSS or inline styles; they vanish or glare in the other theme.
- **No red text, red buttons or red list markers.** Red survives only in the logo's X. Buttons use `--btn-bg` (the same colour for "Contact us" and "Book a consultation"); links and accents use `--link`.
- **Logo:** `assets/logo.png` has a white background and dark lettering. Dark mode recolours it with a CSS filter (`--logo`, `--blend` on `header img, footer img`). If you ever get a proper transparent or white-text logo, swap it in and drop the filter.
- **Blog diagrams (the lesson that cost a round of rework):** diagrams are inline SVG with colours hard-coded as `fill="..."` and `stroke="..."` attributes, so they stayed white in dark mode while the page went dark. `style.css` now remaps the palette in dark mode with attribute selectors (`:root[data-theme=dark] .diagram [fill="#0b2a45" i]` and so on). So:
  - Draw new diagrams using only these colours, and only as `fill`/`stroke` attributes (not `style="..."` or `<style>`, which the remap can't override): navy `#0b2a45`, muted `#6b7c8f`, borders `#cfdbe5` and `#e4eaf0`, white `#fff`/`#ffffff`, soft `#f5f9fc`, cyan tint `#eaf6fc`, cyan `#29abe2`, green `#1f8a4c` with tints `#e9f7ef` and `#a7d9bb`, red `#c8102e` with tints `#fdecef` and `#f0b6c0` (red is allowed inside a diagram to mean "bad").
  - A new colour needs a matching dark rule at the end of `style.css`, or it will look wrong in dark mode.
  - Tool logos in `assets/logos/` that are dark (GitHub `#181717`, Slack, Helm) get a CSS filter in dark mode. Check any new dark brand logo and add a rule if it disappears.
- **Mobile (the lesson from 9 Dec 2026):** test every page at phone width in both themes, and with the hamburger menu open. The mobile menu panel, the hamburger icon and the `/services/` jump menu were all stuck on light colours in dark mode because a bare `nav` rule leaked onto every `<nav>`. So: scope menu rules to `header nav`, use theme variables (`--hbg`, `--hink`) for the panel and icon, and never hard-code `#fff` or navy. The theme switch also closes the menu (`theme.js`). `color-scheme` is set per theme so browser controls follow it. Scan computed colours on all pages in both themes and with the menu open, not only the home page.
- **How to check:** serve locally, open the page, press the switch, and look at both modes (headless Chrome shows dark by default; to capture light, drive Chrome over the DevTools protocol and set `document.documentElement.dataset.theme='light'`). To catch strays, read computed colours: no reddish `color`/`background`/`border` outside the logo, and no near-white `fill` left in a diagram in dark mode (arrowheads are meant to be light).

## Careers pages

- Structure: `/careers/` is a vertical list of open jobs (one row each, linking to its job page). Each job has its own child page, `/careers/<role-slug>/` (`senior-devops-engineer`, `lead-devops-engineer`, `principal-devops-engineer`), holding the job description and the apply button. To add a job: a new folder, a row on `/careers/`, a sitemap entry and a line in `llms.txt`.
- Three DevOps roles are open: Senior (4 to 6 years), Lead (6 to 9) and Principal (10 to 15). Applications go to `careers@jarvix.in` through `mailto:` links (subject "Application: <role>"); there is no form and no applicant tracking.
- The roles are progressive and client-facing. Senior owns a workstream, Lead owns an engagement and its architecture, Principal sets direction across engagements and the practice. Python or Go (either) is required. Each job description names the technology: AWS, Azure, Google Cloud, Kubernetes, GitHub Actions, GitLab CI, Jenkins, GitOps, Terraform and OpenTofu, observability, security, AI and MLOps, and networking.
- Keep these pages minimal. The owner rejected a comparison table, "how we work" cards, a technology grid and role summary boxes as over-content; the jobs are a vertical list, not boxes. Show the progression through the job descriptions themselves.
- Job location is Pune, Maharashtra, India, shown on each job and its page. This is the one place besides the address blocks where the location may appear in body copy, because a job needs one. Keep it out of meta descriptions. The working model (on-site, hybrid, remote) has not been given, so don't state one.
- Don't invent salary, perks, headcount, interview steps or reply times. Add them only when the owner supplies them. Add `JobPosting` JSON-LD only once the owner gives location, posting date and employment details; wrong markup is worse than none.
- "Careers" sits in the header menu (between Blog and Contact us) and in the footer "Company" column on every page. Careers pages mark it `aria-current`.

## About page and team photos

- Leadership cards: Kushal Gangan, Founder (LinkedIn logo link beside the name); Hardik Boob, Co-founder (no link, at the owner's request). No bios, only name and title. No CEO or COO titles: the owner has not formally decided positions yet, so add them only when asked. Don't invent duties or history for either person.
- Photos live in `assets/team/Kushal.jpg` and `assets/team/Hardik.jpg` (exact capitals, GitHub Pages is case-sensitive), square and about 400 px. If a file is missing the card shows initials; `check.py` allows missing files under `assets/team/`.
- The LinkedIn mark is `assets/logos/linkedin.svg` (Simple Icons, brand blue `#0A66C2`).

## Booking a call (Calendly)

- The Contact page has a "Talk to us" card with one "Book a consultation" button (the site's main button wording) that opens `https://calendly.com/kushalgangan-jarvix/30min`, a single Calendly event. It offers 15 minutes only (checked 30 Dec 2026), so the page says 15; if the owner adds 30 minutes in Calendly, change the text back. The owner prefers one button with durations chosen in the calendar, not two site buttons, and does not want a note about lazy loading on the page. The Calendly account is on the free plan, signed in with their personal Google Calendar.
- Calendly's script and stylesheet are loaded **only when a visitor clicks a button** (a pop-up opens). No third-party request happens on page load, which keeps the "no third-party requests" rule true until the visitor chooses to book. Without JS, or if Calendly is blocked, the links open the booking page in a new tab.
- The privacy policy discloses Calendly. Keep that sentence if the booking buttons stay; if Calendly is removed, remove the sentence too. Never put a token or API key in the repo; only public booking links belong here.

## Contact form

Web3Forms with a public access key, which is safe in client HTML. The free plan only redirects to same-domain URLs,
so the inline script submits with `fetch()` and redirects to `/thank-you/` itself. The script deletes the `redirect`
field from the JSON body, because sending it makes the API answer with a redirect instead of JSON.

## Open items

Waiting on the owner (as of 2026-12-09):

- Hardik Boob's LinkedIn is deliberately not shown on the About page; add it only if the owner asks.
- Company CIN, for the footer. Indian companies may need to show it on their website; the owner is confirming with their CA.
- A real Web3Forms test submission on the live site.

## Parked ideas

### Auto-scrolling services row on the home page (tried 4 Dec 2026, discarded by the owner, may return)

Built as a prototype and not shipped. If it comes back, this is what worked:

- **Behaviour the owner asked for:** slow right-to-left auto-scroll; pause while the mouse is over the row; swipe on touch; click-and-drag with the mouse; previous, pause/play and next buttons; start paused when the visitor prefers reduced motion. Only the services section got it. Other sections have 3 or 4 cards that already fit on screen.
- **Markup:** replace the services `<div class="grid four">` with `<div class="carousel" role="region" aria-roledescription="carousel" aria-label="Services"><div class="track" tabindex="0">...cards...</div></div>`, and put it outside the section's `.wrap` so the row runs edge to edge.
- **CSS:** `.track { display:flex; gap:24px; overflow-x:auto; scrollbar-width:none; padding:8px var(--edge) 40px; margin-bottom:-24px }`, cards `flex:0 0 280px`, and `--edge` set to the `.wrap` side padding so the first card lines up with the heading. Hide the scrollbar with `::-webkit-scrollbar`.
- **JS (plain file, no libraries):** clone the cards twice (a set before and a set after, `aria-hidden`, links `tabindex=-1`) and start at `scrollLeft = one set width`. On every scroll event, if `scrollLeft >= 2 sets` subtract one set, if `< 1 set` add one set. That gives a seamless loop. Add the buttons from JS so the page still works without it.
- **Auto-scroll:** a `requestAnimationFrame` loop at about 40 px per second. Keep the exact position in a variable, because browsers round `scrollLeft` to whole pixels and the row then runs about 50% too fast. Re-read `scrollLeft` only when the user or the loop wrap moved it.
- **Pausing:** pause on `pointerenter`/`pointerleave` (mouse only), on keyboard focus only (`e.target.matches(':focus-visible')`; a mouse click on the row also focuses it and would pause it forever), while dragging, for 2 seconds after a touch, when the row is off screen (`IntersectionObserver`), and when the visitor pressed pause.
- **Dragging:** pointer events with `setPointerCapture`; ignore the click that follows a drag of more than 5px so a drag does not open a card link.
- **Testing:** headless Chrome screenshots cannot show motion. Drive Chrome over the DevTools protocol (`--remote-debugging-port`, Node 22+ has a built-in `WebSocket`) and read `scrollLeft` over time, send mouse events, and emulate `prefers-reduced-motion`.
- **Local preview gotcha:** `python3 -m http.server` lets browsers cache `style.css`, so a new row can look unstyled. Serve with a `Cache-Control: no-store` header while testing.
- **Look:** a row boxed inside the page margins cuts cards in half mid-text, which looked broken. Run it edge to edge.
- **Open question:** on a 16-inch laptop at 100% the first screen shows the hero and only the top half of the cards. A full-height hero was tried and rejected. Decide the first-screen layout before adding the row again.
