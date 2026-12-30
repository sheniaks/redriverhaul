# Red River Haul

Website for a junk removal, in-home moving and delivery service in Winnipeg, in English, French, Ukrainian and Russian.

- `index.html` is the English page and the only page to edit by hand.
- `lang/` holds one translation file for each language. Its `note` shows at the top of that page. French uses it to say we answer in English only for now.
- `python3 build.py` rebuilds the `fr`, `uk` and `ru` pages. It stops if a text has no translation or if a price or phone number doesn't match the English page.

Push to `main` to publish.
