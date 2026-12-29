"""Build the learning archive from the same verified event records as the site."""
import json,re
from datetime import datetime,timezone
from html import escape
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
KINDS={'workshop','lecture','talk','meetup'}
e=lambda v:escape(str(v or ''),quote=True)
def learning_records():
    updates=json.loads((ROOT/'content/site-updates.json').read_text())
    archive=json.loads((ROOT/'content/event-archive.json').read_text())
    parents={x['id']:x for x in archive['events']}
    parents.update({x['id']:x for x in updates['events']})
    records=[]
    for parent in parents.values():
        if parent.get('status') in ('cancelled','draft'):continue
        categories=set(parent.get('learning_categories',[]))
        categories.update(re.findall(r'\b(?:workshop|lecture|talk|meetup)\b',parent.get('category','').lower()))
        activities=parent.get('learning_activities')
        if activities is None:
            activities=[{'type':next(k for k in ('workshop','lecture','talk','meetup') if k in categories)}] if categories & KINDS else []
        for activity in activities:
            if activity.get('type') not in KINDS:continue
            item={**parent,**activity}
            item['id']=activity.get('id',parent['id'])
            item['source_event_id']=parent['id']
            if not item.get('sources'):
                item['sources']=[{'label':'Event details','url':parent['page']}] if parent.get('page') else []
                item['sources'] += [{'label':'Official announcement','url':url} for url in parent.get('source_urls',[])]
            records.append(item)
    if len({x['id'] for x in records})!=len(records):raise ValueError('Duplicate learning activity')
    return records

def url(value):return value if value.startswith(('http://','https://','/')) else '/'+value
def card(item):
    links=''.join(f'<a href="{e(url(s["url"]))}">{e(s["label"])} ↗</a>' for s in item.get('sources',[]))
    artists=' × '.join(name.strip() for name in item.get('artists','').split(';') if name.strip())
    image=url(item['image'])
    return f'<article class="activity" id="{e(item["id"])}"><figure><a href="{e(image)}" target="_blank" rel="noopener noreferrer" aria-label="Enlarge {e(item["title"])} image"><img src="{e(image)}" alt="{e(item["title"])} — {e(item.get("image_kind","original event poster"))}" loading="lazy" decoding="async"/></a></figure><div class="activity-copy"><p class="eyebrow">{e(item["type"].upper())} / {e(item["display_status"].upper())}</p><p class="date">{e(item.get("date_label","Date to be confirmed"))}</p><h2>{e(item["title"])}</h2><p class="venue">{e(item["venue"])}</p><p>{e(item["description"])}</p><p class="artists">{e(artists)}</p><nav aria-label="{e(item["title"])} links">{links}</nav></div></article>'

def site_header():
    # Reuse the homepage's full menu so learning pages never drift to a reduced menu.
    home=(ROOT/'index.html').read_text()
    header=re.search(r'<header class="top">.*?</header>',home,re.S)
    if not header:raise ValueError('Homepage navigation missing')
    return re.sub(r'(href|src)="(?!https?://|/)([^"]+)"',lambda m:f'{m[1]}="/{m[2]}"',header[0])

def build(now=None):
    now=now or datetime.now(timezone.utc)
    records=learning_records()
    future=[];past=[]
    for item in records:
        end=item.get('ends_at')
        is_future=item.get('status')!='archived' and end and datetime.fromisoformat(end)>now
        item['display_status']='upcoming' if is_future else 'past activity'
        (future if is_future else past).append(item)
    future.sort(key=lambda x:x.get('starts_at') or x.get('date') or '')
    past.sort(key=lambda x:x.get('date') or '',reverse=True)
    future_html='<section aria-labelledby="upcoming-title"><h2 class="section-title" id="upcoming-title">UPCOMING.</h2>'+''.join(card(x) for x in future)+'</section>' if future else ''
    past_html='<section aria-labelledby="past-title"><h2 class="section-title" id="past-title">PAST ACTIVITIES.</h2>'+''.join(card(x) for x in past)+'</section>'
    html='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Workshops &amp; Talks | Modular Friends</title><meta name="description" content="Workshops, lectures, talks and community meetups exploring modular synthesis, sound and creative practice."><link rel="canonical" href="https://modularfriends.github.io/workshops/"><link rel="icon" href="/assets/modular-friends-logo-black.png"><style>
*{box-sizing:border-box}body{margin:0;font:17px/1.6 Helvetica,Arial,sans-serif;background:#fff;color:#101010}a{color:inherit;text-underline-offset:4px}a:focus-visible{outline:2px solid;outline-offset:5px}header{display:flex;justify-content:space-between;align-items:center;gap:20px;padding:22px 4.5vw;background:#111;color:white;font-size:12px;font-weight:700;letter-spacing:.06em}header a{text-decoration:none}header nav{display:flex;flex-wrap:wrap;gap:20px}.brand{display:flex;align-items:center;gap:12px}.brand img{width:30px;height:34px;object-fit:contain}main{width:91%;max-width:1250px;margin:65px auto 90px}h1{font-size:clamp(46px,8vw,112px);line-height:.95;letter-spacing:-.06em;margin:25px 0}main>.intro{max-width:650px;margin:28px 0 65px}.eyebrow,.date,.section-title{font-size:12px;letter-spacing:.08em}.eyebrow{font-weight:700;margin:0 0 12px}.section-title{font-weight:700;border-bottom:1px solid #aaa;padding-bottom:18px;margin:45px 0 0}.activity{display:grid;grid-template-columns:minmax(0, .8fr) minmax(0,1.2fr);gap:clamp(25px,5vw,75px);padding:36px 0;border-bottom:1px solid #aaa;align-items:start}.activity figure{margin:0}.activity img{display:block;max-width:100%;width:100%;height:auto;max-height:460px;object-fit:contain;object-position:top left}.activity h2{font-size:clamp(28px,3.5vw,48px);line-height:1.08;letter-spacing:-.04em;margin:16px 0 24px}.activity p{max-width:60ch}.venue,.date{color:#555}.artists{font-weight:700}.activity nav{display:flex;flex-wrap:wrap;gap:12px 24px;font-size:12px;font-weight:700;margin-top:30px}.activity nav a{padding:6px 0}footer{background:#111;color:white;padding:28px 4.5vw;display:flex;justify-content:space-between;flex-wrap:wrap;gap:18px;font-size:12px}@media(max-width:650px){header{align-items:flex-start;flex-wrap:wrap}header nav{gap:10px;font-size:10px}main{margin-top:40px}h1{font-size:14vw}.activity{grid-template-columns:1fr;gap:24px}.activity img{max-height:520px}.activity-copy p{font-size:16px}.intro{font-size:16px}}
</style></head><body><header><a class="brand" href="/#about"><img src="/assets/modular-friends-logo-white.png" alt=""><span>MODULAR FRIENDS</span></a><nav aria-label="Site navigation"><a href="/#about">ABOUT ↗</a><a href="/#events">EVENTS ↗</a><a href="/#upcoming">UPCOMING ↗</a></nav></header><main><p class="eyebrow">EXCHANGE / LEARNING / COMMUNITY</p><h1>WORKSHOPS<br>&amp; TALKS.</h1><p class="intro">Workshops and open conversations around modular synthesis, sound and creative practice. Explore our lectures, talks and community meetups.</p>'''+future_html+past_html+'''</main><footer><span>MODULAR FRIENDS / TBILISI</span><a href="https://luma.com/modularfriends">FOLLOW THE CALENDAR ↗</a><a href="mailto:mfmodularfriends@gmail.com">WORKSHOP ENQUIRIES ↗</a></footer></body></html>'''
    header=site_header()
    html=re.sub(r'<header>.*?</header>',lambda _:header,html,count=1)
    html=html.replace('</style>', '''
header.top{position:sticky;top:0;z-index:20;min-height:74px;padding:16px 4.5vw;gap:22px;font-size:11px;line-height:1.4}
header.top .brand{flex-shrink:0;white-space:nowrap;letter-spacing:.1em}
header.top nav{justify-content:flex-end;gap:14px 20px;min-width:0}
header.top nav a{padding:8px 0;white-space:nowrap;font-size:10px}
.menu-toggle{display:none}
@media(max-width:1100px) and (min-width:771px){header.top{flex-wrap:wrap;gap:8px}header.top nav{flex:1 1 100%;justify-content:flex-start}}
@media(max-width:770px){header.top{flex-wrap:nowrap;align-items:center;min-height:64px;padding:12px 4.5vw;gap:10px}header.top .brand{font-size:10px;gap:8px}header.top .brand img{width:28px;height:32px}.menu-toggle{display:block;flex-shrink:0;background:transparent;color:inherit;border:1px solid #777;padding:10px 13px;font:700 10px Helvetica,Arial,sans-serif;letter-spacing:.1em;cursor:pointer}header.top nav{display:none;position:absolute;top:100%;left:0;right:0;background:#111;border-bottom:1px solid #555;padding:12px 4.5vw 20px;max-height:calc(100svh - 64px);overflow-y:auto}header.top nav.is-open{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 16px}header.top nav a{font-size:11px;padding:13px 0;border-bottom:1px solid #333}}
</style>''',1)
    html=html.replace('</body>','<script src="/assets/layout-refinement.js?v=20261214-menu" defer></script></body>')
    (ROOT/'workshops').mkdir(exist_ok=True)
    (ROOT/'workshops/index.html').write_text(html)
    # LEARN is the education hub. Both routes use these same verified records.
    learn=html.replace('<title>Workshops &amp; Talks | Modular Friends</title>','<title>Learn | Modular Friends</title>')
    learn=learn.replace('href="https://modularfriends.github.io/workshops/"','href="https://modularfriends.github.io/learn/"')
    learn=learn.replace('content="Workshops, lectures, talks and community meetups exploring modular synthesis, sound and creative practice."','content="Explore Modular Friends workshops, talks and meetups, with courses, guides and digital learning resources in development."')
    learn=learn.replace('<h1>WORKSHOPS<br>&amp; TALKS.</h1>','<h1>LEARN.</h1>')
    learn=learn.replace('<p class="intro">Workshops and open conversations around modular synthesis, sound and creative practice. Explore our lectures, talks and community meetups.</p>','<p class="intro">Explore sound, modular synthesis and creative practice through workshops, lectures, open conversations and shared learning.</p><nav class="learn-topics" aria-label="Learning areas"><a href="#courses">COURSES &amp; GUIDES ↓</a><a href="#resources">LEARNING RESOURCES ↓</a><a href="#workshops">WORKSHOPS &amp; TALKS ↓</a></nav>')
    compact_past='<section aria-labelledby="past-title"><h2 class="section-title" id="past-title">PAST ACTIVITIES.</h2><div class="learn-activity-grid">'+''.join(card(x) for x in past)+'</div></section>'
    compact_future='<section aria-labelledby="upcoming-title"><h2 class="section-title" id="upcoming-title">UPCOMING.</h2><div class="learn-activity-grid">'+''.join(card(x) for x in future)+'</div></section>' if future else ''
    activities='<section id="workshops" aria-labelledby="workshops-title"><h2 class="learn-heading" id="workshops-title">WORKSHOPS &amp; TALKS.</h2><p>Practical sessions, lectures and community meetups.</p>'+compact_future+compact_past+'</section>'
    # Published courses and purchasable resources belong here, ahead of the archive.
    # Until products are ready, retain only honest, compact development notices.
    plans='''<section class="learn-products" id="learning-products" aria-labelledby="learning-products-title"><h2 class="learn-heading" id="learning-products-title">COURSES &amp; RESOURCES.</h2><div class="learn-plans"><article id="courses"><p class="eyebrow">IN DEVELOPMENT</p><h3>Courses &amp; Guides</h3><p>Sound fundamentals, audio terminology and modular synthesis. Courses and guides in Georgian and English are in development.</p></article><article id="resources"><p class="eyebrow">IN DEVELOPMENT</p><h3>Learning Resources</h3><p>Digital guides, practical exercises and other learning products will be added here as they become available.</p></article></div></section>'''
    learn=learn.replace(future_html+past_html,plans+activities+'<p class="learn-contact"><a href="/#contact">WORKSHOP BOOKINGS &amp; LEARNING UPDATES ↗</a></p>',1)
    learn=learn.replace('<body>','<body class="learn-page">',1)
    learn=learn.replace('</head>','<link rel="stylesheet" href="/assets/learn.css?v=20261229-mobile"></head>',1)
    learn=learn.replace('layout-refinement.js?v=20261214-menu','layout-refinement.js?v=20261229-mobile')
    learn=learn.replace('</head>','<link rel="stylesheet" href="/assets/site-navigation.css?v=20261229-mobile"></head>',1)
    (ROOT/'learn').mkdir(exist_ok=True)
    (ROOT/'learn/index.html').write_text(learn)
    (ROOT/'content/workshops-index.json').write_text(json.dumps({'activities':future+past},ensure_ascii=False,indent=2)+'\n')
    home=ROOT/'index.html'
    page=home.read_text()
    old='<article class="program-card"><span class="program-no">02 / EXCHANGE</span><h3>Workshops &amp; talks</h3><p>Workshops and open conversations around modular synthesis, sound and creative practice.</p></article>'
    new='<a class="program-card program-card-link" href="/workshops/"><span class="program-no">02 / EXCHANGE</span><h3>Workshops &amp; talks ↗</h3><p>Workshops and open conversations around modular synthesis, sound and creative practice.</p></a>'
    if old in page:page=page.replace(old,new,1)
    elif new not in page:raise ValueError('Workshops entry point changed; refusing blind replacement')
    home.write_text(page)
    import runpy
    runpy.run_path(str(ROOT/'scripts/build-navigation.py'))['build']()
    return records

if __name__=='__main__':build()
