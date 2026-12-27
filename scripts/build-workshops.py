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
*{box-sizing:border-box}body{margin:0;font:17px/1.6 Helvetica,Arial,sans-serif;background:#eeede8;color:#101010}a{color:inherit;text-underline-offset:4px}a:focus-visible{outline:2px solid;outline-offset:5px}header{display:flex;justify-content:space-between;align-items:center;gap:20px;padding:22px 4.5vw;background:#111;color:white;font-size:12px;font-weight:700;letter-spacing:.06em}header a{text-decoration:none}header nav{display:flex;flex-wrap:wrap;gap:20px}.brand{display:flex;align-items:center;gap:12px}.brand img{width:30px;height:34px;object-fit:contain}main{width:91%;max-width:1250px;margin:65px auto 90px}h1{font-size:clamp(46px,8vw,112px);line-height:.95;letter-spacing:-.06em;margin:25px 0}main>.intro{max-width:650px;margin:28px 0 65px}.eyebrow,.date,.section-title{font-size:12px;letter-spacing:.08em}.eyebrow{font-weight:700;margin:0 0 12px}.section-title{font-weight:700;border-bottom:1px solid #aaa;padding-bottom:18px;margin:45px 0 0}.activity{display:grid;grid-template-columns:minmax(0, .8fr) minmax(0,1.2fr);gap:clamp(25px,5vw,75px);padding:36px 0;border-bottom:1px solid #aaa;align-items:start}.activity figure{margin:0}.activity img{display:block;max-width:100%;width:100%;height:auto;max-height:460px;object-fit:contain;object-position:top left}.activity h2{font-size:clamp(28px,3.5vw,48px);line-height:1.08;letter-spacing:-.04em;margin:16px 0 24px}.activity p{max-width:60ch}.venue,.date{color:#555}.artists{font-weight:700}.activity nav{display:flex;flex-wrap:wrap;gap:12px 24px;font-size:12px;font-weight:700;margin-top:30px}.activity nav a{padding:6px 0}footer{background:#111;color:white;padding:28px 4.5vw;display:flex;justify-content:space-between;flex-wrap:wrap;gap:18px;font-size:12px}@media(max-width:650px){header{align-items:flex-start;flex-wrap:wrap}header nav{gap:10px;font-size:10px}main{margin-top:40px}h1{font-size:14vw}.activity{grid-template-columns:1fr;gap:24px}.activity img{max-height:520px}.activity-copy p{font-size:16px}.intro{font-size:16px}}
</style></head><body><header><a class="brand" href="/#about"><img src="/assets/modular-friends-logo-white.png" alt=""><span>MODULAR FRIENDS</span></a><nav aria-label="Site navigation"><a href="/#about">ABOUT ↗</a><a href="/#events">EVENTS ↗</a><a href="/#upcoming">UPCOMING ↗</a></nav></header><main><p class="eyebrow">EXCHANGE / LEARNING / COMMUNITY</p><h1>WORKSHOPS<br>&amp; TALKS.</h1><p class="intro">Workshops and open conversations around modular synthesis, sound and creative practice. Explore our lectures, talks and community meetups.</p>'''+future_html+past_html+'''</main><footer><span>MODULAR FRIENDS / TBILISI</span><a href="https://luma.com/modularfriends">FOLLOW THE CALENDAR ↗</a><a href="mailto:mfmodularfriends@gmail.com">WORKSHOP ENQUIRIES ↗</a></footer></body></html>'''
    (ROOT/'workshops').mkdir(exist_ok=True)
    (ROOT/'workshops/index.html').write_text(html)
    (ROOT/'content/workshops-index.json').write_text(json.dumps({'activities':future+past},ensure_ascii=False,indent=2)+'\n')
    home=ROOT/'index.html'
    page=home.read_text()
    old='<article class="program-card"><span class="program-no">02 / EXCHANGE</span><h3>Workshops &amp; talks</h3><p>Workshops and open conversations around modular synthesis, sound and creative practice.</p></article>'
    new='<a class="program-card program-card-link" href="/workshops/"><span class="program-no">02 / EXCHANGE</span><h3>Workshops &amp; talks ↗</h3><p>Workshops and open conversations around modular synthesis, sound and creative practice.</p></a>'
    if old in page:page=page.replace(old,new,1)
    elif new not in page:raise ValueError('Workshops entry point changed; refusing blind replacement')
    home.write_text(page)
    return records

if __name__=='__main__':build()
