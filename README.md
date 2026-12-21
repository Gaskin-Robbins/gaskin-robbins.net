# gaskin-robbins.net

Andrew's personal homepage: a short introduction and links to public projects. Plain HTML, CSS, and an original inline SVG illustration. No JavaScript, tracking, external fonts, framework, or build step.

## Local development

Requires Python 3.10+; no dependencies to install:

```sh
python3 -m http.server 8080 --bind 127.0.0.1 --directory public
```

Open http://127.0.0.1:8080. This simple local server does not apply Cloudflare's `_headers` or production 404 routing.

## Check

```sh
python3 scripts/check.py
```

The dependency-free check validates local links/assets, document landmarks, metadata, sitemap, and deployment safeguards. GitHub Actions runs the same check on pushes and pull requests. Review the layout in a browser at mobile and desktop widths when changing styles.

## Edit

- `public/index.html`: profile copy and project links. Keep biography factual; add a résumé only when Andrew supplies real details.
- `public/styles.css`: responsive layout and reduced-motion behavior.
- `public/_headers`: production security headers; `Cache-Control: no-transform` prevents Cloudflare from injecting analytics into responses.
- `public/social-card.png`: social sharing image.

## Deployment

Production is **Cloudflare Workers Static Assets**, Worker `gaskin-robbins-homepage`, account `cdcb549fdd7df1b944df4a86e88c8918`, at https://gaskin-robbins.net. `wrangler.jsonc` is the deployment configuration. The initial deployment uses Cloudflare's authenticated MCP direct-upload API; subsequent changes must be deployed after merging (there is no automatic production deployment).

With an authenticated current Wrangler CLI, run `wrangler deploy --config wrangler.jsonc` from this repository. Alternatively use the Cloudflare MCP assets-upload-session, assets/upload, and Worker script upload endpoints, preserving the configuration in `wrangler.jsonc`. With direct upload, exclude `_headers` from the file manifest and pass its text as `assets.config._headers` in the Worker metadata.

**Scope:** manage only the apex homepage hostname. Do not replace or remove `guest.gaskin-robbins.net`, its Cloudflare Tunnel, or email records. Null MX, deny-all SPF, reject DMARC, and revoked wildcard DKIM intentionally keep email locked until a separate house-email setup is requested. No contact form or email-sending endpoint is deployed here.
