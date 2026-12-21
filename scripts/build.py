"""Generate committed, directly addressable GitHub Pages HTML. Standard library only."""
import json
from html import escape as e
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'content/company.json').read_text())
PHOTOS = json.loads((ROOT / 'content/photos.json').read_text()) if (ROOT / 'content/photos.json').exists() else {}
CREDENTIALS = json.loads((ROOT / 'content/credentials.json').read_text())
OFFICIAL = 'https://247protection.co.uk/'
PORTAL = 'https://protection.onuptick.com/login/'
EMAIL = 'mailto:enquiries@247protection.co.uk'
ICONS = {
 'fire':'<path d="M13 3c1 5-4 5-2 9 2-1 3-3 3-3 4 4 5 7 2 10-3 3-9 2-10-2-1-4 1-6 3-8 0 3 1 3 1 3-1-4 4-5 3-9Z"/>',
 'security':'<path d="m12 3 8 3v6c0 5-8 9-8 9s-8-4-8-9V6l8-3Z"/><path d="m8 12 3 3 5-6"/>',
 'life':'<path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6Z"/>',
 'maintenance':'<path d="M20 7a8 8 0 1 0 0 10M20 3v5h-5M12 7v5l3 2"/>',
 'arrow':'<path d="M5 12h14m-5-5 5 5-5 5"/>',
 'external':'<path d="M7 17 17 7M7 7h10v10"/>',
 'phone':'<path d="m6 3 4 5-3 3a16 16 0 0 0 6 6l3-3 5 4c-1 5-5 4-9 2S3 13 3 8c0-3 1-4 3-5Z"/>',
 'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/>',
 'people':'<circle cx="9" cy="7" r="3"/><path d="M3 21v-3a6 6 0 0 1 12 0v3M17 4a3 3 0 0 1 0 6M17 14a5 5 0 0 1 4 5v2"/>',
 'pin':'<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
 'building':'<path d="M4 21V3h12v18M16 10h4v11M8 7h4M8 11h4M8 15h4M8 21v-3h4v3"/>',
 'check':'<path d="m12 3 8 3v6c0 5-8 9-8 9s-8-4-8-9V6l8-3Z"/><path d="m8 12 3 3 5-6"/>',
 'news':'<path d="M4 3h16v18H4ZM8 7h8M8 11h8M8 15h8M8 18h5"/>'}
FOOTER_SOCIALS = (
 ('Facebook', 'https://www.facebook.com/247fsp', '<path fill="currentColor" d="M14.1 21v-8h2.7l.4-3.1h-3.1v-2c0-.9.3-1.5 1.6-1.5h1.7V3.6c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2.1H8v3.1h2.7v8z"/>'),
 ('Instagram', 'https://www.instagram.com/247_protection/?igsh=NWRqc3Rwa2VjNTF1#', '<g fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3.7" y="3.7" width="16.6" height="16.6" rx="4.6"/><circle cx="12" cy="12" r="3.6"/></g><circle cx="17.2" cy="6.8" r="1" fill="currentColor"/>'),
 ('LinkedIn', 'https://www.linkedin.com/company/247fsp/', '<path fill="currentColor" d="M5 9h3v10H5zm1.5-4.6a1.7 1.7 0 1 0 0 3.4 1.7 1.7 0 0 0 0-3.4zM10 9h2.9v1.4h.1a3.3 3.3 0 0 1 2.8-1.6c3 0 3.6 2 3.6 4.3V19h-3v-5.3c0-1.3 0-2.4-1.6-2.4s-1.8 1.2-1.8 2.3V19h-3z"/>'),
)
def footer_social_links():
 return ''.join(f'<a class="footer-social footer-social-{label.lower()}" href="{e(href)}" aria-label="24/7 Protection on {label}" title="{label}"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">{art}</svg></a>' for label, href, art in FOOTER_SOCIALS)

def icon(k):return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[k]}</svg>'
def prefix(route):return '../' * len(route.strip('/').split('/')) if route else './'
def url(route,to):return prefix(route)+to.strip('/')+('/' if to else '')
def internal(route,target,text,cls='text-link',anchor=''):
 return f'<a class="{cls}" href="{e(url(route,target)+anchor)}">{text}{icon("arrow")}</a>'
def service_slug(item):return item['url'].rstrip('/').rsplit('/',1)[-1]
def ext(href,text,cls='text-link'):return f'<a class="{cls}" href="{e(href)}">{text}{icon("external")}</a>'
def button(href,text,kind='primary'):return f'<a class="button {kind}" href="{e(href)}">{text}{icon("arrow")}</a>'
def intro(label,title,desc):
 eyebrow = f'<p class="eyebrow">{label}</p>' if label else ''
 return f'<div class="page-intro">{eyebrow}<h1>{title}</h1><p class="lead">{desc}</p></div>'
def crumb(route,items):return '<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="'+url(route,'')+'">Home</a></li>'+''.join(f'<li><a href="{url(route,path)}">{label}</a></li>' if path is not None else f'<li aria-current="page">{label}</li>' for path,label in items)+'</ol></nav>'
def photo_gallery(route,key):
 photos=PHOTOS.get(key,[])
 if not photos:return ''
 figures=[]
 for p in photos:
  credit=f'{e(p["author"])} · {e(p["license"])} · <a href="{url(route,"credits")}#{e(p["file"])}">Photo credits</a>' if p.get('license') else '' 
  anchor=f' id="{e(p["anchor"])}"' if p.get('anchor') else ''
  figures.append(f'<figure{anchor}><img src="{prefix(route)}assets/{e(p["file"])}" width="{p["width"]}" height="{p["height"]}" loading="lazy" decoding="async" alt="{e(p["alt"])}"><figcaption><strong>{e(p["caption"])}</strong><span>{e(p["context"])}</span>{f'<span class="photo-credit">{credit}</span>' if credit else ""}</figcaption></figure>')
 return '<div class="photo-grid">'+''.join(figures)+'</div>'
SITE_PHOTOS={
 'panel': ('Fire alarm panel installation','An engineer working beside a fire alarm panel and red cabling on site.'),
 'lift': ('Working at height','An engineer on a raised access platform beside exterior cable trays.'),
 'team': ('The team at work','Two engineers in high visibility clothing working on control equipment.'),
 'callpoint': ('Fitting a manual call point','An engineer working on a red fire alarm call point back box.'),
 'cable': ('Fire alarm cable routing','Red fire alarm cables following a bend through metal containment.'),
}
def site_gallery(route,title,photos,about_link=False):
 items=[]
 for name in photos:
  label,alt=SITE_PHOTOS[name]
  items.append(f'<figure class="site-photo site-photo-{name}"><img src="{prefix(route)}assets/on-site/{name}.webp" width="645" height="860" alt="{e(alt)}" loading="lazy" decoding="async"><figcaption>{e(label)}</figcaption></figure>')
 more=internal(route,'about','See more of the team on site',anchor='#on-site') if about_link else ''
 return f'<section class="on-site-gallery" id="on-site" aria-labelledby="on-site-title"><p class="eyebrow">24/7 on site</p><h2 id="on-site-title">{e(title)}</h2><div class="on-site-photos on-site-count-{len(photos)}">'+''.join(items)+f'</div>{more}</section>'

def directory_art(tone,studio):
 if studio:return f'<span class="studio-art studio-{tone}" aria-hidden="true"><span></span></span>'
 return f'<span class="category-icon">{icon(tone)}</span>'
def service_cards(route,maintenance=True,studio=False,maintenance_desc="Servicing, system takeovers and ongoing support."):
 cats=[*DATA['categories']]
 if maintenance:cats.append({'slug':'maintenance','tone':'maintenance','title':'Maintenance &amp; Monitoring','description':maintenance_desc})
 return '<div class="directory-grid">'+''.join(f'<a class="directory-card tone-{c["tone"]}" href="{url(route,"maintenance" if c["slug"]=="maintenance" else "services/"+c["slug"])}">{directory_art(c["tone"],studio)}<span class="card-content"><h2>{c["title"]}</h2><p>{e(c["description"])}</p></span><span class="card-arrow">{icon("arrow")}</span></a>' for c in cats)+'</div>'
def illustrated_service(route, item):
 slug=service_slug(item)
 title=e(item['title'])
 description=e(item['description'])
 return (f'<li><a class="illustrated-service" href="{url(route,route+"/"+slug)}" '
         f'aria-labelledby="service-{slug}" aria-describedby="summary-{slug}">'
         f'<div class="service-art" aria-hidden="true"><img src="{prefix(route)}assets/services/{slug}.webp" '
         f'width="320" height="240" alt="" loading="lazy" decoding="async"></div>'
         f'<div class="service-copy"><h3 id="service-{slug}">{title}</h3>'
         f'<p id="summary-{slug}">{description}</p></div>'
         f'<span class="service-arrow" aria-hidden="true">{icon("arrow")}</span></a></li>')
CATEGORY_TAB_ART={'fire':'fire-alarm-systems','security':'cctv-systems','life':'emergency-lighting'}
def service_subnav(route):
 tabs=[]
 for c in DATA['categories']:
  tone=c['tone']
  target='services/'+c['slug']
  current=' aria-current="page"' if route==target else ''
  tabs.append(f'<a class="tone-{tone}" href="{url(route,target)}"{current}>'
              f'<img src="{prefix(route)}assets/services/{CATEGORY_TAB_ART[tone]}.webp" width="320" height="240" alt="">'
              f'<span>{e(c["title"])}</span></a>')
 return '<nav class="category-nav studio-category-nav" aria-label="Service categories">'+''.join(tabs)+'</nav>'
def enquiry_button(route):
 return button(url(route,'contact')+'?from=enquiry#enquiry-options','Make an enquiry')
def cta(route,title='Not sure what your site needs?'):
 actions=enquiry_button(route)
 if not route:
  actions=f'<div class="home-enquiry-actions">{actions}{internal(route,"contact","Switching providers?",anchor="?from=enquiry#contact-switch")}</div>'
 return f'<aside class="enquiry-strip"><div><h2>{title}</h2><p>Talk to the team about your building and existing equipment.</p></div>{actions}</aside>'
SERVICE_DECISIONS={
 'cctv-systems': (
  ('What happens on a CCTV survey?', 'We’ll walk the site with you to find out what you need to see clearly. We’ll look at entrances, lighting and the areas that matter most, then discuss recording and who needs access to footage.'),
  ('Can we keep our existing cameras?', 'Often, yes. We’ll check the condition and compatibility of your cameras, cabling and recorder before recommending what can stay and what needs replacing.'),
 ),
 'fire-alarm-systems': (
  ('What happens on a fire alarm survey?', 'We’ll look at how the building is used and what equipment is already there. We’ll talk through whether you need a new installation, an extension or support for the system you have.'),
  ('Can we keep our existing fire alarm equipment?', 'We’ll check what’s in place before recommending a full replacement. What can stay depends on its condition, compatibility and what the building needs.'),
 ),
}
def service_decisions(slug):
 return '<section class="service-decisions" aria-labelledby="service-decisions-title"><h2 id="service-decisions-title">Before we start</h2><div class="service-decision-grid">'+''.join(f'<div><h3>{e(q)}</h3><p>{e(a)}</p></div>' for q,a in SERVICE_DECISIONS[slug])+'</div></section>'
def fire_job_snapshot(route):
 return f'''
<section class="project-snapshot" id="on-site" aria-labelledby="project-snapshot-title">
  <div>
    <p class="eyebrow">24/7 on site</p>
    <h2 id="project-snapshot-title">Fitting a fire alarm control panel</h2>
    <dl>
      <div><dt>The job</dt><dd>Install a fire alarm control panel and connect it to the site’s fire alarm cabling.</dd></div>
      <div><dt>What’s shown</dt><dd>A 24/7 engineer working at the panel during installation.</dd></div>
      <div><dt>What usually follows</dt><dd>Commissioning checks and a handover so the people responsible for the building know how to use and look after the system.</dd></div>
    </dl>
    {internal(route,'about','See more of the team on site',anchor='#on-site')}
  </div>
  <figure><img src="{prefix(route)}assets/on-site/panel.webp" width="645" height="860" alt="A 24/7 engineer working beside a fire alarm control panel during installation." loading="lazy" decoding="async"><figcaption>Fire alarm panel installation</figcaption></figure>
</section>'''
def credential_logo(route, card, lazy=True):
 loading=' loading="lazy" decoding="async"' if lazy else ''
 return f'<img src="{prefix(route)}assets/{card["image"]}" width="{card["width"]}" height="{card["height"]}" alt=""{loading}>'
def credential_cards(route):
 root='about/certifications/'
 cards=[]
 for c in CREDENTIALS:
  slug=c['slug']
  href=url(route,root+slug)
  arrow=f'<span class="explainer-arrow" aria-hidden="true">{icon("arrow")}</span>'
  if 'summary' in c:
   lead,last=c["card"].rsplit(" ",1)
   cards.append(f'<article class="credential-tile"><a href="{href}" class="explainer-card" aria-labelledby="credential-{slug}">{credential_logo(route,c)}<div><h3 id="credential-{slug}">{e(lead)} <span class="credential-heading-tail">{e(last)}{arrow}</span></h3><p>{e(c["summary"])}</p></div></a></article>')
  else:
   lead,last=c["card"].rsplit(" ",1)
   label=(f'{e(c["card"])}{arrow}' if slug=='fia' else f'{e(lead)} <span class="membership-tail">{e(last)}{arrow}</span>')
   cards.append(f'<li class="member-{slug}"><a href="{href}" class="explainer-card">{credential_logo(route,c)}<span class="membership-name">{label}</span></a></li>')
 return '<div class="credential-grid">' + ''.join(cards[:2]) + '</div><div class="industry-memberships membership-banners" id="industry-memberships"><h3>Industry &amp; community memberships</h3><ul>' + ''.join(cards[2:]) + '</ul></div>'
def shell(route,title,body,section='',tone='brand'):
 nav=''.join(f'<a href="{url(route,slug)}"'+(' aria-current="page"' if route==slug else ' aria-current="true"' if section==slug else '')+f'>{label}</a>' for slug,label in [('services','Services'),('maintenance','Maintenance'),('about','About'),('contact','Contact')])
 orbit_script=f'<script src="{prefix(route)}credentials-orbit.js?v=auto-loop" defer></script>'
 footer_orbit=(ROOT/'scripts/credentials-orbit.inc').read_text().strip().replace('credential-','footer-')
 studio_css=f'<link rel="stylesheet" href="{prefix(route)}home-studio.css?v=watermark-left">' if route in ('','services') else ''
 service_css=f'<link rel="stylesheet" href="{prefix(route)}service-sections.css?v=studio-tabs">' if route in {f'services/{c["slug"]}' for c in DATA['categories']} else ''
 contact_css=f'<link rel="stylesheet" href="{prefix(route)}contact-enquiries.css?v=project-and-switch">' if route=='contact' else ''
 service_journey_css=f'<link rel="stylesheet" href="{prefix(route)}service-journeys.css?v=survey">' if route in ('','services/electronic-security/cctv-systems','services/fire-safety/fire-alarm-systems') else ''
 site_photos_css=f'<link rel="stylesheet" href="{prefix(route)}site-photography.css?v=on-site">' if route in ('about','services/fire-safety','services/fire-safety/fire-alarm-systems') else ''
 maintenance_css=f'<link rel="stylesheet" href="{prefix(route)}maintenance-art.css?v=stand-in">' if route=='maintenance' else ''
 membership_css=f'<link rel="stylesheet" href="{prefix(route)}membership-banners.css?v=fia-oval">' if not route or route.startswith('about/certifications') else ''
 award_css='<link rel="stylesheet" href="./award-team.css?v=rose-repeat"><script src="./award-stars.js?v=rose-title" defer></script>' if not route else ''
 html=f'''<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex, nofollow"><meta name="theme-color" content="#ffffff"><meta name="description" content="24/7 Protection design preview. {e(title)} — fire safety, electronic security and life safety from Darwen across Lancashire."><title>{e(title)} | 24/7 Protection | Design preview</title><link rel="stylesheet" href="{prefix(route)}styles.css?v=auto-loop"><link rel="stylesheet" href="{prefix(route)}contact-rail.css?v=call-highlight">{studio_css}{service_css}{maintenance_css}{contact_css}{site_photos_css}{service_journey_css}{membership_css}{award_css}{orbit_script}<script src="{prefix(route)}site.js?v=menu-lines" defer></script></head><body class="tone-{tone}{' home-page' if not route else ''}"><a class="skip" href="#main">Skip to main content</a>
<div class="preview-bar"><div class="wrap"><span><span class="preview-dot" aria-hidden="true"></span> Design preview</span>{ext(OFFICIAL,'Company website','preview-link')}</div></div>
<div class="menu-backdrop" hidden aria-hidden="true"></div>
<header class="site-header"><div class="masthead"><div class="wrap header-main"><div class="masthead-brand"><a class="brand" href="{url(route,'')}" aria-label="24/7 Protection home"><img src="{prefix(route)}assets/247-logo.webp" width="1080" height="284" alt="24/7 Protection"></a><span class="masthead-location">Darwen <span aria-hidden="true">·</span> Lancashire</span></div><a class="portal-link" href="{e(PORTAL)}" aria-label="Customer portal on Uptick"><span class="masthead-uptick"><img src="{prefix(route)}assets/uptick-portal-mark.svg" width="20" height="22" alt=""></span><span class="masthead-portal-text">Customer portal<small>Uptick</small></span>{icon('external')}</a></div></div><div class="wrap navigation"><div class="nav-controls"><a class="button call-button" href="tel:+441254416247" aria-label="Call 01254 416247">{icon('phone')}<span>Call<span class="dock-call-number"> 01254 416247</span></span></a><a class="button dock-email" href="{e(EMAIL)}" aria-label="Email 24/7 Protection">{icon('mail')}Email</a><button class="menu-toggle" type="button" aria-expanded="false" aria-controls="main-menu" hidden>Menu <span class="menu-glyph" aria-hidden="true"><i></i><i></i><i></i><i></i></span></button></div><nav id="main-menu" aria-label="Main navigation">{nav}</nav></div></header>
<main id="main" class="wrap" tabindex="-1">{body}</main>
<footer class="site-footer" id="site-footer">{footer_orbit}<div class="wrap"><div class="footer-top"><div class="footer-brand"><a class="footer-home" href="{url(route,'')}"><img src="{prefix(route)}assets/247-logo.webp" width="1080" height="284" alt="24/7 Protection"></a><nav class="footer-socials" aria-label="Social media">{footer_social_links()}</nav></div><p>Wood Street, Darwen · Lancashire, BB3 1LS</p><a href="{url(route,'contact')}">Contact the team {icon('arrow')}</a></div><div class="footer-bottom"><p>24/7 Fire and Security Protection Ltd · Company no. 11264942</p><nav aria-label="Legal links"><a href="{url(route,'privacy')}">Privacy</a><a href="{url(route,'terms')}">Terms</a></nav></div></div></footer></body></html>'''
 target=ROOT / route / 'index.html' if route else ROOT/'index.html'
 target.parent.mkdir(parents=True,exist_ok=True);target.write_text(html)

# Keep service choices near the top; the home page now also introduces the people and credentials.
AWARD_ROUTE='about/news/red-rose-awards-2026'
home=intro('','Why you should be 24/7 protected','Keep people safe, protect your premises and reduce disruption when something goes wrong. Our Lancashire team designs, installs and maintains the systems you rely on.')
home+='<div class="home-proof"><span>24/7 Protection since 2018</span></div>'
home+='<section class="home-directory" id="choose-a-service" aria-label="Choose a service">'+service_cards('',studio=True)+'</section>'
home+='<section class="home-credentials home-section" aria-labelledby="home-credentials-title">'+(ROOT/'scripts/credentials-orbit.inc').read_text().strip()+'<h2 id="home-credentials-title">Credentials you can check.</h2><p>Fire safety registration and electronic security certification, with registration details and scheme scope.</p>'+credential_cards('')+'</section>'
home+=cta('','A new system, or a fresh start?')
home+='<section class="home-award home-section" id="home-award" aria-labelledby="home-award-title"><img class="award-winner-banner" src="assets/red-rose-award-2026.jpg" width="1024" height="307" loading="lazy" decoding="async" alt="Red Rose Awards 2026: Small Business Award winner"><div><div class="award-team-heading"><div><h2 id="home-award-title"><span>Small Business</span> <span>Award winner.</span></h2><p class="award-year">Red Rose Awards 2026</p></div><img class="award-team-photo" src="assets/red-rose-team-photo.webp" width="840" height="313" loading="lazy" decoding="async" alt="The 24/7 Protection team celebrating their Red Rose Awards 2026 Small Business win"></div><p>24/7 Fire and Security Protection was named the Small Business winner at the Lancashire Business View Red Rose Awards 2026.</p>'+internal('',AWARD_ROUTE,'Read about the award')+'</div></section>'
home+='<a class="about-skyline" id="about-banner" href="'+url('','about')+'" aria-labelledby="about-banner-title"><img class="about-skyline-art" src="assets/darwen-skyline.svg" width="174" height="90" alt="" decoding="async"><span class="about-skyline-copy"><span class="about-skyline-eyebrow">A team close to home</span><span class="about-skyline-line"><span class="about-skyline-title" id="about-banner-title">About 24/7 Protection</span><span class="about-skyline-arrow" aria-hidden="true">'+icon('arrow')+'</span></span></span></a>'
# Logo artwork mirrored from the company’s public Clients & Partners section.
HOME_CLIENT_LOGOS=[
 ('darwen-cricket','Darwen Cricket Club',317,146),
 ('pets-choice','Pets Choice',253,250),
 ('blackburn-youth-zone','Blackburn Youth Zone',288,192),
 ('st-wilfrids','St Wilfrid’s Church of England Academy',376,134),
 ('efl','English Football League',1000,600),
 ('blackburn-empire','Blackburn Empire Theatre',253,120),
]
home+='<section class="home-client-strip" id="clients-and-partners" aria-labelledby="client-strip-title"><h2 id="client-strip-title">Clients &amp; partners</h2><ul role="list">'+''.join(f'<li class="client-mark client-mark-{slug}"><img src="assets/clients/{slug}.webp" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{e(name)}"></li>' for slug,name,w,h in HOME_CLIENT_LOGOS)+'</ul></section>'
# Decorative stars celebrate the award; no aggregate-rating claim or structured data.
home+='<div class="home-award-stars" aria-hidden="true">'+''.join(f'<span class="award-star award-star-{i}"></span>' for i in range(1,6))+'</div>'
shell('', 'Fire & security in Lancashire',home,tone='brand')
route='services'
body=crumb(route,[(None,'Services')])+intro('Our services','Find the right protection.','Choose a service area to see how we can help your building.')
body+='<section class="services-directory" aria-label="Choose a service">'+service_cards(route,studio=True,maintenance_desc='Already have a system? Explore servicing, monitoring and taking over equipment installed by another provider.')+'<p class="studio-caption">Illustrative equipment images.</p></section>'
shell(route,'Services',body,section='services')
for c in DATA['categories']:
 route='services/'+c['slug']
 desc={'fire':'From identifying fire risks to installing and servicing the equipment that protects your building.','security':'Control access, identify incidents and protect your people and premises.','life':'Support evacuation, assistance calls and day-to-day care.'}[c['tone']]
 body=crumb(route,[('services','Services'),(None,c['title'])])+service_subnav(route)+intro(c['title'],{'fire':'Fire protection, from the first check.','security':'Security that fits your premises.','life':'Support when it matters most.'}[c['tone']],desc)
 body+='<section class="service-section" aria-labelledby="service-list-title"><div class="section-heading"><h2 id="service-list-title">'+c['title']+' services</h2><p>Choose a service to see what it covers.</p></div><ul class="service-list illustrated-services" role="list">'+''.join(illustrated_service(route,s) for s in c['services'])+'</ul></section>'
 dest='maintenance/fire-alarm-maintenance' if c['tone']=='fire' else 'maintenance'
 body+=f'<aside class="maintenance-link tone-maintenance"><span class="category-icon">{icon("maintenance")}</span><div><h2>{"Need fire alarm maintenance?" if c["tone"]=="fire" else "Looking for ongoing support?"}</h2><p>Servicing and takeover options for new and existing systems.</p></div>{button(url(route,dest),"Fire alarm maintenance" if c["tone"]=="fire" else "Maintenance &amp; Monitoring","secondary")}</aside>'
 body+=(site_gallery(route,'Fire safety work on site',('callpoint','cable'),about_link=True) if c['tone']=='fire' else photo_gallery(route,c['tone']))+cta(route)
 shell(route,c['title'],body,section='services',tone=c['tone'])
route='maintenance'
body=crumb(route,[(None,'Maintenance')])+intro('Maintenance &amp; Monitoring','Keep your protection working.','Scheduled servicing, monitoring and callout options. We can take over many systems installed by another provider.')
body+=f'<a class="feature-link" href="{url(route,"maintenance/fire-alarm-maintenance")}"><span class="maintenance-illustration" aria-hidden="true"><img src="{prefix(route)}assets/services/fire-alarm-systems.webp" width="320" height="240" alt=""></span><div><h2>Fire alarm maintenance</h2><p>Health checks, servicing and taking over an existing fire alarm.</p></div>{icon("arrow")}</a>'
body+='<section class="content-section"><h2>A new provider. Keep what works.</h2><p>We also support CCTV, intruder alarms, access control, emergency lighting, gates and barriers.</p><ol class="steps"><li><h3>Start with a free health check</h3><p>Check the existing equipment and review what needs attention.</p></li><li><h3>Make the handover simple</h3><p>The team handles the takeover and liaises with monitoring centres where required.</p></li><li><h3>Keep working equipment</h3><p>Retain working equipment where possible and upgrade the parts that need attention.</p></li><li><h3>Plan ongoing support</h3><p>Agree scheduled visits, monitoring and callout arrangements.</p></li></ol>'+internal(route,'contact','Ask about maintenance packages')+'</section>'
body+=f'<aside class="portal-panel"><div><h2>Already a customer?</h2><p>Uptick keeps asset-level test records, defects, reports and certificates together.</p></div>{ext(PORTAL,"Open customer portal","button secondary")}</aside>'+photo_gallery(route,'maintenance')
body+=f'<figure class="maintenance-moment" id="maintenance-stand-in"><img src="{prefix(route)}assets/on-site/maintenance-stand-in.webp" width="640" height="640" alt="A model skeleton posed beside a smoke detector testing pole." loading="lazy" decoding="async"><figcaption><span class="eyebrow">Behind the scenes</span><strong>Our stand-in for the day.</strong></figcaption></figure>'
body+=cta(route)
shell(route,'Maintenance & Monitoring',body,section='maintenance',tone='maintenance')
route='maintenance/fire-alarm-maintenance'
body=crumb(route,[('maintenance','Maintenance'),(None,'Fire alarm maintenance')])+intro('Fire alarm maintenance','Care for the system you rely on.','Servicing and support for existing fire alarm systems, including many systems installed by another provider.')
body+='<div class="reading-layout"><section><h2>Start with your existing system</h2><p>The team can check the condition of your equipment, review what needs attention and discuss a maintenance package for your premises.</p><h2>What happens next?</h2><ul class="plain-list"><li>A free system health check and a review of the equipment.</li><li>A handover, including liaison with monitoring centres where required.</li><li>Keep working equipment where possible; identify any upgrades needed.</li><li>Agree servicing visits, monitoring and callout arrangements.</li></ul></section><aside class="help-panel"><h2>Discuss your fire alarm</h2><p>Contact the team about your site, current equipment and the support you need.</p>'+enquiry_button(route)+'<a class="text-link" href="tel:+441254416247">Call 01254 416247</a></aside></div>'
body+='<div class="related-links">'+internal(route,'maintenance','Maintenance &amp; Monitoring')+internal(route,'services/fire-safety/fire-alarm-systems','Fire alarm systems')+'</div>'+photo_gallery(route,'fire')
shell(route,'Fire alarm maintenance',body,section='maintenance',tone='maintenance')
# Keep the full company introduction here; the homepage links into this directory.
ABOUT=[('team','Meet the team','Get to know the people behind 24/7 Protection.','people'),('coverage','Where we work','Lancashire, Manchester and parts of Yorkshire.','pin'),('sectors','Who we work with','Businesses, schools, healthcare premises and homes.','building'),('certifications','Certifications &amp; memberships','BAFE registered for fire safety and SSAIB certificated for electronic security. Check the scope.','check'),('news','News &amp; advice','Company updates and practical fire and security advice.','news'),('news/red-rose-awards-2026','Red Rose Awards 2026','Small Business Award winner. Read the story.','news')]
route='about'
body=crumb(route,[(None,'About')])+intro('Darwen · Lancashire','About 24/7 Protection','We’re a Darwen-based fire and security team, trading since 2018. We design, install and maintain systems across Lancashire, and can take over many systems installed by another provider.')
body+='<div class="home-about-links">'+button(url(route,'contact'),'Ask for a free system health check','secondary')+internal(route,'about/certifications','Check our credentials')+'</div>'
body+='<nav class="topic-grid" aria-label="Explore About">'+''.join(f'<a class="topic-link" href="{url(route,"about/"+slug)}">{icon(ico)}<div><h2>{name}</h2><p>{desc}</p></div>{icon("arrow")}</a>' for slug,name,desc,ico in ABOUT)+'</nav>'
body+='<section class="content-section" id="switching"><p class="eyebrow">Switching providers</p><h2>Keep the system. Change the support.</h2><ol class="steps"><li><h3>Start with a free health check</h3><p>Tell the team what you have. We’ll check the equipment and explain what needs attention.</p></li><li><h3>Keep what works</h3><p>We’ll look at what can stay, explain any recommended upgrades and help with the handover.</p></li><li><h3>Agree ongoing cover</h3><p>Choose servicing, monitoring and callout arrangements that fit your site.</p></li></ol>'+internal(route,'maintenance','See maintenance and takeover options')+'</section>'
body+='<section class="content-section community" id="community"><h2>We put time into our community</h2><p>In 2025, we supported local organisations including Darwen Youth Zone, Pendleside Hospice and Child Action North West through time or financial contributions. We also invest in apprenticeships and staff development.</p></section>'
body+=site_gallery(route,'Meet the team on site',('panel','team','lift'))
shell(route,'About',body,section='about')
route='about/team'
body=crumb(route,[('about','About'),(None,'Team')])+intro('Our team','The people behind your protection.','Meet the team at 24/7 Protection.')+photo_gallery(route,'team')
body+='<ul class="team-list">'+''.join(f'<li><h2>{e(p["name"])}</h2><p>{e(p["role"])}</p></li>' for p in DATA['team'])+'</ul>'+internal(route,'contact','Contact the team')
shell(route,'Meet the team',body,section='about')
route='about/coverage'
body=crumb(route,[('about','About'),(None,'Coverage')])+intro('Where we work','Rooted in Darwen. Working across the region.','Lancashire is our core patch, including Darwen, Blackburn, Burnley and Preston.')
body+='<div class="reading-layout"><section><h2>Across the wider region</h2><p>We also work in Manchester and parts of Yorkshire, including around Leeds, Bradford and Sheffield.</p>'+internal(route,'about/sectors','See the sectors we work with')+'</section><aside class="help-panel"><h2>Outside these areas?</h2><p>Talk to us about your site and the support you need.</p>'+button(url(route,'contact'),'Check your location')+'</aside></div>'
shell(route,'Coverage',body,section='about')
route='about/sectors'
body=crumb(route,[('about','About'),(None,'Sectors')])+intro('Who we work with','Different buildings. The same care.','From a local school to a manufacturing site, each package starts with the needs of the building.')
body+='<div class="sector-list">'+''.join(f'<article><h2>{s["title"]}</h2><p>{s["description"]}</p></article>' for s in DATA['sectors'])+'</div><section class="content-section"><h2>Clients &amp; partners featured by 24/7 Protection</h2><ul class="client-list">'+''.join(f'<li>{e(c)}</li>' for c in DATA['clients'])+'</ul></section>'+cta(route)
shell(route,'Sectors',body,section='about')
route='about/certifications'
body=crumb(route,[('about','About'),(None,'Certifications')])+intro('Certifications &amp; memberships','Professional standards. Published details.','The company lists BAFE registration for fire safety work and SSAIB certification for electronic security.')
body+='<section class="home-credentials credentials-index" aria-label="Certifications and memberships">'+credential_cards(route)+'</section>'
body+=internal(route,'','Back to the Home credentials',anchor='#home-credentials-title')
shell(route,'Certifications & memberships',body,section='about')
for card in CREDENTIALS:
 route='about/certifications/'+card['slug']
 title=e(card['title'])
 body=crumb(route,[('about','About'),('about/certifications','Certifications &amp; memberships'),(None,title)])
 body+='<div class="credential-detail credential-detail-'+card['slug']+'">'+intro(e(card['group']),title,e(card['lead']))+credential_logo(route,card,lazy=False)+'</div>'
 body+='<div class="credential-detail-sections">'
 for heading,key in [('What it is','what'),('Why it matters','why'),('What to check','check')]:
  body+=f'<section class="content-section"><h2>{heading}</h2><p>{e(card[key])}</p></section>'
 body+='</div><p class="credential-source">'+ext(card['source_url'],e(card['source']))+'</p>'
 body+=internal(route,'','Back to the home cards',anchor='#industry-memberships' if 'summary' not in card else '#home-credentials-title')
 shell(route,card['title'],body,section='about')
NEWS_NOTES = [
 ('winter-checks','Winter checks for fire and security systems','If notifications or faults change with the weather, note where and when it happens and tell your service provider. Ask about standby battery condition and whether cameras still give useful pictures after dark.'),
 ('cctv-coverage','When CCTV is not doing what you expect','A live picture does not always show that coverage is good. Review the view of the entrances and other areas the system is meant to cover. Changes to lighting, stock or the site layout can make an old setup less useful.'),
 ('cctv-footage','Making sure CCTV footage is available when needed','Ask the person responsible for CCTV to confirm that recorded footage can be found and exported when needed. Check that the date and time are useful and that the system retains footage in line with your site’s policy.'),
]
NEWS_TITLES = [('red-rose-awards-2026','Red Rose Awards 2026: Small Business winner')]+[(slug,title) for slug,title,_ in NEWS_NOTES]

route='about/news'
body=crumb(route,[('about','About'),(None,'News')])+intro('News &amp; advice','Worth knowing.','Checks, insights and practical advice on looking after fire and security systems.')
body+='<ul class="news-list">'+''.join(f'<li>{internal(route,AWARD_ROUTE if slug=="red-rose-awards-2026" else route, e(title),"news-link",anchor="" if slug=="red-rose-awards-2026" else "#"+slug)}</li>' for slug,title in NEWS_TITLES)+'</ul>'
for slug,title,copy in NEWS_NOTES:
 body+=f'<section class="content-section reading-copy" id="{slug}"><h2>{e(title)}</h2><p>{e(copy)}</p></section>'
shell(route,'News & advice',body,section='about')
route='contact'
body=crumb(route,[(None,'Contact')])+intro('Contact the team','Let’s talk about your site.','Starting a project or looking for someone to look after an existing system? Here’s how we can help.')
body+=f'''<div class="contact-paths" id="enquiry-options">
<section class="contact-path contact-path-project" aria-labelledby="contact-project">
  <div class="contact-path-icon">{icon('building')}</div>
  <div class="contact-path-copy">
    <h2 id="contact-project">Got a new project or install?</h2>
    <p>Tell us where the site is, what you need to protect and any deadlines you’re working to. We can arrange a survey, talk through your options and set out what we’d install and why.</p>
    {button(EMAIL+'?subject=New%20project%20or%20installation','Discuss your project','secondary')}
  </div>
</section>
<section class="contact-path contact-path-switch" aria-labelledby="contact-switch">
  <div class="contact-path-icon">{icon('maintenance')}</div>
  <div class="contact-path-copy">
    <h2 id="contact-switch">Ready to switch providers?</h2>
    <p>Start with a <strong>free system health check at your site</strong>. We’ll check what you already have, explain what can stay and flag anything that needs attention.</p>
    <p>If you decide to switch, we’ll help coordinate the handover, liaise with your monitoring centre where needed and agree your servicing plan with you.</p>
    {button(EMAIL+'?subject=Free%20system%20health%20check','Request a free health check','secondary')}
  </div>
</section>
</div>'''
body+='<div class="contact-grid"><section><h2>Enquiries</h2><a class="contact-number" href="tel:+441254416247">01254 416247</a><a class="email" href="mailto:enquiries@247protection.co.uk">enquiries@247protection.co.uk</a>'+button(EMAIL,'Email the team')+'<p class="form-note">The email button opens your own mail app. This preview does not collect enquiries.</p></section><section><h2>Find us</h2><address><strong>24/7 Fire and Security Protection Ltd</strong><br>Wood Street, Darwen<br>Lancashire, BB3 1LS</address>'+internal(route,'about/coverage','See where we work')+'</section></div>'
body+=f'<aside class="portal-panel"><div><h2>Customer portal</h2><p>Existing customers can sign in to Uptick for their records and reports.</p></div>{ext(PORTAL,"Sign in to Uptick","button secondary")}</aside><nav class="social-links" aria-label="Social media">'+ext('https://www.facebook.com/247fsp','Facebook')+ext('https://www.instagram.com/247_protection/','Instagram')+ext('https://www.linkedin.com/company/247fsp/','LinkedIn')+'</nav>'
shell(route,'Contact',body,section='contact')
route=AWARD_ROUTE
body=crumb(route,[('about','About'),('about/news','News'),(None,'Red Rose Awards 2026')])+intro('Red Rose Awards 2026','Small Business Award winner.','24/7 Fire and Security Protection won the Small Business Award at the 2026 Lancashire Business View Red Rose Awards.')
body+='<section class="home-award content-section"><div class="award-art"><img src="../../../assets/red-rose-award-2026.jpg" width="1024" height="307" alt="Red Rose Awards 2026 Small Business Award winner"></div><div><h2>Recognition for the Darwen team</h2><p>The award recognises the business and the people behind it. It is separate from the company’s fire and security certifications.</p><p class="form-note">Source: Red Rose Awards 2026 winners list, Small Business Award category.</p>'+internal(route,'about/team','Meet the team')+'</div></section>'
shell(route,'Red Rose Awards 2026',body,section='about')

SERVICE_NOTES = {
 'fire-risk-assessments': 'Tell us how the building is used, who uses it and whether anything has changed since the previous assessment.',
 'fire-alarm-systems': 'Tell us whether you need a new system, an extension or help looking after equipment already in place.',
 'fire-extinguishers': 'Share the type of premises, what equipment you already have and any changes to how the space is used.',
 'aspiration-systems': 'Tell us which areas need protection and what makes conventional detection difficult there.',
 'aov-systems': 'Let us know where the vents are, what controls them and whether this is a new installation or a service issue.',
 'access-control-and-door-entry-systems': 'Tell us which doors need control and how staff, visitors and contractors need to use them.',
 'intruder-alarm-systems': 'Tell us what you need to protect, how the premises are occupied and whether monitoring is already in place.',
 'cctv-systems': 'Tell us which areas and activities you need to see, how the site is lit and whether existing cameras will be kept.',
 'lockdown-systems': 'Tell us how your building already handles lockdown and which areas need to receive the alert.',
 'automatic-doors-gates-and-barriers': 'Tell us where the equipment is fitted, who uses it and whether you need installation or ongoing servicing.',
 'nurse-call-systems': 'Tell us about the rooms, resident or patient needs, and how staff should receive and acknowledge calls.',
 'disabled-refuge': 'Tell us where the refuge points and central control are, and whether you are planning a new installation or looking after an existing one.',
 'wc-alarms': 'Tell us how many accessible toilets there are and who needs to receive an assistance call.',
 'emergency-lighting': 'Share any existing records and let us know whether you need a new installation, a test visit or work on an existing system.',
}
for category in DATA['categories']:
 parent='services/'+category['slug']
 for item in category['services']:
  slug=service_slug(item)
  route=parent+'/'+slug
  title=e(item['title'])
  body=crumb(route,[('services','Services'),(parent,category['title']),(None,title)])
  body+=intro(category['title'],title,e(item['description']))
  if slug in SERVICE_DECISIONS:
   body+=service_decisions(slug)
  if slug=='cctv-systems':
   body+=f'<figure class="cctv-service-photo" id="on-site"><img src="{prefix(route)}assets/on-site/cctv-install.webp" width="840" height="558" loading="lazy" decoding="async" alt="An outdoor CCTV camera mounted beside a metal gate."><figcaption>Outdoor CCTV installed by 24/7 Protection.</figcaption></figure>'
  if slug=='fire-alarm-systems':
   body+=fire_job_snapshot(route)
  body+='<section class="content-section reading-copy"><h2>What to tell us</h2><p>'+e(SERVICE_NOTES[slug])+'</p>'+internal(route,parent,'Back to '+category['title'])+'</section>'
  body+=cta(route)
  shell(route,item['title'],body,section='services',tone=category['tone'])

route='privacy'
body=crumb(route,[(None,'Privacy')])+intro('Design preview','Privacy on this preview.','There are no accounts, analytics, tracking scripts or forms in this preview.')
body+='<section class="content-section reading-copy"><h2>Hosting and external services</h2><p>GitHub Pages hosts the preview and logs visitor IP addresses for security. The customer portal and social links open services with their own privacy notices. If you choose to email the team, your mail app handles the message.</p><p class="form-note">This is a note about the design preview, not the privacy notice for 24/7 Protection’s operational website.</p></section>'
shell(route,'Preview privacy',body)
route='terms'
body=crumb(route,[(None,'Terms')])+intro('Design preview','About this preview.','This site is a design preview, not a booking, payment or contracting service.')
body+='<section class="content-section reading-copy"><h2>Service information</h2><p>For scope, current availability and the terms that apply to a quote or contract, speak to the team. Equipment photos are illustrative.</p>'+internal(route,'contact','Contact the team')+'</section>'
shell(route,'Preview terms',body)
route='credits'
body=crumb(route,[(None,'Image credits')])+intro('Image credits','Credits for the images.','Some equipment photos are illustrative. Photos of work by 24/7 Protection are identified where they appear.')
unique={p['file']:p for entries in PHOTOS.values() for p in entries}
body+='<dl class="image-credits">'+''.join(f'<div id="{e(p["file"])}"><dt>{e(p["caption"])}</dt><dd>{e(p["author"])}{(" · "+ e(p["license"])) if p.get("license") else ""}</dd><dd>Source: {e(p["source"])}</dd>'+ (f'<dd>Licence: {e(p["license_url"])}</dd>' if p.get("license_url") else '')+'</div>' for p in unique.values())+'</dl>'
shell(route,'Image credits',body)
print('Built 37 static pages.')
