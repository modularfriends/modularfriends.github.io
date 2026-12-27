"""Render verified announcements. Never infer completion or artist credits."""
import json,re
from datetime import datetime,timezone
from html import escape
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
e=lambda value: escape(str(value or ''),quote=True)
def load(name): return json.loads((ROOT/name).read_text())
def save(name,data): (ROOT/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
def links(people): return ' × '.join(f'<a href="{e(p["url"])}">{e(p["name"])}</a>' for p in people)
def embed(v):
    if not re.fullmatch(r'[A-Za-z0-9_-]{11}',v['id']): raise ValueError('Invalid YouTube ID')
    return f'<div class="mf-video-frame"><iframe src="https://www.youtube-nocookie.com/embed/{v["id"]}?rel=0&amp;playsinline=1" title="{e(v["title"])} | Modular Friends" width="560" height="315" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>'
def replace(page,key,html):
    pattern=rf'<!-- MF:{key}:START -->.*?<!-- MF:{key}:END -->'
    page,count=re.subn(pattern,lambda _:f'<!-- MF:{key}:START -->{html}<!-- MF:{key}:END -->',page,flags=re.S)
    if count!=1: raise ValueError(f'Expected one {key} region, found {count}')
    return page


def cover_gallery(pinned):
    images=pinned.get('images',[])
    if len(images)<2:
        return f'<figure class="random-fridays-poster"><a href="{e(pinned["page"])}"><img src="{e(pinned["image"])}" alt="{e(pinned["image_alt"])}" width="1200" height="1200" loading="lazy"/></a></figure>'
    slides=''.join(f'<a class="mf-cover-slide" href="{e(img["src"])}" target="_blank" rel="noopener noreferrer" aria-label="Enlarge { "front cover" if i==0 else "back cover and tracklist" }"><img src="{e(img["src"])}" alt="{e(img["alt"])}" width="{int(img["width"])}" height="{int(img["height"])}" loading="lazy"/></a>' for i,img in enumerate(images))
    dots=''.join(f'<button type="button" data-cover-index="{i}" aria-label="Show { "front" if i==0 else "back" } cover" aria-pressed="{str(i==0).lower()}"><span></span></button>' for i in range(len(images)))
    return f'<figure class="random-fridays-poster mf-cover-carousel" aria-label="{e(pinned["title"])} artwork" aria-roledescription="carousel"><div class="mf-cover-track" tabindex="0" aria-label="Album covers — scroll or use arrow keys">{slides}</div><figcaption class="mf-cover-controls" hidden><button type="button" data-cover-step="-1" aria-label="Previous cover">←</button><span class="mf-cover-dots">{dots}</span><span class="mf-cover-status" aria-live="polite">FRONT / 1 OF {len(images)}</span><button type="button" data-cover-step="1" aria-label="Next cover">→</button></figcaption></figure>'

def build(now=None):
    now=now or datetime.now(timezone.utc)
    data=load('content/site-updates.json'); archive=load('content/event-archive.json')
    changed=False; lifecycle_changed=False
    for item in data['events']:
        # An elapsed listing moves to the date-based archive without waiting for
        # another manual approval. This does not assert documentary proof of a show.
        if item['status']=='upcoming' and datetime.fromisoformat(item['ends_at'])<=now:
            item['status']='archived'
            item['archive_basis']='scheduled_listing_elapsed'
            lifecycle_changed=True
        if item['status']=='archived':
            if (not item.get('completion_confirmed') and item.get('archive_basis')!='scheduled_listing_elapsed') or datetime.fromisoformat(item['ends_at'])>now:
                raise ValueError('Archiving requires completion confirmation or an elapsed listing, and cannot precede its cutoff')
            sources=[{'label':label,'url':item[key]} for label,key in [('Event details','page'),('Luma','luma'),('Resident Advisor','ra'),('Registration','registration_url')] if item.get(key)]
            record=dict(id=item['id'],title=item['title'],date=item['date'],date_label=item['date_label'],venue=item['venue'],artists=item.get('artists',''),visuals=item.get('visuals',''),description=item['description']+' '+item['support'],description_full_en=item.get('description_full_en',item['description']),image=item['image'],image_kind='Original event poster',sources=sources,verification_notes=item.get('verification_notes',''),archive_basis=item.get('archive_basis','completion_confirmed'),media_folder=item.get('media_folder',''))
            existing=next((i for i,x in enumerate(archive['events']) if x['id']==item['id']),None)
            # Preserve learning classification when records enter the past archive.
            for key in ('learning_categories','learning_activities'):
                if key in item:record[key]=item[key]
            if existing is None: archive['events'].append(record);changed=True
            else:
                for key in ('learning_categories','learning_activities'):
                    if key in item and archive['events'][existing].get(key)!=item[key]:
                        archive['events'][existing][key]=item[key];changed=True
            # Preserve all subsequently supplied historical media/credits.
    if lifecycle_changed: save('content/site-updates.json',data)
    if changed:
        archive['events'].sort(key=lambda x:x.get('date') or '',reverse=True);archive['updated']=now.date().isoformat();save('content/event-archive.json',archive)
    upcoming=sorted((x for x in data['events'] if x['status']=='upcoming' and datetime.fromisoformat(x['ends_at'])>now),key=lambda x:x['starts_at'])
    cards=[];tickets=[]
    for item in upcoming:
        img=f'<img src="{e(item["image"])}" alt="{e(item["title"])} — original event poster" width="1080" height="1350" loading="lazy"/>'
        copy=f'<h3>{e(item["title"])}</h3><p><time datetime="{e(item["starts_at"])}">{e(item["date_label"])}</time></p><p>{e(item["venue"])}</p><p>{e(item["description"])}</p>'
        registration_url=item.get('registration_url',item['luma'])
        registration_label=item.get('registration_label','FREE REGISTRATION')
        category=item.get('category','COMMUNITY & JAM SESSION')
        entry_label=item.get('entry_label','FREE ENTRY / VOLUNTARY DONATIONS')
        ticket_notice=item.get('ticket_notice','All donations support Modular Friends.')
        actions=f'<a href="{e(registration_url)}">{e(registration_label)} ↗</a><a href="{e(item["page"])}">EVENT DETAILS ↗</a>'
        cards.append(f'<article class="upcoming-event-layout" data-event-end="{e(item["ends_at"])}"><figure class="random-fridays-poster"><a href="{e(item["page"])}">{img}</a></figure><div class="upcoming-card"><small>{e(category)}</small>{copy}<p>{e(item["support"])}</p><div class="upcoming-links">{actions}</div></div></article>')
        tickets.append(f'<div class="mf-ticket-event" data-event-end="{e(item["ends_at"])}"><a class="mf-ticket-poster" href="{e(item["page"])}">{img}</a><div>{copy}<p><strong>{e(entry_label)}</strong></p><p>{e(ticket_notice)}</p><a class="button" href="{e(registration_url)}">{e(registration_label)} ↗</a></div></div>')
    pinned=data.get('pinned_news')
    pinned_card=''
    if pinned:
        artwork=' / '.join(f'<a href="{e(x["url"])}">{e(x["name"])} ↗</a>' for x in pinned['artwork'])
        actions=''.join(f'<a href="{e(x["url"])}">{e(x["label"])} ↗</a>' for x in pinned['actions'])
        pinned_card=f'<article id="{e(pinned["id"])}" class="upcoming-event-layout mf-pinned-news" data-news-pin="true">{cover_gallery(pinned)}<div class="upcoming-card"><small>{e(pinned["label"])}</small><h3><a href="{e(pinned["page"])}">{e(pinned["title"])}</a></h3><p>{e(pinned["description"])}</p><p>{e(pinned["artists"])}</p><p>Mastered by {e(pinned["mastering"])}<br/>Artwork by {artwork}</p><div class="upcoming-links">{actions}</div></div></article>'
    v=data['current_video']; seen=set(); history=[]
    for video in [v]+data['videos']:
        if video['id'] not in seen: history.append(video);seen.add(video['id'])
    if history!=data['videos']: data['videos']=history;save('content/site-updates.json',data)
    watch=f'https://www.youtube.com/watch?v={v["id"]}'
    def video_card(video, index):
        title_id=f'latest-release-title-{index}'
        partner=video.get('partner')
        partner_copy=f'<p class="upcoming-release-credits">LIVE FROM — <a href="{e(partner["url"])}">{e(partner["name"])}</a></p>' if partner else ''
        return f'<article class="upcoming-release" aria-labelledby="{title_id}">{embed(video)}<div class="upcoming-release-copy"><p class="upcoming-release-label">NEW VIDEO / OUT NOW</p><h3 id="{title_id}">{e(video["title"])}</h3><p>{e(video["description"])}</p><p class="upcoming-release-credits">VISUALS — {links(video["visuals"])}<br/>SOUND — {links(video["sound"])}</p>{partner_copy}<a class="upcoming-release-watch" href="https://www.youtube.com/watch?v={e(video["id"])}">WATCH ON YOUTUBE ↗</a></div></article>'
    featured=''.join(video_card(video,i) for i,video in enumerate(history[:2]))
    empty=f'<div id="upcomingEmpty" class="mf-event-placeholder"{ " hidden" if cards else ""}><h3>Next announcement coming soon.</h3><p>Follow our calendar for the next gathering.</p></div>'
    section=f'<section class="upcoming" id="upcoming"><div class="container"><div class="section-tag"><span>003 / UPCOMING</span><span>EVENTS &amp; LATEST NEWS</span></div><div class="upcoming-intro"><h2>UPCOMING.</h2><p>New videos, community news and upcoming gatherings — the latest from Modular Friends.</p></div><div class="mf-news-events"><div id="upcomingEventList" class="mf-featured-news-grid" aria-live="polite">{pinned_card}{"".join(cards)}{empty}</div></div><div class="mf-new-videos" id="new-videos"><h3 class="mf-new-videos-heading">NEW VIDEOS.</h3><div class="mf-news-grid">{featured}</div></div><div class="upcoming-empty upcoming-calendar"><span aria-hidden="true" class="status-dot"></span><div><h3>STAY IN THE LOOP.</h3><p>Follow our official calendar for live performances, community gatherings, workshops and new announcements.</p></div><a href="{e(data["calendar"])}" target="_blank" rel="noopener noreferrer">FOLLOW THE CALENDAR ↗</a></div></div></section>'
    page=replace((ROOT/'index.html').read_text(),'UPCOMING',section);(ROOT/'index.html').write_text(page)
    ticket=f'<article class="panel dark" id="tickets"><small>LIVE / TICKETS</small><h3>TICKETS.</h3>{"".join(tickets)}<div data-ticket-empty{ " hidden" if tickets else ""}><p>No event tickets are currently on sale.</p><p>Follow our calendar for upcoming live performances and new announcements.</p><a class="button" href="{e(data["calendar"])}" data-mf-calendar-link>FOLLOW THE CALENDAR ↗</a></div></article>'
    videos=''.join(f'<li><a href="https://www.youtube.com/watch?v={e(x["id"])}">{e(x["title"])}</a></li>' for x in history[2:])
    latest='<div class="mf-latest-videos" id="latest-video">'+''.join(f'<figure class="mf-latest-video"><figcaption>NEW VIDEO / OUT NOW</figcaption>{embed(video)}<h4>{e(video["title"])}</h4><p>Visuals: {links(video["visuals"])}<br/>Sound: {links(video["sound"])}</p><a class="mf-youtube-link" href="https://www.youtube.com/watch?v={e(video["id"])}">WATCH ON YOUTUBE ↗</a></figure>' for video in history[:2])+f'</div><ul class="mf-previous-videos">{videos}</ul>'
    page=replace((ROOT/'shop.html').read_text(),'TICKETS',ticket);page=replace(page,'VIDEO',latest);(ROOT/'shop.html').write_text(page)
    # Learning pages share the same source records and lifecycle clock.
    import runpy
    runpy.run_path(str(ROOT/'scripts/build-workshops.py'))['build'](now=now)
if __name__=='__main__': build()



