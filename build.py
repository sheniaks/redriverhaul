"""Builds the other languages from index.html:  python3 build.py

index.html is the English page and the only one to edit by hand. Translations are in lang/<code>.json.
The build stops if a text has no translation, if a translation is no longer used,
or if a price, phone number or date in a translation differs from the English one."""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent
SITE = 'https://redriverhaul.com/'
PAGE = (ROOT / 'index.html').read_text(encoding='utf-8')
NAMES = dict(re.findall(r'<a [^>]*hreflang="(\w+)"[^>]*>([^<]+)</a>', PAGE))  # the language menu: code and own name
KEEP = {'Red River Haul', '4R Winnipeg Depots', 'myutility.winnipeg.ca', *NAMES.values()}
TOKENS = re.compile(r'(<!--[\s\S]*?-->|<script[\s\S]*?</script>|<style[\s\S]*?</style>|<[^>]+>)')
numbers = lambda text: sorted(re.findall(r'\d+', text))


def build(code):
    lang = json.loads((ROOT / 'lang' / f'{code}.json').read_text(encoding='utf-8'))
    texts, used, problems = lang['text'], set(), []

    def tr(text):
        if 'price' in lang and re.fullmatch(r'\$\d+', text):  # French writes 90 $
            return lang['price'].replace('{n}', text[1:])
        if text in KEEP or not re.search(r'[A-Za-z]', text):
            return text
        used.add(text)
        new = texts.get(text)
        if new is None:
            problems.append(f'no translation: {text}')
            return text
        if numbers(new) != numbers(text):
            problems.append(f'numbers differ: {text} -> {new}')
        return new

    def words(tag):
        source = json.loads(re.search(r'>([\s\S]*)</script>', tag)[1])
        for key in source.keys() ^ lang['words'].keys():
            problems.append(f'script words differ: {key}')
        return '<script type="application/json" id="words">' + json.dumps(lang['words'], ensure_ascii=False) + '</script>'

    out = []
    for token in TOKENS.split(PAGE.replace('<b class="now">English</b>', f'<b class="now">{NAMES[code]}</b>')):
        if not token.startswith('<'):
            text = token.strip()
            token = token.replace(text, tr(text), 1) if text else token
        elif token == '<!--note-->':
            token = f'<p class="note">{lang["note"]}</p>' if 'note' in lang else ''
        elif 'id="words"' in token:
            token = words(token)
        elif token.startswith('<script type="application/ld+json"'):
            data = json.loads(re.search(r'>([\s\S]*)</script>', token)[1])
            data.update(url=SITE + code + '/', description=tr(data['description']))
            token = '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + '</script>'
        elif token.startswith('<html'):
            token = f'<html lang="{lang.get("html", code)}">'
        elif token.startswith(('<link rel="canonical"', '<meta property="og:url"')):
            token = token.replace(SITE, SITE + code + '/')
        elif token.startswith('<meta property="og:locale"'):
            token = f'<meta property="og:locale" content="{lang["locale"]}">'
        elif re.match(r'<meta (name="description"|property="og:(title|description)")', token):
            token = re.sub(r'content="([^"]*)"', lambda m: f'content="{tr(m[1])}"', token)
        elif token.startswith('<input type="hidden" name="Language"'):
            token = token.replace('English', lang['name'])
        elif 'hreflang=' in token and token.startswith('<a '):
            token = token.replace(' aria-current="page"', '')
            if f'hreflang="{code}"' in token:
                token = token[:-1] + ' aria-current="page">'
        elif 'aria-label="' in token:
            token = re.sub(r'aria-label="([^"]*)"', lambda m: f'aria-label="{tr(m[1])}"', token)
        out.append(token)
    if f'<link rel="alternate" hreflang="{code}" href="{SITE}{code}/">' not in PAGE:
        problems.append('missing from the hreflang links in the head of index.html')
    problems += [f'not used any more: {t}' for t in texts.keys() - used]
    if problems:
        sys.exit(f'{code}:\n  ' + '\n  '.join(problems))
    page = ROOT / code / 'index.html'
    page.parent.mkdir(exist_ok=True)
    page.write_text(''.join(out), encoding='utf-8')
    print(f'{page.relative_to(ROOT)}: {len(used)} texts')


if missing := NAMES.keys() - {'en'} - {f.stem for f in (ROOT / 'lang').glob('*.json')}:
    sys.exit(f'in the menu but not in lang/: {missing}')
for file in sorted((ROOT / 'lang').glob('*.json')):
    build(file.stem)
