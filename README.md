# gaskin-robbins.net

Andrew's personal homepage: aerospace and systems engineering background, a century-old smart-home project, retro gaming interests, public projects, build notes, and a selected public résumé. Plain HTML, CSS, and an original inline SVG illustration. No JavaScript, tracking, external fonts, framework, or build step.

The site automatically follows the device’s light/dark appearance setting using CSS `prefers-color-scheme`. Browser theme colors match both palettes; no JavaScript or saved tracking state is needed.

## Local development

Requires Python 3.10+; no dependencies to install:

```sh
python3 -m http.server 8080 --bind 127.0.0.1 --directory public
```

Open http://127.0.0.1:8080. For the subdomain index, open http://127.0.0.1:8080/apps.html, or use authenticated or local Wrangler to preview the production-style `/apps` route. The simple Python server does not apply Cloudflare's `_headers` or production routing. Local previews do not enforce Cloudflare Access.

## Check

```sh
python3 scripts/check.py
```

The dependency-free check validates local links/assets, document landmarks, metadata, sitemap, and deployment safeguards. GitHub Actions runs the same check on pushes and pull requests. Review the layout in a browser at mobile and desktop widths when changing styles.

## Edit

- `public/index.html`: profile copy, project links, build notes, and selected professional experience. Biography comes from Andrew; professional history comes from his supplied résumé. Do not infer unlisted hardware, employers, project outcomes, or game preferences.
- `public/apps.html`: household subdomain index at `/apps`. Cloudflare Access restricts the route to house owners using Google SSO. Keep it out of public navigation and the sitemap.
- Use **Department of Defense** for Andrew’s September 2019–August 2021 experience in both the page and public PDF, as requested; do not substitute a more specific agency name.
- `public/styles.css`: responsive layout and reduced-motion behavior.
- `public/_headers`: production security headers; `Cache-Control: no-transform` prevents Cloudflare from injecting analytics into responses.
- `public/social-card.png`: social sharing image.
- `public/andrew-gaskin-robbins-resume.pdf`: selected public résumé. The supplied attachment is not committed; street address, phone, email, clearance information, and mission-specific details are omitted from the public edition.

The committed PDF is ready to serve. To edit and regenerate it, update `scripts/make_resume.py`; install the optional authoring dependency `reportlab==4.4.3` in a local virtual environment, then run `python3 scripts/make_resume.py`. This is not needed to run or deploy the website. Keep the résumé section and PDF consistent.

## Deployment

Production is **Cloudflare Workers Static Assets**, Worker `gaskin-robbins-homepage`, account `cdcb549fdd7df1b944df4a86e88c8918`, at https://gaskin-robbins.net. `wrangler.jsonc` is the deployment configuration. The initial deployment uses Cloudflare's authenticated MCP direct-upload API; subsequent changes must be deployed after merging (there is no automatic production deployment).

With an authenticated current Wrangler CLI, run `wrangler deploy --config wrangler.jsonc` from this repository. Alternatively use the Cloudflare MCP assets-upload-session, assets/upload, and Worker script upload endpoints, preserving the configuration in `wrangler.jsonc`. With direct upload, exclude `_headers` from the file manifest and pass its text as `assets.config._headers` in the Worker metadata.

**Scope:** serve only the apex hostname, with `workers.dev` and Worker preview URLs disabled so `/apps` stays behind Cloudflare Access. Do not replace or remove `guest.gaskin-robbins.net`, its Cloudflare Tunnel, or email records. Null MX, deny-all SPF, reject DMARC, and revoked wildcard DKIM intentionally keep email locked until a separate house-email setup is requested. No contact form or email-sending endpoint is deployed here.
