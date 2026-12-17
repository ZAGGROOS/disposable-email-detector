# Disposable Email Detector

> **Disposable Email Detector** is a free, 100% local Python tool that classifies an email address as a temporary/disposable inbox, a permanent privacy alias, or a regular address — and explains why. No network calls, no API keys, no dependencies.

**Topics:** `email-validation` `disposable-email` `privacy` `python` `security-tools` `infosec`

## Why it exists

Two opposite problems meet at the signup form:

- **Site and shop owners** lose real users to throwaway inboxes that vanish in 10 minutes
- **Privacy-conscious users** get blocked by crude filters that cannot tell a permanent alias (DuckDuckGo, SimpleLogin) from a disposable address

This tool separates the three shapes instead of lumping them together:

| Category | Meaning |
|---|---|
| `DISPOSABLE` | Domain of a known temporary-inbox service (YOPmail, Guerrilla Mail, 10 Minute Mail, …) |
| `PRIVACY ALIAS` | Permanent forwarding alias (DuckDuckGo, SimpleLogin, addy.io, Firefox Relay) — stable, owned, not throwaway |
| `LIKELY DISPOSABLE` | Heuristic signs: temporary-sounding domain, randomly generated local part, long digit runs |
| `REGULAR` | No warning signs found |

## Usage

You only need Python 3 — no external libraries.

```bash
python3 disposable_detector.py check someone@yopmail.com
python3 disposable_detector.py check quiet-river@duck.com ahmed@gmail.com xkjqwzvbnm48291@tempmail-now.example.com
```

Every verdict comes with its reasons, so you can decide your own policy: block disposable, allow aliases, review the "likely" ones.

## Testing

```bash
python3 -m unittest -v
```

## Honest limits

- The domain list is a curated sample, not the whole internet: brand-new disposable domains will not be in it (the heuristics catch some of them)
- A `REGULAR` result means "no signs found", not "a real person" — pair it with email verification for anything important
- Alias users are often your most privacy-aware legitimate users; blocking them wholesale is usually a mistake

## License

MIT — use it, modify it and share it freely with attribution.
