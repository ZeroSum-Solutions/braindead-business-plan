# Security basics audit and fix kit (ZAB-185)

Passive checks of a business's public setup, and a fix kit. Not a penetration test: nothing is probed, guessed or
logged into, so no client permission is needed for the audit. Separate from AEO/SEO; packaging comes later.

```bash
python3 -m zs_sec audit example.com [--out DIR] [--report-to dmarc@...] [--contact security@...]
python3 -m zs_sec rerender <out>/facts.json       # rebuild the markdown, no network
```

- **Email spoofing:** SPF (present, single, ending, lookup count), DMARC (present, policy, pct, reports), DKIM on
  common selectors, MTA-STS.
- **Domain:** expiry, transfer lock, DNSSEC, CAA (public RDAP record and DNS).
- **Website:** HTTPS and certificate, http→https redirect, HSTS, clickjacking protection, nosniff, CSP,
  Referrer-Policy, version leaks, cookie flags, mixed content, forms over http, advertised CMS version, security.txt.
- **Post-quantum readiness:** does the site agree to hybrid ML-KEM key exchange (X25519MLKEM768), and the certificate
  key type and size. Needs OpenSSL 3.5+ (Homebrew); NSA advisory PP-26-4956, 2026-12-02. Nothing is broken today.
- **Subdomains (ZAB-203):** names from public certificate logs (Cert Spotter, then crt.sh), up to 60 checked in DNS.
  Flags CNAMEs to services where an abandoned name can be claimed (GitHub Pages, Heroku, S3, Azure, Shopify, …),
  confirmed by the service's own "unclaimed" page or a target that no longer exists; lists public test/admin sites.
- **Code from other sites (ZAB-204):** scripts and stylesheets from the raw page and, with the browser pass, the
  ones scripts add later (ZAB-216). Hijacked hosts (polyfill.io and sister CDNs), public-CDN scripts without an
  integrity pin (the fix kit gives the sha384 value), outdated jQuery/Bootstrap/AngularJS/Lodash/Moment.
- **Site software (ZAB-205):** WordPress version against the latest release, plugins seen, unsupported Drupal;
  hosted platforms (Shopify, Squarespace, Wix, Webflow) update themselves and aren't marked down.
- **Lookalike domains (ZAB-206):** about 200 typo, lookalike-letter and other-ending names checked in DNS; those
  registered by others that handle mail are listed. Not scored: the client doesn't control them.
- **Email details (ZAB-207):** SPF lookups with includes followed, DKIM key size, the MTA-STS policy mode, TLS
  reports, DMARC `sp=` weaker than `p=`.
- **Forms and bots (ZAB-217):** every public page found (home page links and the sitemap, up to 150) is read; those
  with form fields or form-like names are opened in a browser (up to 12, two per template section) and their fields focused, so human checks
  that load only when a visitor starts typing count. Turnstile, reCAPTCHA, hCaptcha, Friendly Captcha, ALTCHA or an
  unseen trap field count as protection. Hidden and gated pages are listed, not checked.
- `--quick` skips the deeper checks; `--no-browser` reads scripts from the raw page only.
- **Fix kit:** SPF and staged DMARC records, header config for the host (Vercel, Netlify, Apache, nginx; a platform
  limit on Shopify, Squarespace, Wix, Webflow), registrar steps, security.txt, post-quantum steps, and owner steps
  (two-step login, access review, password manager, backups). We never hold passwords.
- Findings show how someone could attack the business: output only outside git (default
  `~/zs-evidence/sec/clients/<domain>/<date>/`).

Tests: `python3 -m unittest discover -s tests`.
