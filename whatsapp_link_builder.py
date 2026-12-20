#!/usr/bin/env python3
"""Build WhatsApp click-to-chat (wa.me) links with a prefilled message.

Small businesses lose enquiries when customers have to save a number first.
A wa.me link opens WhatsApp with the chat and message already filled in, so
it can be pasted into an Instagram bio, a website button, a Google profile,
or a printed QR code.

Examples:
    python3 whatsapp_link_builder.py "7912 3456" -m "Hi, I want to book a table"
    python3 whatsapp_link_builder.py "+44 7355 000214" -m "Hello" --html
"""

import argparse
import html
import re
import sys
from urllib.parse import quote

DEFAULT_COUNTRY_CODE = "356"  # Malta
DEFAULT_LABEL = "Chat on WhatsApp"


def normalize_phone(raw: str, default_country_code: str = DEFAULT_COUNTRY_CODE) -> str:
    """Return a phone number as bare international digits for wa.me.

    Accepts common human formats: "+356 7912 3456", "00356 79123456",
    "(+356) 7912-3456", or a local 8-digit Malta number like "7912 3456"
    (the default country code is added). Raises ValueError on anything
    that cannot be a real international number.
    """
    if raw is None:
        raise ValueError("phone number is empty")
    text = str(raw).strip()
    if not text:
        raise ValueError("phone number is empty")

    international = text.startswith("+") or text.startswith("00")
    digits = re.sub(r"\D", "", text)
    if text.startswith("00"):
        digits = digits[2:]

    code = re.sub(r"\D", "", str(default_country_code or ""))
    if not international and code:
        # Local number: short enough that it cannot already carry a
        # country code, so add the default one. A leading trunk 0
        # (used in many countries, not Malta) is dropped first.
        local = digits[1:] if digits.startswith("0") else digits
        if (digits.startswith("0") or len(local) <= 9) \
                and not digits.startswith(code):
            digits = code + local

    if not (7 <= len(digits) <= 15):
        raise ValueError(
            f"phone number {raw!r} has {len(digits)} digits; "
            "international numbers have 7 to 15"
        )
    if digits.startswith("0"):
        raise ValueError(f"phone number {raw!r} must not start with 0")
    return digits


def build_link(phone: str, message: str = "",
               default_country_code: str = DEFAULT_COUNTRY_CODE) -> str:
    """Build a wa.me link, optionally with a prefilled message."""
    digits = normalize_phone(phone, default_country_code)
    link = f"https://wa.me/{digits}"
    message = (message or "").strip()
    if message:
        link += "?text=" + quote(message)
    return link


def html_button(link: str, label: str = DEFAULT_LABEL) -> str:
    """Return a ready-to-paste HTML button snippet for a website."""
    safe_link = html.escape(link, quote=True)
    safe_label = html.escape(label or DEFAULT_LABEL)
    return (
        f'<a href="{safe_link}" target="_blank" rel="noopener" '
        'style="display:inline-block;background:#25D366;color:#ffffff;'
        'padding:12px 20px;border-radius:8px;text-decoration:none;'
        f'font-family:sans-serif;font-weight:bold;">{safe_label}</a>'
    )


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Build a WhatsApp click-to-chat link with a prefilled message."
    )
    parser.add_argument("phone",
                        help='phone number, e.g. "7912 3456" or "+44 7355 000214"')
    parser.add_argument("-m", "--message", default="",
                        help="prefilled message the customer will see")
    parser.add_argument("--country", default=DEFAULT_COUNTRY_CODE,
                        help="default country code for local numbers (default: 356, Malta)")
    parser.add_argument("--html", action="store_true",
                        help="also print a ready-to-paste HTML button snippet")
    parser.add_argument("--label", default=DEFAULT_LABEL,
                        help=f'button text for --html (default: "{DEFAULT_LABEL}")')
    args = parser.parse_args(argv)

    try:
        link = build_link(args.phone, args.message, args.country)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    print(link)
    if args.html:
        print()
        print(html_button(link, args.label))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
