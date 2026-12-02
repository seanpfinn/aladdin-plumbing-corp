import json, re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / 'src'
SITE = sys.argv[1] if len(sys.argv) > 1 else 'https://aladdin-plumbing-corp.vercel.app'
CDN = 'https://www.aladdinplumbingcorp.com/wp-content/uploads/'

FAQ = [
 ("Do you handle emergencies after hours?", "Yes. If the office is closed, our live answering service takes your call 24 hours a day and sends the message to us right away, and we respond on a priority basis. For an emergency, call (718) 783-4621 rather than booking online."),
 ("What areas do you serve?", "We're based in Park Slope and work across Brooklyn, Queens, Manhattan and Nassau County, for homeowners, buildings and businesses."),
 ("Can I book an appointment online?", "Yes, for service and repair work, Monday through Friday between 8:30 AM and 4:00 PM. Please book at least 48 hours ahead; we confirm every appointment by phone or email within 24 hours. Saturday visits, estimates and special appointments are booked by phone."),
 ("Do you work weekends?", "Saturdays by schedule and Sundays by appointment. Call the office to set it up."),
 ("Do you still work on old steam systems?", "It's a specialty. Randy Gitli is an expert in steam, hot-water and radiant heating, and David Holder has led our steam boiler installs and re-piping since 1999."),
 ("What's in a Wish plan?", "Every plan includes a yearly check-up of your whole plumbing system: faucets, toilets, exposed lines, your water meter and water heater. Higher plans add a fixture snaking, a leak detection call, a sewer camera inspection or a repair, and 5%, 10% or 15% off service calls."),
 ("Is financing available?", "Yes. Financing for larger plumbing and heating work is available through a third party. Ask us about it when you call."),
]

def faq_html():
    out = []
    for q, a in FAQ:
        out.append(f'      <details><summary>{q}</summary><p>{a}</p></details>')
    return '\n'.join(out)

def wisp(n):
    paths = []
    for i in range(n):
        x = 14 + i*18
        paths.append(f'<path d="M{x} 54C{x-8} 44 {x+8} 36 {x} 26S{x+6} 10 {x+2} 2" fill="none" stroke="#F2B705" stroke-width="3" stroke-linecap="round" opacity="{1-i*0.18:.2f}"/>')
    w = 14 + n*18
    return f'<svg viewBox="0 0 {w} 56" width="{w}" height="56">' + ''.join(paths) + '</svg>'

def jsonld():
    faq = [{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]
    g = {"@context":"https://schema.org","@graph":[
      {"@type":"WebSite","@id":SITE+"/#website","url":SITE+"/","name":"Aladdin Plumbing Corp.","inLanguage":"en-US"},
      {"@type":"WebPage","@id":SITE+"/#webpage","url":SITE+"/","name":"Aladdin Plumbing Corp. | Brownstone Plumbing & Heating, Park Slope, Brooklyn","isPartOf":{"@id":SITE+"/#website"},"about":{"@id":SITE+"/#business"},"primaryImageOfPage":{"@id":SITE+"/#ogimage"},"video":{"@id":SITE+"/#ogvideo"}},
      {"@type":"ImageObject","@id":SITE+"/#ogimage","url":SITE+"/og/og-image.jpg","contentUrl":SITE+"/og/og-image.jpg","width":1200,"height":630,"caption":"A Brooklyn brownstone in cross-section with gold smoke from a genie lamp traveling through its copper heating pipes."},
      {"@type":"VideoObject","@id":SITE+"/#ogvideo","name":"Aladdin Plumbing Corp. — Your wish of quality is granted.","description":"A brownstone cross-section: a wish from the genie lamp in the cellar travels from the boiler up the riser to every radiator.","thumbnailUrl":SITE+"/og/og-image.jpg","contentUrl":SITE+"/og/og-video.mp4","uploadDate":"2026-12-01","duration":"PT8S","width":1200,"height":630},
      {"@type":"Plumber","@id":SITE+"/#business","name":"Aladdin Plumbing Corp.","url":SITE+"/","logo":SITE+"/logo.svg","image":SITE+"/og/og-image.jpg","telephone":"+1-718-783-4621","foundingDate":"1976","slogan":"Your wish of quality is granted.",
       "founder":{"@type":"Person","name":"Gerald Gitli"},
       "address":{"@type":"PostalAddress","addressLocality":"Brooklyn","addressRegion":"NY","addressCountry":"US"},
       "areaServed":[{"@type":"City","name":"Brooklyn"},{"@type":"City","name":"Queens"},{"@type":"City","name":"Manhattan"},{"@type":"AdministrativeArea","name":"Nassau County"}],
       "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"16:30"}],
       "memberOf":{"@type":"Organization","name":"Master Plumbers Council of the City of New York","url":"http://www.nycmpc.org"},
       "hasMap":"https://www.google.com/maps/search/?api=1&query=Aladdin+Plumbing+Corp.+Brooklyn",
       "hasOfferCatalog":{"@type":"OfferCatalog","name":"Plumbing, heating and cooling","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":n}} for n in ["Steam and hot-water heating","Radiant floor heating","Boiler installation and repair","Water heaters","Leak detection and repair","Drain cleaning","Brownstone renovations and re-piping","Central air conditioning","Local Law 152 gas piping inspections","Backflow testing"]]+[
          {"@type":"Offer","name":"‘One Wish’ plumbing service plan","price":"275","priceCurrency":"USD"},
          {"@type":"Offer","name":"‘Two Wishes’ plumbing service plan","price":"375","priceCurrency":"USD"},
          {"@type":"Offer","name":"‘Three Wishes’ plumbing service plan","price":"575","priceCurrency":"USD"}]},
       "sameAs":["https://www.facebook.com/AladdinPlumbing/","https://twitter.com/AladdinCorp","https://www.youtube.com/user/aladdinplumbingcorp","https://www.yelp.com/biz/aladdin-plumbing-corp-brooklyn"]},
      {"@type":"FAQPage","@id":SITE+"/#faq","mainEntity":faq}
    ]}
    s = json.dumps(g, ensure_ascii=False, separators=(',',':'))
    json.loads(s)
    return s.replace('</', '<\\/')

house = (SRC/'house.svg').read_text()
wishjs = (SRC/'wish.js').read_text()
t = (SRC/'template.html').read_text()
for k, v in {'{{HOUSE}}':house, '{{WISHJS}}':wishjs, '{{FAQHTML}}':faq_html(), '{{JSONLD}}':jsonld(),
             '{{WISP1}}':wisp(1), '{{WISP2}}':wisp(2), '{{WISP3}}':wisp(3), '{{CDN}}':CDN, '{{SITE}}':SITE}.items():
    assert k in t, k
    t = t.replace(k, v)
assert '{{' not in t
(ROOT/'index.html').write_text(t)
# OG composition
og = (SRC/'og-video.html').read_text() if (SRC/'og-video.html').exists() else None
if og:
    og = og.replace('{{HOUSE}}', house).replace('{{WISHJS}}', wishjs)
    (ROOT/'og').mkdir(exist_ok=True)
    (ROOT/'og'/'og-video.html').write_text(og)
print('built', len(t))
