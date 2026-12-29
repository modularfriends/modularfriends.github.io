"""Keep public page menus aligned with the homepage navigation."""
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def header():
    home=(ROOT/'index.html').read_text()
    match=re.search(r'<header class="top">.*?</header>',home,re.S)
    if not match:raise ValueError('Homepage navigation missing')
    return re.sub(r'(href|src)="(?!https?://|/)([^"]+)"',lambda m:f'{m[1]}="/{m[2]}"',match[0])

def build():
    shared=header()
    paths=[ROOT/'shop.html',ROOT/'workshops/index.html',ROOT/'learn/index.html',ROOT/'vol-1/index.html',ROOT/'privacy.html',*sorted((ROOT/'events').glob('*.html'))]
    for path in paths:
        if not path.exists():continue
        page=path.read_text()
        # Some older event pages rely on implicit head/body elements.
        if not re.search(r'<body\b',page):
            if '<head>' not in page:
                page=re.sub(r'(<html\b[^>]*>)',r'\1<head>',page,count=1)
                page=page.replace('<main>','</head><body><main>',1)
            else:page=page.replace('</head>','</head><body>',1)
            page=page.replace('</html>','</body></html>',1)
        menu=shared
        if path.parent.name=='learn':menu=menu.replace('href="/learn/"','href="/learn/" aria-current="page"')
        if path.name=='shop.html':menu=menu.replace('href="/shop.html"','href="/shop.html" aria-current="page"')
        if '<header class="top">' in page:
            page=re.sub(r'<header class="top">.*?</header>',lambda _:menu,page,count=1,flags=re.S)
        elif path.parent.name=='vol-1':
            page=re.sub(r'<header>.*?</header>',lambda _:menu,page,count=1,flags=re.S)
        elif path.name=='privacy.html':
            page=re.sub(r'<body>\s*<nav>.*?</nav>',lambda _:'<body>'+menu,page,count=1,flags=re.S)
        else:
            page=page.replace('<body>','<body>'+menu,1)
        if path.name!='shop.html':
            if '/assets/site-navigation.css' not in page:
                page=page.replace('</head>','<link rel="stylesheet" href="/assets/site-navigation.css?v=20261229"></head>',1)
        if 'layout-refinement.js' not in page:
            page=page.replace('</body>','<script src="/assets/layout-refinement.js?v=20261214-menu" defer></script></body>',1)
        if path.name=='privacy.html':page=page.replace('index.html#newsletter','/#contact')
        path.write_text(page)

if __name__=='__main__':build()
