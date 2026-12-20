# whatsapp-link-builder

Build WhatsApp click-to-chat (`wa.me`) links with a prefilled message, from the command line. No dependencies, Python 3 standard library only.

Small businesses lose enquiries when a customer has to save a number before they can message. A `wa.me` link opens WhatsApp with the chat and the first message already filled in, so it works in an Instagram bio, a website button, a Google Business profile, or behind a printed QR code.

## Install and run

Nothing to install. Clone the repo and run:

```bash
python3 whatsapp_link_builder.py --help
```

## Examples

A local Malta number (country code 356 is added for you) with a booking message:

```bash
$ python3 whatsapp_link_builder.py "7912 3456" -m "Hi, I saw your Instagram. I want to book a table for tonight."
https://wa.me/35679123456?text=Hi%2C%20I%20saw%20your%20Instagram.%20I%20want%20to%20book%20a%20table%20for%20tonight.
```

An international number, plus a ready-to-paste HTML button for a website:

```bash
$ python3 whatsapp_link_builder.py "+44 7355 000214" -m "Hello, is this available?" --html --label "Order on WhatsApp"
https://wa.me/447355000214?text=Hello%2C%20is%20this%20available%3F

<a href="https://wa.me/447355000214?text=Hello%2C%20is%20this%20available%3F" target="_blank" rel="noopener" style="display:inline-block;background:#25D366;color:#ffffff;padding:12px 20px;border-radius:8px;text-decoration:none;font-family:sans-serif;font-weight:bold;">Order on WhatsApp</a>
```

A different default country for local numbers, for example Pakistan:

```bash
$ python3 whatsapp_link_builder.py "0300 1234567" --country 92 -m "Assalamualaikum, price bata dein"
https://wa.me/923001234567?text=Assalamualaikum%2C%20price%20bata%20dein
```

## Features

- Normalises human phone formats: `+356 7912-3456`, `00356 79123456`, `(+44) 7355 000214`, local numbers with a trunk `0`
- Adds a default country code to local numbers (Malta `356` unless `--country` says otherwise)
- URL-encodes the prefilled message correctly, including punctuation
- Optional HTML button snippet with a custom label (`--html`, `--label`)
- Rejects numbers that cannot be real instead of building a broken link

## Tests

```bash
python3 -m unittest -v
```

## License

MIT, see [LICENSE](LICENSE). Built by [SMM Ahsan](https://smmahsan.com), a social media agency in Malta.
