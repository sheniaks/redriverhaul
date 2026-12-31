# Red River Haul

Website for a junk removal, in-home moving and delivery service in Winnipeg, in nine languages.

- `index.html` is the English page and the only page to edit by hand.
- `lang/` holds one translation file for each language. Its `note` shows at the top of that page, to say we answer in English only for now.
- `python3 build.py` rebuilds the other pages. It stops if a text has no translation or if a price or phone number doesn't match the English page.

To add a language: add `lang/<code>.json`, a link in the language menu and an `hreflang` line in the head of `index.html`, then run the build.

The long code in the form script is not a key or password. It is the public code FormSubmit gives out so the site doesn't have to show an email address.

Push to `main` to publish.
