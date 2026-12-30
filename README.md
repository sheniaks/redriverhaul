# Red River Haul

Website for a junk removal, in-home moving and delivery service in Winnipeg, in English, Ukrainian and Russian.

- `index.html` is the English page and the only page to edit by hand.
- `lang/uk.json` and `lang/ru.json` hold the translations.
- `python3 build.py` rebuilds `uk/index.html` and `ru/index.html`. It stops if a text has no translation or if a price or phone number doesn't match the English page.

Push to `main` to publish.
