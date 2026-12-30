# jarvix.in

Website for **Jarvix Technology Solutions Private Limited**, a cloud-native engineering consultancy.
Plain HTML + CSS, no build step, hosted on GitHub Pages at <https://jarvix.in>.

## Structure

| Path | URL | What |
|---|---|---|
| `index.html` | `/` | Home: hero, services overview, how we work, why Jarvix, who we work with |
| `services/` | `/services/` | 9 services in three groups (Build & deliver, Run & secure, AI & advisory), each with an anchor (`#platform`, `#devops`, `#sre`, `#observability`, `#ai`, `#mlops`, `#cloud`, `#security`, `#maturity`) |
| `assessment/` | `/assessment/` | Engineering Maturity Assessment, the entry offer |
| `about/` | `/about/` | Mission, leadership, principles |
| `contact/index.html` | `/contact/` | Contact form (Web3Forms), email, office address |
| `thank-you/index.html` | `/thank-you/` | Shown after a successful form submission (`noindex`) |
| `privacy/index.html` | `/privacy/` | Privacy policy (DPDP Act 2023) |
| `blog/index.html` | `/blog/` | Blog listing, newest first |
| `blog/<slug>/index.html` | `/blog/<slug>/` | One folder per article |
| `404.html` | any missing URL | Branded not-found page (served automatically by GitHub Pages, `noindex`; also forwards old `/about.html` and `/services.html` links) |
| `sitemap.xml`, `robots.txt` | | For search engines; list every public page |
| `careers/` | | Careers: a vertical list of open jobs, and one child page per job (`careers/senior-devops-engineer/`, `lead-devops-engineer/`, `principal-devops-engineer/`) with the job description and a `careers@jarvix.in` apply button. Deliberately minimal |
| `llms.txt` | | Plain-language site summary for AI tools (services, pages, blog posts). Update it when a service or blog post is added |
| `check.py` | | Pre-push checks: run `python3 check.py` (identical header/footer, links, anchors, sitemap, blog filter chips) |
| `style.css` | | Shared styles; brand colours are CSS variables in `:root` |
| `theme.js` | | Light/dark switch: sets `data-theme` on `<html>` (saved in localStorage, default dark) and adds the sun/moon button to the header. Linked in the `<head>` of every page |
| `assets/` | | `logo.png`, `logo-square.png` (750 x 750, logo centred on white, for profile pictures such as Calendly), `favicon.png`, `og.jpg` (social share image), `fonts/` (self-hosted Inter), `logos/` (tool logos used in blog diagrams) |
| `CNAME` | | Custom domain for GitHub Pages (`jarvix.in`) |
| `_config.yml` | | Keeps `README.md` / `AGENTS.md` off the live site |

All links and asset paths are root-absolute (`/style.css`, `/contact/`), so the site must be served from a domain root.
Header and footer are duplicated in every page: change them in every HTML file (including each blog post).

## Run locally

No install or build step is needed. You only need Python 3, which macOS and most Linux systems already have (check with `python3 --version`).

1. Get the code (skip if you already have it):

   ```bash
   git clone git@github.com:JarvixLabs/website.git
   cd website
   ```

2. Start a local web server from the repo root:

   ```bash
   python3 -m http.server 8000
   ```

3. Open <http://localhost:8000/> in a browser. Pages reload from disk, so after editing a file just refresh (use a hard refresh, Cmd+Shift+R, if a CSS change doesn't show).

4. Stop the server with Ctrl+C.

Notes:

- Run the server from the repo root, and don't open the HTML files directly (`file://`). Links and asset paths are root-absolute (`/style.css`), so they only resolve when served from a domain root.
- If port 8000 is busy, use another one: `python3 -m http.server 8080`.
- To check the site on a phone, start the server with `python3 -m http.server 8000 --bind 0.0.0.0`, then open `http://<your-computer's-LAN-IP>:8000/` on a phone on the same Wi-Fi (on macOS, `ipconfig getifaddr en0` prints the IP).
- Submitting the contact form locally sends a real enquiry to `contact@jarvix.in`. The redirect to `/thank-you/` works locally too.

## Theme

The site has a light and a dark theme. `theme.js` sets `data-theme` on `<html>` (default dark, remembered in the browser) and adds the sun/moon button to the header; colours are CSS variables at the end of `style.css`. New pages and components must be checked in both modes. Blog diagrams are inline SVG whose colours are remapped in dark mode, so draw them with the site palette as `fill`/`stroke` attributes. Details and the full palette list are in `AGENTS.md` ("Theme").

## Contact form

The form posts to [Web3Forms](https://web3forms.com) using the public access key in `contact/index.html`.
A small inline script submits it with `fetch()` and redirects to `/thank-you/` on success. This is needed because
Web3Forms' free plan only honours its `redirect` field for same-domain URLs. Without JavaScript the form still
posts normally and uses the hidden `redirect` field.

Submitting locally sends a real enquiry.

## Deploy

Every push to `main` is published by GitHub Pages (Settings → Pages → Deploy from branch `main`, `/ (root)`).

DNS (GoDaddy, `jarvix.in`):

| Type | Name | Value |
|---|---|---|
| A | `@` | `185.199.108.153` |
| A | `@` | `185.199.109.153` |
| A | `@` | `185.199.110.153` |
| A | `@` | `185.199.111.153` |
| CNAME | `www` | `jarvixlabs.github.io` |

Then enable **Enforce HTTPS** in the Pages settings.

## Adding a blog post

1. Copy an existing post folder, e.g. `blog/golden-paths/`, to `blog/<new-slug>/`.
2. In the copy, update `<title>`, meta description, canonical and `og:` URLs, both JSON-LD blocks (BlogPosting and BreadcrumbList), the breadcrumb, heading, date, read time, "Tools covered" and "Topics" chips, article body, the "On this page" sidebar, the "Need help with..." service link and the "More from the blog" links.
3. Add a card at the top of `blog/index.html`.
4. Update "Latest from the blog" on `index.html` to show the three newest posts.
5. Add the URL to `sitemap.xml` with a `<lastmod>` date, add an `<item>` to `feed.xml`, and add a one-line entry to `llms.txt`.
6. Add a card's `data-tags` (tag slugs) so the topic filter on `/blog/?tag=...` finds it, and link the post from the matching service's "Related reading" on `services/index.html`.

Posts are bylined Kushal Gangan, with photo and LinkedIn link.

## Pending work

As of 30 December 2026. Resume from here, and remove items as they are done.

**Do first**
- [ ] Contact form: delivery with all new fields is confirmed from the local copy (30 December 2026). Send one more from <https://jarvix.in/contact/>; automated tests are blocked by Web3Forms' bot check (403), so test in a normal browser.
- [ ] Calendly: add a 30 minute option if wanted, then change "15 minute slot" on the Contact page.
- [ ] Google Search Console and Bing: resubmit `sitemap.xml` and request indexing for `/assessment/`.
- [ ] LinkedIn company page: logo, overview and website button.

**Needs the owner's facts** (add nothing until supplied, and no visible placeholders)
- [ ] About: each founder's years of experience, past environments and certifications, plus an "Our experience" block by domain and tool (team experience, not client work).
- [ ] FAQ: early-stage startups, working in a client's cloud account, NDAs, time zones.
- [ ] Founding-client offer (home and Services).
- [ ] Assessment price and duration; typical durations for the engagement models; whether to offer an SRE support retainer.
- [ ] Careers: "Why join Jarvix" and hiring process, once actively hiring.

**Later**
- [ ] Newsletter signup (provider not chosen).
- [ ] Blog: author role and short bio with a link to About.
- [ ] Blog posts on the maturity assessment and DevSecOps; per-post share images.
- [ ] Company CIN in the footer (confirm with the CA).
- [ ] Trademark search for "Jarvix".

**Decided against for now:** map and phone number (the office is a home address), WebP images, and a single author data file (there is no build step).
