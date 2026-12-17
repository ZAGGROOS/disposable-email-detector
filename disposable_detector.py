#!/usr/bin/env python3
"""
Disposable Email Detector
Checks whether an email address looks like a temporary/disposable inbox,
a privacy alias, or a regular address — 100% locally, no network calls.

Why: site and shop owners lose real users to throwaway signups, while
privacy-conscious users get blocked by crude filters that cannot tell a
permanent alias (DuckDuckGo, SimpleLogin) from a 10-minute inbox. This
tool separates the three shapes and explains its verdict.

Usage:
  python3 disposable_detector.py check someone@tempmail.example
  python3 disposable_detector.py check a@duck.com b@gmail.com c@yopmail.com
"""
import re
import sys

# Well-known disposable / temporary inbox domains (curated sample).
DISPOSABLE_DOMAINS = {
    "tempmail.com", "temp-mail.org", "temp-mail.io", "tempmailo.com",
    "10minutemail.com", "10minutemail.net", "guerrillamail.com",
    "guerrillamail.net", "guerrillamail.org", "guerrillamailblock.com",
    "sharklasers.com", "grr.la", "yopmail.com", "yopmail.net",
    "mail.tm", "mailtm.com", "fakemail.net", "fakeinbox.com",
    "getnada.com", "nada.email", "mohmal.com", "throwawaymail.com",
    "dispostable.com", "maildrop.cc", "mintemail.com", "mytemp.email",
    "tmpmail.org", "tmpeml.com", "emailondeck.com", "mailnesia.com",
    "trashmail.com", "trashmail.net", "spam4.me", "bccto.me",
    "chitthi.in", "pokemail.net", "tempinbox.com", "tempinbox.co.uk",
    "inboxbear.com", "luxusmail.org", "mailcatch.com", "mailsac.com",
    "mailforspam.com", "spambog.com", "wegwerfmail.de", "einrot.com",
    "tafmail.com", "zetmail.com", "airmail.cc", "tmpbox.net",
    "disposablemail.com",
    "mail-temp.com", "tempemail.co", "tempmailaddress.com",
    "generator.email", "emailfake.com", "fakemailgenerator.com",
    "instaddr.com", "kuku.lu", "mailnow.top",
}

# Permanent privacy-alias / forwarding services. These are NOT disposable:
# the address is stable and forwards to a real inbox the owner controls.
ALIAS_DOMAINS = {
    "duck.com": "DuckDuckGo Email Protection",
    "simplelogin.com": "SimpleLogin",
    "simplelogin.co": "SimpleLogin",
    "addy.io": "addy.io",
    "anonaddy.com": "addy.io (formerly AnonAddy)",
    "anonaddy.me": "addy.io (formerly AnonAddy)",
    "burnermail.io": "Burner Mail aliases",
    "mozmail.com": "Firefox Relay",
    "relay.firefox.com": "Firefox Relay",
    "icloud.com": "Apple (may be Hide My Email)",
}

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def looks_random(local: str) -> bool:
    """Heuristic: long, vowel-poor, digit-heavy local parts look generated."""
    core = re.sub(r"[^a-z0-9]", "", local.lower())
    if len(core) < 10:
        return False
    vowels = sum(c in "aeiou" for c in core)
    digits = sum(c.isdigit() for c in core)
    return (vowels / len(core) < 0.18) or (digits / len(core) > 0.4)


def classify_email(email: str) -> dict:
    """Pure classification logic, separated from printing so it can be tested.

    Categories: invalid, disposable, alias, likely-disposable, regular.
    """
    email = email.strip().lower()
    if not EMAIL_RE.match(email):
        return {"email": email, "category": "invalid",
                "reasons": ["Not a valid email address shape."]}
    local, domain = email.rsplit("@", 1)
    reasons = []

    if domain in DISPOSABLE_DOMAINS:
        reasons.append(f"'{domain}' is a known temporary-inbox service.")
        return {"email": email, "category": "disposable", "reasons": reasons}

    if domain in ALIAS_DOMAINS:
        reasons.append(
            f"'{domain}' is {ALIAS_DOMAINS[domain]} — a permanent privacy alias "
            "that forwards to a real inbox, not a throwaway address.")
        return {"email": email, "category": "alias", "reasons": reasons}

    score = 0
    if any(word in domain for word in ("temp", "throwaway", "disposable", "trash", "fake", "spam", "burner", "tmp")):
        score += 2
        reasons.append("The domain name itself suggests a temporary service.")
    if looks_random(local):
        score += 1
        reasons.append("The part before @ looks randomly generated.")
    if re.search(r"\d{5,}$", local):
        score += 1
        reasons.append("Ends with a long run of digits, common in generated addresses.")

    if score >= 2:
        return {"email": email, "category": "likely-disposable", "reasons": reasons}
    reasons.append("No disposable-service or generated-address signs found.")
    return {"email": email, "category": "regular", "reasons": reasons}


LABELS = {
    "invalid": "INVALID",
    "disposable": "DISPOSABLE (temporary inbox)",
    "alias": "PRIVACY ALIAS (permanent, forwards to a real inbox)",
    "likely-disposable": "LIKELY DISPOSABLE (heuristic signs)",
    "regular": "REGULAR (no warning signs)",
}


def main() -> None:
    args = sys.argv[1:]
    if len(args) < 2 or args[0] != "check":
        print(__doc__)
        return
    for email in args[1:]:
        r = classify_email(email)
        print(f"{r['email']}\n  -> {LABELS[r['category']]}")
        for reason in r["reasons"]:
            print(f"     - {reason}")
    print("\nNote: a local, list-and-heuristic check. It cannot see brand-new "
          "disposable domains, and a 'regular' result is not proof of a real person.")


if __name__ == "__main__":
    main()
