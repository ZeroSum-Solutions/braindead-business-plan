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
- **Fix kit:** SPF and staged DMARC records, header config for the host (Vercel, Netlify, Apache, nginx; a platform
  limit on Shopify, Squarespace, Wix, Webflow), registrar steps, security.txt, post-quantum steps, and owner steps
  (two-step login, access review, password manager, backups). We never hold passwords.
- Findings show how someone could attack the business: output only outside git (default
  `~/zs-evidence/sec/clients/<domain>/<date>/`).

Tests: `python3 -m unittest discover -s tests`.
