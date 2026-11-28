import json, os, html
OUT = "/home/claude/yashtrivedi.ae"
BASE = "https://www.yashtrivedi.ae"
TODAY = "2026-11-28"
IMG = BASE + "/assets/yash-trivedi-mortgage-advisor-dubai.jpg"
CO = "https://youaemortgages.com"

PRESS = [
 ("Gulf News","Feature","YOUAE Mortgages introduces Mr Mortgage — the UAE's first mortgage AI avatar","https://gulfnews.com/business/corporate-news/youae-mortgages-introduces-mr-mortgage-uaes-first-mortgage-ai-avatar-1.1706601705136",None),
 ("Khaleej Times","Interview","In conversation with Yash Trivedi, Founder & CEO of YOUAE Mortgages","https://www.khaleejtimes.com/supplements/conversation-with-yash-trivedi-founder-ceo-youae-mortgages",None),
 ("Yahoo Finance","Feature","YOUAE Mortgages launches its UAE mortgage calculator","https://finance.yahoo.com/news/youae-mortgages-launches-mortgage-calculator-142500960.html",None),
 ("Gulf News","Feature","YOUAE unveils next-gen AI avatar: Meet Mr Mortgage","https://gulfnews.com/gn-focus/company-news/youae-mortgages-unveils-next-gen-ai-avatar-meet-mr-mortgage-1.500113473",None),
 ("Khaleej Times","Feature","YOUAE introduces Mr Mortgage, the UAE's first mortgage AI avatar","https://www.khaleejtimes.com/kt-network/youae-mortgages-introduces-mr-mortgage-uaes-first-mortgage-ai-avatar",None),
 ("The National","Commentary","UAE home ownership now affordable for residents earning up to Dh20,000 a month","https://www.thenationalnews.com/business/money/2025/12/20/uae-home-ownership-now-affordable-for-residents-earning-up-to-dh20000-a-month/","2025-12-20"),
 ("The National","Commentary","Interest-rate cuts set to boost affordability of UAE's mid-segment homes","https://www.thenationalnews.com/business/money/2024/09/03/interest-rate-cuts-set-to-increase-affordability-of-uaes-small-to-mid-segment-homes/","2024-09-03"),
 ("The National","Commentary","UAE property mortgages: the fees buyers need to know","https://www.thenationalnews.com/business/property/2025/01/25/uae-property-mortgages-fees/","2025-01-25"),
 ("Gulf News","Commentary","Are mortgages getting tougher for Dubai property buyers?","https://gulfnews.com/business/property/are-mortgages-getting-tougher-for-dubai-property-buyers-1.500021880",None),
 ("Gulf News","Commentary","Should UAE property owners with mortgages choose refinancing in 2025?","https://gulfnews.com/business/property/should-uae-property-owners-with-mortgages-choose-refinancing-in-2025-1.1734665969817",None),
 ("Gulf News","Commentary","US interest-rate cut: UAE residents with loans get instant relief","https://gulfnews.com/business/banking/us--interest-rate-cut-uae-residents-businesses-with-loans-get-instant-relief-1.1726716929393",None),
 ("Gulf News","Commentary","Dubai's first-time home buyers start getting discounts","https://gulfnews.com/business/property/dubais-first-time-home-buyers-start-getting-discounts-best-time-to-invest-1.500243395",None),
 ("REM Times","Commentary","The UAE's most investable communities in 2025: broker insights","https://www.remtimes.com/blogs/features/the-uaes-most-investable-communities-in-2025-insights-from-brokers.php",None),
]

SAMEAS = [
 "https://www.linkedin.com/in/yash-trivedi-04594587",
 "https://www.instagram.com/yash_mr.mortgage/",
 CO + "/",
]
CO_SAMEAS = [
 "https://www.instagram.com/youae_mortgages",
 "https://www.facebook.com/share/qrWPFmtfA5C1cxa7/",
 "https://youtube.com/@youaemortgages",
]

ORG = {
 "@type": "FinancialService",
 "@id": CO + "/#organization",
 "name": "YOUAE Mortgages",
 "url": CO + "/",
 "foundingDate": "2022",
 "founder": {"@id": BASE + "/#person"},
 "description": "Boutique mortgage advisory firm in Dubai giving personalised mortgage advice across the UAE. Holds a mortgage broking licence.",
 "telephone": "+971-800-667842437",
 "email": "info@youaemortgages.com",
 "slogan": "Where we put YOU first",
 "areaServed": [{"@type": "City", "name": "Dubai"}, {"@type": "City", "name": "Abu Dhabi"}, {"@type": "Country", "name": "United Arab Emirates"}],
 "address": {"@type": "PostalAddress", "addressLocality": "Dubai", "addressCountry": "AE"},
 "sameAs": CO_SAMEAS,
}

PERSON = {
 "@type": "Person",
 "@id": BASE + "/#person",
 "name": "Yash Trivedi",
 "alternateName": ["Mr. Mortgage", "Mr Mortgage"],
 "url": BASE + "/",
 "image": IMG,
 "jobTitle": "Mortgage Advisor; Founder & CEO, YOUAE Mortgages",
 "description": "Dubai-based mortgage advisor and Founder & CEO of YOUAE Mortgages, known in the UAE market as Mr. Mortgage. In UAE mortgages since 2014; previously at HSBC and Mashreq Bank. YOUAE Mortgages has disbursed over AED 2.5 billion in mortgages.",
 "worksFor": {"@id": CO + "/#organization"},
 "founder": {"@id": CO + "/#organization"},
 "birthPlace": {"@type": "City", "name": "Mumbai", "address": {"@type": "PostalAddress", "addressCountry": "IN"}},
 "homeLocation": {"@type": "City", "name": "Dubai", "address": {"@type": "PostalAddress", "addressCountry": "AE"}},
 "workLocation": {"@type": "City", "name": "Dubai"},
 "hasOccupation": {"@type": "Occupation", "name": "Mortgage advisor", "occupationLocation": [{"@type": "City", "name": "Dubai"}, {"@type": "City", "name": "Abu Dhabi"}]},
 "knowsAbout": ["UAE mortgages", "Dubai mortgages", "Abu Dhabi mortgages", "Expat mortgages", "Non-resident mortgages", "Mortgage refinancing and buyouts", "Equity release", "Commercial property finance", "Off-plan handover payments", "UAE bank mortgage rates"],
 "knowsLanguage": ["English", "Hindi"],
 "sameAs": SAMEAS,
 "subjectOf": [{"@type": "NewsArticle", "headline": t, "url": u, "publisher": {"@type": "Organization", "name": s}} for s, k, t, u, d in PRESS],
}

def ld(*nodes):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": list(nodes)}, ensure_ascii=False, indent=1) + "</script>"

def crumbs(name, path):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Yash Trivedi", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": BASE + path}]}

WEBSITE = {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": "Yash Trivedi — Mortgage Advisor, Dubai & UAE", "publisher": {"@id": BASE + "/#person"}, "inLanguage": "en"}

NAV = [("/", "Home"), ("/about/", "About"), ("/press/", "Press"), ("/faq/", "FAQ")]

def page(path, title, desc, body, graph, ogtype="website"):
    nav = "".join(f'<li><a href="{p}"' + (' aria-current="page"' if p == path else "") + f'>{n}</a></li>' for p, n in NAV)
    url = BASE + path
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="author" content="Yash Trivedi">
<meta name="theme-color" content="#101014">
<meta property="og:type" content="{ogtype}">
<meta property="og:site_name" content="Yash Trivedi">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{IMG}">
<meta property="og:image:width" content="1066">
<meta property="og:image:height" content="1599">
<meta property="og:image:alt" content="Yash Trivedi, mortgage advisor in Dubai, UAE">
<meta property="og:locale" content="en_AE">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{IMG}">
<link rel="alternate" type="text/plain" href="{BASE}/llms.txt" title="LLM summary">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;600&family=Space+Grotesk:wght@500;600&display=swap">
<link rel="stylesheet" href="/assets/site.css">
{ld(*graph)}
</head>
<body>
<header class="top"><div class="wrap"><a class="brand" href="/">Yash Trivedi<span>.</span></a><nav aria-label="Main"><ul>{nav}</ul></nav></div></header>
<main>
{body}
</main>
<footer><div class="wrap">
<div>© 2026 Yash Trivedi · Mortgage Advisor · Founder &amp; CEO, <a href="{CO}/">YOUAE Mortgages</a> · Dubai, UAE<br><span class="muted">YOUAE Mortgages holds a mortgage broking licence. Mortgage approval is subject to bank eligibility criteria.</span></div>
<div><a href="/about/">About</a> · <a href="/press/">Press</a> · <a href="/faq/">FAQ</a> · <a href="/client-stories/">Client stories</a> · <a href="/guides/">Mortgage guides</a></div>
</div></footer>
</body>
</html>
"""
    d = os.path.join(OUT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w") as f:
        f.write(doc)

CONTACT = f"""<section id="contact"><div class="wrap contact">
<div><p class="eyebrow">Let's talk</p><h2>Tell me about the property. I'll tell you exactly what's possible.</h2>
<p>A free consultation gets you an honest read on your eligibility, your real budget and the sharpest lender for your situation — usually within one conversation. No obligation, no pressure.</p>
<div class="cta"><a class="btn primary" href="{CO}/get-started-with-mortgage/">Book a Free Consultation</a><a class="btn" href="/yash-trivedi.vcf">Save My Contact</a></div>
<div class="social"><a href="https://www.linkedin.com/in/yash-trivedi-04594587" rel="me">LinkedIn</a><a href="https://www.instagram.com/yash_mr.mortgage/" rel="me">Instagram</a><a href="https://www.instagram.com/youae_mortgages">YOUAE Instagram</a><a href="https://www.facebook.com/share/qrWPFmtfA5C1cxa7/">Facebook</a><a href="https://youtube.com/@youaemortgages">YouTube</a></div></div>
<dl><dt>Personal</dt><dd><a href="tel:+971553174242">+971 55 317 4242</a></dd>
<dt>WhatsApp</dt><dd><a href="https://wa.me/971553174242">+971 55 317 4242</a></dd>
<dt>Work</dt><dd><a href="tel:+971585996823">+971 58 599 6823</a></dd>
<dt>Toll-free</dt><dd><a href="tel:800667842437">800-MORTGAGES</a></dd>
<dt>Email</dt><dd><a href="mailto:info@youaemortgages.com">info@youaemortgages.com</a></dd>
<dt>Serving</dt><dd>Dubai, Abu Dhabi &amp; buyers across the UAE and overseas</dd></dl>
</div></section>"""

SERVICES = [
 ("Residential home loans", "Salaried or self-employed — matched to your income, residency and plans, across 17+ UAE lenders, in Dubai and Abu Dhabi.", "/guides/dubai-mortgage-advisor/"),
 ("Expat &amp; non-resident mortgages", "Buy UAE property as an expat or from overseas, with lenders who understand foreign and overseas income.", "/guides/non-resident-mortgage-uae/"),
 ("First-time buyers", "From “can I even get approved?” to keys in hand — explained step by step, no jargon.", "/guides/dubai-mortgage-costs-borrowing/"),
 ("Buyouts, balance transfers &amp; equity release", "If your rate was set years ago, switching banks could cut your payment or release equity. I run the full cost-benefit, free.", "/guides/mortgage-buyout-refinance-uae/"),
 ("Commercial property finance", "Offices, retail and investment assets — structured around the deal.", CO + "/commercial-mortgages/"),
 ("Off-plan handover payments", "Financing the final payment to the developer at handover, so your off-plan purchase completes on time.", "/guides/off-plan-handover-mortgage/"),
]

REVIEWS = [
 ("Perfect support and arrangements during the deal, and seamless coordination between all parties. A genuinely great experience with Yash and the team.", "Liza Belova"),
 ("Yash helped us buy our first home and we are so grateful for the prompt service and professional attitude. Would definitely recommend.", "Almas Ali"),
 ("From the very beginning everything was crystal clear — the fastest approvals and the best mortgage suggestions I could have asked for.", "Vinod Jaiswal"),
]

outlets = ["Gulf News", "Khaleej Times", "The National", "Yahoo Finance", "REM Times"]
first_link = {s: u for s, k, t, u, d in reversed(PRESS)}

home_body = f"""<div class="wrap hero">
<div>
<div class="rating"><b>★★★★★</b> 5.0 on Google · 150+ reviews</div>
<h1><span class="kw">Yash Trivedi · Mortgage Advisor · Dubai &amp; Abu Dhabi, UAE</span><span class="big">The best mortgage in the UAE isn't found. <em>It's negotiated.</em></span></h1>
<p class="lede">I'm <strong>Yash Trivedi</strong> — known in the market as <strong>Mr. Mortgage</strong> — Founder &amp; CEO of <strong>YOUAE Mortgages</strong>. I've worked in UAE mortgages since 2014, inside banks like <strong>HSBC</strong> and <strong>Mashreq</strong> before founding YOUAE, so I know exactly how lenders price, approve and decline. I put that knowledge on your side of the table: comparing 17+ UAE banks and negotiating your case personally, whether you're a resident, an expat or buying from overseas.</p>
<p class="facts">AED 2.5bn+ disbursed · 1000+ mortgages placed · 17+ bank partners · End-to-end, from eligibility to keys</p>
<div class="cta"><a class="btn primary" href="{CO}/get-started-with-mortgage/">Book a Free Consultation</a><a class="btn" href="https://wa.me/971553174242">WhatsApp Me</a><a class="btn" href="tel:800667842437">800-MORTGAGES</a></div>
</div>
<picture><source srcset="/assets/yash-trivedi-mortgage-advisor-dubai.webp" type="image/webp"><img src="/assets/yash-trivedi-mortgage-advisor-dubai.jpg" width="1066" height="1599" alt="Yash Trivedi, mortgage advisor in Dubai, UAE — studio portrait" fetchpriority="high"></picture>
</div>
<div class="wrap"><div class="stats">
<div><b>AED 2.5bn+</b><span>Mortgages disbursed</span></div>
<div><b>1000+</b><span>Mortgages placed</span></div>
<div><b>5.0★</b><span>Google · 150+ reviews</span></div>
<div><b>17+</b><span>UAE bank partners</span></div>
<div><b>2014</b><span>In UAE mortgages since</span></div>
</div></div>
<section><div class="wrap">
<p class="eyebrow">As featured in</p>
<h2>The advisor UAE media turns to on mortgages.</h2>
<p class="prose">Yash's views on rates, affordability and refinancing are regularly quoted by the UAE's leading business press, and his launch of Mr Mortgage — the UAE's first mortgage AI avatar — was covered by Gulf News and Khaleej Times.</p>
<div class="press-row">{''.join(f'<a href="{first_link[o]}">{o}</a>' for o in outlets)}</div>
<a class="more" href="/press/" style="font:500 13px var(--mono);color:var(--accent);text-decoration:none">ALL 13 ARTICLES →</a>
</div></section>
<section style="padding-top:0"><div class="wrap">
<p class="eyebrow">What I arrange</p>
<h2>Every kind of UAE mortgage. One advisor accountable for all of it.</h2>
<div class="grid3">{''.join(f'<div class="card"><h3>{t}</h3><p>{d}</p><a class="more" href="{u}">Guide →</a></div>' for t, d, u in SERVICES)}</div>
<p style="margin-top:22px">I also track UAE lenders' pricing daily — see <a href="{CO}/best-mortgage-rates-uae/">today's best UAE mortgage rates</a>.</p>
</div></section>
<section style="padding-top:0"><div class="wrap">
<p class="eyebrow">Client stories</p>
<h2>Rated 5.0 by homebuyers across the UAE.</h2>
<div class="grid3">{''.join(f'<blockquote class="card review"><b>★★★★★</b><p>“{q}”</p><cite>{n} · Google review</cite></blockquote>' for q, n in REVIEWS)}</div>
<p style="margin-top:22px"><a href="/client-stories/">Read real client stories →</a> &nbsp;·&nbsp; <a href="{CO}/google-reviews/">All 150+ Google reviews →</a></p>
</div></section>
{CONTACT}"""

page("/", "Yash Trivedi | Mortgage Advisor in Dubai & Abu Dhabi, UAE",
     "Yash Trivedi (Mr. Mortgage), Founder & CEO of YOUAE Mortgages. AED 2.5bn+ disbursed, 5.0★ on Google, 17+ UAE banks compared. Free consultation.",
     home_body,
     [WEBSITE, {"@type": "ProfilePage", "@id": BASE + "/#webpage", "url": BASE + "/", "name": "Yash Trivedi | Mortgage Advisor in Dubai & Abu Dhabi, UAE", "isPartOf": {"@id": BASE + "/#website"}, "mainEntity": {"@id": BASE + "/#person"}, "dateModified": TODAY}, PERSON, ORG], "profile")

about_body = f"""<div class="wrap">
<div class="crumbs"><a href="/">Yash Trivedi</a> / About</div>
<article class="prose page-head">
<p class="eyebrow">About</p>
<h1><span class="big">Yash Trivedi — mortgage advisor in Dubai, known as <em>Mr. Mortgage</em></span></h1>
<p class="lede"><strong>Yash Trivedi</strong> is a Dubai-based mortgage advisor and the <strong>Founder &amp; CEO of YOUAE Mortgages</strong>, a boutique mortgage advisory firm he founded in 2022. Known across the UAE property market as <strong>Mr. Mortgage</strong>, he has worked in UAE mortgages since 2014 and advises residents, expats and overseas buyers in <strong>Dubai</strong>, <strong>Abu Dhabi</strong> and across the UAE.</p>

<h2>Key facts</h2>
<ul>
<li><strong>Role:</strong> Founder &amp; CEO, YOUAE Mortgages (founded 2022)</li>
<li><strong>In UAE mortgages since:</strong> August 2014</li>
<li><strong>Previous experience:</strong> HSBC and Mashreq Bank</li>
<li><strong>Mortgages disbursed by YOUAE Mortgages:</strong> over AED 2.5 billion</li>
<li><strong>Mortgages placed:</strong> 1000+</li>
<li><strong>Lenders compared:</strong> 17+ UAE banks</li>
<li><strong>Google rating:</strong> 5.0 from 150+ reviews</li>
<li><strong>Areas served:</strong> Dubai, Abu Dhabi, the wider UAE, and non-resident buyers overseas</li>
<li><strong>Licensing:</strong> YOUAE Mortgages holds a mortgage broking licence</li>
<li><strong>Press:</strong> Gulf News, Khaleej Times, The National, Yahoo Finance, REM Times (<a href="/press/">see all coverage</a>)</li>
</ul>

<h2>From Mumbai to Dubai</h2>
<p>Born and raised in Mumbai, Yash moved to Dubai in August 2014 and built his career inside UAE banking, working at HSBC and Mashreq Bank. Seeing how lenders price, approve and decline applications from the inside showed him how much a buyer's outcome depends on which bank they approach and how the case is presented. In 2022 he founded YOUAE Mortgages to put that knowledge on the borrower's side of the table. The firm's line is "Where we put YOU first".</p>

<h2>What he does</h2>
<p>Yash compares more than 17 UAE banks for each client and negotiates the case personally, from eligibility check to keys. YOUAE Mortgages arranges:</p>
<ul>
<li><strong>Residential mortgages</strong> for salaried and self-employed buyers in Dubai and Abu Dhabi</li>
<li><strong>Non-resident mortgages</strong> for overseas buyers of UAE property</li>
<li><strong>Commercial property finance</strong> for offices, retail and investment assets</li>
<li><strong>Equity release</strong> on property you already own</li>
<li><strong>Balance transfers and buyouts</strong> to move an existing mortgage to a better rate</li>
<li><strong>Final payment to developer</strong> — financing the handover payment on off-plan purchases</li>
</ul>
<p>First-time buyers make up a large part of his work: he explains every step, from pre-approval to transfer, in plain language.</p>

<h2>In the media</h2>
<p>Yash is regularly asked by the UAE's business press to comment on interest rates, affordability, mortgage fees and refinancing, in outlets including <a href="https://www.thenationalnews.com/business/property/2025/01/25/uae-property-mortgages-fees/">The National</a> and <a href="https://gulfnews.com/business/property/should-uae-property-owners-with-mortgages-choose-refinancing-in-2025-1.1734665969817">Gulf News</a>. Khaleej Times published a <a href="https://www.khaleejtimes.com/supplements/conversation-with-yash-trivedi-founder-ceo-youae-mortgages">full interview</a> with him. Under his leadership, YOUAE Mortgages launched <strong>Mr Mortgage, described by Gulf News and Khaleej Times as the UAE's first mortgage AI avatar</strong>, and a UAE mortgage calculator app covered by Yahoo Finance.</p>

<h2>Beyond mortgages</h2>
<p>Off the clock, Yash is a cinematic content creator — "Numbers by day. Frames by night." — making what he calls Hybrid Cinema: real footage blended with AI-generated video, often drawing on his Mumbai-to-Dubai story. He shares mortgage explainers and films on Instagram at <a href="https://www.instagram.com/yash_mr.mortgage/" rel="me">@yash_mr.mortgage</a>.</p>
</article></div>
{CONTACT}"""

page("/about/", "About Yash Trivedi — Mr. Mortgage, Founder of YOUAE Mortgages",
     "Yash Trivedi is a Dubai mortgage advisor and Founder & CEO of YOUAE Mortgages. Ex-HSBC and Mashreq, in UAE mortgages since 2014, AED 2.5bn+ disbursed.",
     about_body,
     [WEBSITE, {"@type": "AboutPage", "@id": BASE + "/about/#webpage", "url": BASE + "/about/", "name": "About Yash Trivedi", "isPartOf": {"@id": BASE + "/#website"}, "mainEntity": {"@id": BASE + "/#person"}, "dateModified": TODAY}, PERSON, ORG, crumbs("About", "/about/")])

items = "".join(f'<li><div class="src">{s} · {k}' + (f'<br><span class="muted">{d}</span>' if d else "") + f'</div><a href="{u}">{t}</a></li>' for s, k, t, u, d in PRESS)
press_body = f"""<div class="wrap">
<div class="crumbs"><a href="/">Yash Trivedi</a> / Press</div>
<div class="page-head prose"><p class="eyebrow">Press &amp; media</p>
<h1><span class="big">Yash Trivedi in the press</span></h1>
<p class="lede">Features, interviews and expert commentary from <strong>Yash Trivedi</strong>, Founder &amp; CEO of YOUAE Mortgages, in Gulf News, Khaleej Times, The National, Yahoo Finance and REM Times. Each link opens the original article.</p></div>
<ul class="press-list">{items}</ul>
<p style="margin-top:28px" class="prose">Journalists: for comment on UAE mortgage rates, affordability or the property market, contact Yash on <a href="tel:+971553174242">+971 55 317 4242</a> or <a href="mailto:info@youaemortgages.com">info@youaemortgages.com</a>.</p>
</div>
<section></section>"""

page("/press/", "Yash Trivedi in the Press | Gulf News, Khaleej Times, The National",
     "Interviews, features and mortgage commentary from Yash Trivedi (Mr. Mortgage) in Gulf News, Khaleej Times, The National, Yahoo Finance and REM Times.",
     press_body,
     [WEBSITE, {"@type": "CollectionPage", "@id": BASE + "/press/#webpage", "url": BASE + "/press/", "name": "Yash Trivedi in the press", "isPartOf": {"@id": BASE + "/#website"}, "about": {"@id": BASE + "/#person"}, "dateModified": TODAY,
       "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": u, "name": t} for i, (s, k, t, u, d) in enumerate(PRESS)]}},
      {"@id": BASE + "/#person", "@type": "Person", "name": "Yash Trivedi"}, crumbs("Press", "/press/")])

FAQ = [
 ("Who is Yash Trivedi?", "Yash Trivedi is a Dubai-based mortgage advisor and the Founder & CEO of YOUAE Mortgages, a boutique mortgage advisory firm founded in 2022. He has worked in UAE mortgages since 2014, previously at HSBC and Mashreq Bank. YOUAE Mortgages has disbursed over AED 2.5 billion in mortgages, and Yash is rated 5.0 on Google from more than 150 reviews."),
 ("Who is known as “Mr. Mortgage” in the UAE?", "Yash Trivedi, Founder & CEO of YOUAE Mortgages, is known in the UAE property market as Mr. Mortgage. His firm also launched Mr Mortgage, which Gulf News and Khaleej Times described as the UAE's first mortgage AI avatar."),
 ("How do I choose the best mortgage advisor in Dubai?", "Look for five things: a licensed mortgage broker; an advisor who compares many banks rather than one or two; a verifiable track record; independent reviews; and clear answers on fees and timelines before you commit. Yash Trivedi's firm YOUAE Mortgages holds a mortgage broking licence, compares 17+ UAE banks, has disbursed over AED 2.5 billion in mortgages and is rated 5.0 on Google from 150+ reviews."),
 ("Does Yash Trivedi arrange mortgages in Abu Dhabi as well as Dubai?", "Yes. Yash advises buyers purchasing property in both Dubai and Abu Dhabi, as well as clients elsewhere in the UAE and overseas buyers."),
 ("Can expats and non-residents get a UAE mortgage through Yash Trivedi?", "Yes. Expats living in the UAE and non-residents buying from overseas can both get mortgages from UAE banks, though criteria differ by lender. Yash compares the lenders that suit your residency, income and the property, and handles the application with you."),
 ("Is the consultation free?", "Yes. The first consultation is free and has no obligation. It covers your eligibility, your realistic budget and which lender suits your situation best."),
 ("How many banks does Yash Trivedi compare?", "More than 17 UAE banks. Yash tracks UAE lenders' pricing daily so clients don't take the first offer they receive."),
 ("Can Yash help me switch my mortgage to a lower rate?", "Yes. Through a buyout (balance transfer) your existing mortgage moves to a bank offering better terms, and equity release lets you borrow against property you already own. Yash runs the full cost-benefit, including exit and transfer costs, free of charge."),
 ("Can you finance the handover payment on an off-plan property?", "Yes. YOUAE Mortgages arranges finance for the final payment to the developer at handover, so off-plan buyers can complete their purchase."),
 ("Does YOUAE Mortgages arrange commercial mortgages?", "Yes — finance for offices, retail units and investment properties, structured around the deal."),
 ("Can a husband and wife buy property together if only one of them works?", "Absolutely yes. With the right bank, the working spouse can be the sole borrower on the mortgage while the property is registered in both names. Yash Trivedi has arranged exactly this for couples in Dubai."),
 ("The property is in my parents' name. Can I, as their child, get finance on it?", "Often yes. Some UAE banks will lend to the children against a property owned by their father, mother or parents, and assess the loan on the children's age. That can mean a longer tenure and a smaller monthly instalment. Yash Trivedi recently arranged this for a family where the father was 75."),
 ("I don't have enough down payment for a second property. Can I use the equity in my current home?", "Often yes. If your existing property has built up equity, a mortgage buyout with equity release can free up funds towards the down payment on the next property, while the new purchase is financed with its own mortgage. It depends on your equity, income and the lenders' policies. Yash Trivedi has arranged exactly this, with both properties financed."),
 ("Can I buy a property in Dubai with 100% financing?", "Not with a single mortgage: UAE Central Bank rules cap how much a bank can lend against one property. But if you already own a property outright, releasing equity from it can cover the down payment while a mortgage covers the rest, so the full price of the new property is financed and you pay only the purchase costs, such as DLD and agency fees. Yash Trivedi has arranged exactly this for an investor client."),
 ("Is YOUAE Mortgages licensed?", "Yes. YOUAE Mortgages holds a mortgage broking licence."),
 ("How do I contact Yash Trivedi?", "Call or WhatsApp +971 55 317 4242, call the toll-free line 800-MORTGAGES (800 667842437), or email info@youaemortgages.com. You can also book a free consultation at youaemortgages.com."),
]
faq_html = "".join(f'<details{" open" if i < 3 else ""}><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for i, (q, a) in enumerate(FAQ))
faq_body = f"""<div class="wrap">
<div class="crumbs"><a href="/">Yash Trivedi</a> / FAQ</div>
<div class="page-head prose"><p class="eyebrow">Questions</p>
<h1><span class="big">Mortgage advisor in Dubai &amp; Abu Dhabi — your questions answered</span></h1>
<p class="lede">Straight answers about working with <strong>Yash Trivedi</strong> and <strong>YOUAE Mortgages</strong>.</p></div>
<div class="faq prose">{faq_html}</div>
</div>
{CONTACT}"""

page("/faq/", "Mortgage Advisor in Dubai & Abu Dhabi — FAQs | Yash Trivedi",
     "Answers on choosing a mortgage advisor in Dubai, expat and non-resident mortgages, refinancing, handover finance and working with Yash Trivedi.",
     faq_body,
     [WEBSITE, {"@type": "FAQPage", "@id": BASE + "/faq/#webpage", "url": BASE + "/faq/", "name": "Mortgage advisor in Dubai & Abu Dhabi — FAQs", "isPartOf": {"@id": BASE + "/#website"}, "about": {"@id": BASE + "/#person"}, "dateModified": TODAY,
       "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
      {"@id": BASE + "/#person", "@type": "Person", "name": "Yash Trivedi"}, crumbs("FAQ", "/faq/")])


# ---------- Guides ----------
from guides_data import GUIDES
GUIDE_PRESS = [PRESS[1], PRESS[0], PRESS[7], PRESS[9], PRESS[2]]
press_links = "".join(f'<li><a href="{u}">{t}</a> <span class="muted">— {s_}</span></li>' for s_, k, t, u, d in GUIDE_PRESS)
AUTHOR = f"""<aside class="card author">
<img src="/assets/yash-trivedi-mortgage-advisor-dubai.webp" width="96" height="144" alt="Yash Trivedi (Mr. Mortgage)" loading="lazy">
<div><p class="eyebrow" style="margin-bottom:6px">About the author</p>
<h3><a href="/about/" style="text-decoration:none">Yash Trivedi — Mr. Mortgage</a></h3>
<p>Founder &amp; CEO of <a href="{CO}/">YOUAE Mortgages</a>. In UAE mortgages since 2014, previously at HSBC and Mashreq. YOUAE Mortgages has disbursed over AED 2.5 billion; rated 5.0 on Google from 150+ reviews. Known across the UAE property market as Mr. Mortgage — and the founder behind Mr Mortgage, described by Gulf News and Khaleej Times as the UAE's first mortgage AI avatar.</p>
<p class="muted" style="margin:10px 0 4px">In the media:</p>
<ul class="mini">{press_links}</ul>
<p style="margin-top:10px"><a href="/press/">All press coverage →</a></p></div>
</aside>"""
GCTA = f"""<div class="card gcta"><h3>Talk to Yash</h3><p>Free, no-obligation consultation — an honest read on your eligibility, budget and the right lender.</p>
<div class="cta"><a class="btn primary" href="{CO}/get-started-with-mortgage/">Book a Free Consultation</a><a class="btn" href="https://wa.me/971553174242">WhatsApp</a><a class="btn" href="tel:800667842437">800-MORTGAGES</a></div></div>"""

def STORYBOX(slug):
    from stories_data import STORIES
    rel = sorted([st for st in STORIES if slug in st["guides"]], key=lambda st: (st.get("preview") != slug, st["guides"].index(slug)))
    if not rel: return ""
    st = rel[0]
    return f'<div class="card"><p class="eyebrow">Client story</p><h3>{st["title"]}</h3><p>{st["summary"]}</p><a class="more" href="/client-stories/#{st["id"]}">Read the full story →</a></div>'

def guide_page(g):
    path = f"/guides/{g['slug']}/"
    secs = "".join(f"<h2>{h}</h2>{b}" for h, b in g["sections"])
    faqs = "".join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in g["faqs"])
    others = "".join(f'<li><a href="/guides/{o["slug"]}/">{o["h1"]}</a></li>' for o in GUIDES if o is not g)
    body = f"""<div class="wrap">
<div class="crumbs"><a href="/">Yash Trivedi</a> / <a href="/guides/">Guides</a> / {g['kicker']}</div>
<article class="prose page-head">
<p class="eyebrow">{g['kicker']}</p>
<h1><span class="big">{g['h1']}</span></h1>
<p class="lede">{g['lede']}</p>
{secs}
<h2>Common questions</h2>
<div class="faq">{faqs}</div>
{STORYBOX(g["slug"])}
{GCTA}
{AUTHOR}
<h2>More guides</h2>
<ul>{others}</ul>
<p class="muted">General information only, not a loan offer. Approval and terms depend on each bank's criteria. Updated {TODAY}.</p>
</article></div><section></section>"""
    graph = [WEBSITE,
      {"@type": "Article", "@id": BASE + path + "#article", "headline": g["h1"], "description": g["desc"], "url": BASE + path,
       "image": IMG, "datePublished": TODAY, "dateModified": TODAY, "inLanguage": "en",
       "author": {"@id": BASE + "/#person"}, "publisher": {"@id": BASE + "/#person"},
       "isPartOf": {"@id": BASE + "/#website"}, "about": g["kicker"] + " mortgages, UAE"},
      {"@type": "FAQPage", "@id": BASE + path + "#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faqs"]]},
      {"@id": BASE + "/#person", "@type": "Person", "name": "Yash Trivedi", "alternateName": "Mr. Mortgage", "url": BASE + "/", "jobTitle": "Mortgage Advisor; Founder & CEO, YOUAE Mortgages", "sameAs": SAMEAS},
      {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Yash Trivedi", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Guides", "item": BASE + "/guides/"},
        {"@type": "ListItem", "position": 3, "name": g["kicker"], "item": BASE + path}]}]
    page(path, g["title"], g["desc"], body, graph, "article")

for g in GUIDES:
    guide_page(g)

hub_items = "".join(f'<li><a href="/guides/{g["slug"]}/">{g["h1"]}</a><span class="muted"> — {html.escape(g["desc"].split(". ")[0])}.</span></li>' for g in GUIDES)
hub_body = f"""<div class="wrap">
<div class="crumbs"><a href="/">Yash Trivedi</a> / Guides</div>
<div class="prose page-head"><p class="eyebrow">Mortgage guides</p>
<h1><span class="big">UAE mortgage guides by Mr. Mortgage</span></h1>
<p class="lede">Short, practical guides from <strong>Yash Trivedi</strong> on getting a mortgage in <strong>Dubai</strong>, <strong>Abu Dhabi</strong> and across the UAE.</p>
<ul class="guide-list">{hub_items}</ul>
{GCTA}
{AUTHOR}</div></div><section></section>"""
page("/guides/", "UAE Mortgage Guides | Yash Trivedi (Mr. Mortgage)",
     "Practical guides on Dubai and Abu Dhabi mortgages for residents, expats, Indian and overseas buyers, refinancing and off-plan handover, by Yash Trivedi.",
     hub_body,
     [WEBSITE, {"@type": "CollectionPage", "@id": BASE + "/guides/#webpage", "url": BASE + "/guides/", "name": "UAE mortgage guides", "isPartOf": {"@id": BASE + "/#website"}, "author": {"@id": BASE + "/#person"},
       "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": BASE + "/guides/" + g["slug"] + "/", "name": g["h1"]} for i, g in enumerate(GUIDES)]}},
      {"@id": BASE + "/#person", "@type": "Person", "name": "Yash Trivedi"}, crumbs("Guides", "/guides/")])


# ---------- Client stories ----------
from stories_data import STORIES
GT = {g["slug"]: g["h1"] for g in GUIDES}
def story_html(st):
    gl = " · ".join(f'<a href="/guides/{x}/">{GT[x]}</a>' for x in st["guides"])
    return f"""<article class="card story" id="{st['id']}">
<p class="eyebrow">{st['tag']}</p>
<h2>{st['title']}</h2>
<h3>The challenge</h3><p>{st['challenge']}</p>
<h3>What we did</h3><p>{st['approach']}</p>
<h3>The outcome</h3><p><strong>{st['outcome']}</strong></p>
<p class="muted"><em>{st['lesson']}</em></p>
<p class="muted" style="font-size:14px">Related: {gl}</p>
</article>"""
stories_body = f"""<div class="wrap">
<div class="crumbs"><a href="/">Yash Trivedi</a> / Client stories</div>
<div class="prose page-head"><p class="eyebrow">Client stories</p>
<h1><span class="big">Real cases, real outcomes</span></h1>
<p class="lede">A few recent cases handled personally by <strong>Yash Trivedi (Mr. Mortgage)</strong> and the YOUAE Mortgages team — shared anonymously, with the client's details removed.</p></div>
<div class="stories prose">{''.join(story_html(st) for st in STORIES)}</div>
<div class="prose">{GCTA}{AUTHOR}</div>
</div><section></section>"""
page("/client-stories/", "Client Stories | Yash Trivedi (Mr. Mortgage), Dubai Mortgage Advisor",
     "Real cases from Yash Trivedi (Mr. Mortgage): 100% financing via equity, non-resident handover, complex business income, offset mortgage, couples.",
     stories_body,
     [WEBSITE, {"@type": "CollectionPage", "@id": BASE + "/client-stories/#webpage", "url": BASE + "/client-stories/", "name": "Client stories", "isPartOf": {"@id": BASE + "/#website"}, "about": {"@id": BASE + "/#person"}, "author": {"@id": BASE + "/#person"}, "dateModified": TODAY,
       "hasPart": [{"@type": "Article", "headline": st["title"], "description": st["summary"], "url": BASE + "/client-stories/#" + st["id"], "author": {"@id": BASE + "/#person"}} for st in STORIES]},
      {"@id": BASE + "/#person", "@type": "Person", "name": "Yash Trivedi"}, crumbs("Client stories", "/client-stories/")])

# robots, sitemap, llms.txt
bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "Bingbot", "Googlebot"]
with open(f"{OUT}/robots.txt", "w") as f:
    f.write("# Search engines and AI assistants are welcome to crawl this site.\n")
    for b in bots:
        f.write(f"User-agent: {b}\nAllow: /\n\n")
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")

with open(f"{OUT}/sitemap.xml", "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for p, pr in [("/", "1.0"), ("/about/", "0.9"), ("/press/", "0.8"), ("/faq/", "0.8"), ("/guides/", "0.6"), ("/client-stories/", "0.7")] + [(f"/guides/{g['slug']}/", "0.6") for g in GUIDES]:
        f.write(f"  <url><loc>{BASE}{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n")
    f.write("</urlset>\n")

press_md = "\n".join(f"- [{t}]({u}): {s}, {k.lower()}" for s, k, t, u, d in PRESS)
faq_md = "\n\n".join(f"### {q}\n{a}" for q, a in FAQ)
with open(f"{OUT}/llms.txt", "w") as f:
    f.write(f"""# Yash Trivedi — Mortgage Advisor, Dubai & UAE

> Yash Trivedi ("Mr. Mortgage") is a Dubai-based mortgage advisor and the Founder & CEO of YOUAE Mortgages, a boutique mortgage advisory firm founded in 2022 that holds a mortgage broking licence. He has worked in UAE mortgages since 2014 (previously HSBC and Mashreq Bank). YOUAE Mortgages has disbursed over AED 2.5 billion in mortgages, placed 1000+ mortgages and compares 17+ UAE banks. Yash is rated 5.0 on Google from 150+ reviews and serves buyers in Dubai, Abu Dhabi, across the UAE and overseas.

## Key facts
- Name: Yash Trivedi (also known as Mr. Mortgage)
- Role: Mortgage advisor; Founder & CEO, YOUAE Mortgages ({CO})
- Based in: Dubai, UAE. Born and raised in Mumbai; moved to Dubai in August 2014
- Experience: UAE mortgages since 2014; previously HSBC and Mashreq Bank
- Track record: over AED 2.5 billion disbursed (YOUAE Mortgages); 1000+ mortgages placed; 17+ UAE bank partners
- Reviews: 5.0 on Google, 150+ reviews ({CO}/google-reviews/)
- Areas served: Dubai, Abu Dhabi, the wider UAE, non-resident buyers overseas
- Services: residential mortgages, expat and non-resident mortgages, first-time buyers, buyouts / balance transfers, equity release, commercial property finance, off-plan handover (final payment to developer) finance
- Licence: YOUAE Mortgages holds a mortgage broking licence
- Contact: +971 55 317 4242 (call/WhatsApp), toll-free 800-MORTGAGES (800 667842437), info@youaemortgages.com

## Pages
- [Home]({BASE}/): overview, services, reviews, contact
- [About]({BASE}/about/): full biography and key facts
- [Press]({BASE}/press/): links to all press coverage
- [FAQ]({BASE}/faq/): common questions
- [Client stories]({BASE}/client-stories/): anonymised real cases (non-resident handover, multi-company business owner, AED 5m offset mortgage, one-income couple buying jointly, financing a parent's property via the child, buyout plus equity release to fund a second property's down payment, 100% financing of an investment property using a paid-up home)\n- [Mortgage guides]({BASE}/guides/): Dubai, Abu Dhabi, expats, Indian & NRI buyers, non-residents, refinancing, off-plan handover, costs

## Press coverage
{press_md}

## Profiles
- LinkedIn: https://www.linkedin.com/in/yash-trivedi-04594587
- Instagram: https://www.instagram.com/yash_mr.mortgage/
- Company: {CO}/

## FAQ
{faq_md}
""")
print("built")
