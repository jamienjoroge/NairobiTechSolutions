# -*- coding: utf-8 -*-
"""All page content for the Sahara Nova website. Edit copy here, then run build.py."""

SITE = {
    "name": "Sahara Nova",
    "url": "https://saharanova.co.ke",           # live domain (no trailing slash)
    "email": "james@saharanova.co.ke",           # switch to hello@ once that mailbox exists
    "description": "Sahara Nova is a Nairobi-based AI adoption partner for businesses in Kenya, East Africa and worldwide: AI strategy, AI agents that work inside existing systems, and the websites, software and SEO around them.",
    "phone": "+254 794 122 747",                 # shown on the site; also the WhatsApp Business number
    "whatsapp": "254794122747",                  # wa.me number, digits only
    "ga4_id": "G-3BW6LDSBG4",                                # Google Analytics 4 measurement ID, e.g. "G-ABC123XYZ"; empty = no analytics, no cookie bar
    "gsc_verification": "",                      # Search Console HTML-tag code (only if not verifying by DNS)
    # Official profiles (structured data sameAs). Add the Google Business Profile, Clutch, GoodFirms links as they go live.
    "same_as": ["https://www.linkedin.com/company/saharanova/",
                "https://www.facebook.com/profile.php?id=61595593056428"],
    # Shown in the footer on every page, in this order. Add Instagram, X, YouTube etc. here and to same_as.
    "social": [("LinkedIn", "https://www.linkedin.com/company/saharanova/"),
               ("Facebook", "https://www.facebook.com/profile.php?id=61595593056428")],
}

# Founder: shown on About, credited on blog posts, and published as Person structured data.
# Add his personal LinkedIn URL to "same_as" and a photo path to "photo" when ready.
FOUNDER = {
    "name": "James Njoroge",
    "role": "Founder & Lead Engineer",
    "bio": ("James is an SAP-certified ERP implementation consultant turned AI agent builder. He started out rolling out "
            "ERP systems for businesses, then moved into designing and building AI agents for lending, CRM and ERP teams, including the "
            "loan top-up agent that took in KES 5.4M in applications in its first week. He holds a B.Tech in "
            "Communication and Computer Networks from the Technical University of Kenya and leads every Sahara Nova project."),
    "knows": ["AI agents", "Business process automation", "ERP implementation", "SAP", "Odoo", "HubSpot",
              "Web development", "Technical SEO"],
    "same_as": [],
    "photo": "",
}

ICON = {
 "web": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M7 6.5h.01M10 6.5h.01"/></svg>',
 "code": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/></svg>',
 "seo": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21M7.5 12l2-2 2 1.5 2.5-3"/></svg>',
 "ai": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M18.5 16l.8 2.2 2.2.8-2.2.8-.8 2.2-.8-2.2-2.2-.8 2.2-.8z"/></svg>',
}

# ---------------------------------------------------------------------------
# AI agent case studies (client names withheld). Add real figures to "results"
# as (figure, label) pairs, e.g. ("10 min", "average top-up processing time").
# An empty results list hides the Results block for that case.
# ---------------------------------------------------------------------------
CASES = [
 dict(id="loan-top-up-agent", industry="Digital lending", tag="Financial services",
      title="AI agent for loan top-up applications",
      summary="An AI agent that finds borrowers who are repaying well, offers them a top-up over SMS and WhatsApp, and takes in complete applications for the credit team to decide on.",
      challenge="Good borrowers were eligible for top-ups, but reaching them and collecting the details for each application took staff time, so most of that demand went untapped.",
      steps=["Connects to the lender's credit system to find customers who are repaying well",
             "Sends each one a top-up offer by SMS, with a link to start a WhatsApp conversation with the agent",
             "Asks the qualifying questions on WhatsApp, such as the collateral offered and how the funds will be used",
             "Logs each complete application in the CRM, where a credit analyst reviews it and makes the decision"],
      stack=["Lender's credit system", "SMS", "WhatsApp", "CRM", "Large language model"],
      results=[("KES 5.4M", "in loan top-up applications taken in during the agent's first week live")]),
 dict(id="odoo-order-to-cash-agent", industry="ERP &amp; operations", tag="Odoo",
      title="Email-to-Odoo order agent for an ERP client",
      summary="An AI agent that reads customer orders from a shared inbox, whether typed in the email, attached as a PDF or sent as a spreadsheet, checks stock and prepares the quotation in Odoo for a person to approve.",
      challenge="Orders arrived in a shared inbox in every format: typed into the email body, attached as PDFs or sent as Excel sheets. Staff had to read each one, re-key it into Odoo, check stock and chase restocking by hand.",
      steps=["Watches the shared orders inbox and reads each order, from the email text, a PDF or an Excel attachment",
             "Matches the customer and products to Odoo records, and hands anything it can't match to a person",
             "Checks stock and creates a quotation in Odoo, then notifies the approver on WhatsApp to review and confirm",
             "When stock is short, prepares a purchase request to restock, so Odoo's normal flow can carry the approved order through"],
      stack=["Odoo ERP", "Email", "PDF and Excel", "WhatsApp", "Large language model"],
      results=[]),
 dict(id="hubspot-crm-agent", industry="Sales &amp; CRM", tag="HubSpot",
      title="HubSpot CRM agent that works your pipeline",
      summary="An AI agent connected to HubSpot that finds and qualifies new leads, replies to them instantly across WhatsApp, email, Instagram and Facebook, and keeps the CRM up to date.",
      challenge="Leads took about five days to get a reply, and many inbound enquiries were missed altogether. Follow-up depended on people remembering to chase leads and log activity, so the CRM went out of date.",
      steps=["Sources new prospects from Google Places and qualifies them into HubSpot",
             "Replies to leads instantly and follows up on WhatsApp, email, Instagram and Facebook",
             "Creates reminders and tasks, logs activity and keeps deal stages up to date",
             "Hands the conversation to a person when the lead asks for one, or for custom offers and price negotiation"],
      stack=["HubSpot CRM", "Google Places", "WhatsApp", "Email", "Instagram", "Facebook", "Large language model"],
      results=[("~5 days → instant", "average time for a lead to get a reply")]),
 dict(id="support-and-lead-intake-agents", industry="Customer experience", tag="Support &amp; sales",
      title="Customer-facing agents for support and lead intake",
      summary="AI agents that answer customer questions and capture new enquiries around the clock, handing over to a person when needed.",
      challenge="Customer questions and new enquiries arrived at all hours. Slow replies frustrated customers and let prospective clients drift to competitors.",
      steps=["Answers common customer questions from the business's own information",
             "Captures and qualifies new leads with a short conversation",
             "Passes lead details to the sales team",
             "Hands complex or sensitive conversations to a human"],
      stack=["Large language model", "Website chat", "CRM"],
      results=[]),
 dict(id="our-own-sales-agents", industry="Sales &amp; lead intake", tag="Our own setup", own=True,
      title="How we run our own sales with AI agents",
      summary="Sahara Nova's own sales run on two AI agents. One researches and scores prospects and drafts outreach for James to approve. The other, Nia, answers website visitors and files real enquiries into Odoo.",
      challenge="In a founder-led business, every hour James spends researching prospects or screening enquiries is an hour away from client work. We built two agents to do the routine part, and kept every outreach message and every real enquiry with James.",
      steps=["Prospecting agent: researches companies, scores how well each one fits, and drafts a first outreach message",
             "James approves or edits every draft before anything is sent, and approved leads are filed into Odoo CRM",
             "Website agent (Nia): screens each chat for spam and vendor pitches before the AI model is used, so junk never reaches it",
             "Nia answers visitors' questions about our services, prices and work",
             "Real enquiries are filed into Odoo as leads, with a to-do for James and an email alert"],
      stack=["Odoo CRM", "Website chat", "Email", "Large language model"],
      results=[],
      todo="TODO(James): add result figures for these agents (for example, enquiries filed or reply time) once you have them."),
]

# Shown on the homepage and AI services page (the strongest examples, our own setup included).
FEATURED_CASES = ["loan-top-up-agent", "odoo-order-to-cash-agent", "hubspot-crm-agent", "our-own-sales-agents"]

# Client quotes. Leave empty until James supplies real, approved quotes: an empty list renders nothing.
# Each entry: dict(quote="...", name="First name or role", org="Industry, country", case="case-id or ''").
TESTIMONIALS = []

def testimonials_html():
    if not TESTIMONIALS:
        return ""
    items = "".join(
        f'<figure class="plan"><blockquote><p>{t["quote"]}</p></blockquote>'
        f'<figcaption class="meta">{t["name"]}, {t["org"]}</figcaption></figure>' for t in TESTIMONIALS)
    return ('<section class="band"><div class="wrap"><div class="sec-head"><p class="label">What clients say</p>'
            '<h2>In their words</h2></div><div class="grid g3">' + items + '</div></div></section>')

# Short demo videos of agents at work (client names withheld). James supplies the files.
DEMOS = [
 ("Loan top-up agent", "An offer, the WhatsApp qualifying questions and the application landing in the CRM.", "TODO(James): demo video file for the loan top-up agent"),
 ("Email-to-Odoo order agent", "An emailed PDF order turned into an Odoo quotation, ready for approval.", "TODO(James): demo video file for the Odoo order agent"),
 ("HubSpot CRM agent", "An instant first reply, a follow-up and the CRM updated without anyone typing.", "TODO(James): demo video file for the HubSpot CRM agent"),
]

def demos_html():
    cards = "".join(f'<div class="plan"><h3>{t}</h3><p>{d}</p><p class="meta">{todo}</p></div>' for t, d, todo in DEMOS)
    return ('<section class="band alt" id="demos"><div class="wrap"><div class="sec-head"><p class="label">Demos</p>'
            '<h2>Watch the agents work</h2><p class="lede">Short screen recordings of agents doing real tasks. Client names and customer details are hidden.</p></div>'
            '<div class="grid g3">' + cards + '</div></div></section>')

FLOWS = {"loan-top-up-agent": [["Credit system", "The agent finds customers who are repaying well."], ["SMS offer", "Each gets a top-up offer by SMS with a link to WhatsApp."], ["WhatsApp agent", "The agent asks the qualifying questions: collateral, use of funds."], ["CRM", "A complete application is logged in the CRM."], ["Credit analyst", "An analyst reviews and decides, as the human in the loop."]], "odoo-order-to-cash-agent": [["Shared inbox", "An order arrives as email text, a PDF or an Excel sheet."], ["AI agent", "The agent reads the order and matches the customer and products to Odoo."], ["Stock check", "Inventory is checked for every line."], ["Quotation", "A quotation is created in Odoo, ready for review."], ["Approver on WhatsApp", "The approver is notified to review and confirm."], ["Restock", "If stock is short, a purchase request is prepared."]], "hubspot-crm-agent": [["Google Places", "The agent sources new prospects."], ["HubSpot", "Leads are qualified into the CRM."], ["Instant outreach", "Replies and follow-ups go out on WhatsApp, email, Instagram and Facebook."], ["CRM kept current", "Tasks, activity and deal stages are updated automatically."], ["Human handoff", "A person takes over on request, or for custom offers and haggling."]], "our-own-sales-agents": [["Prospect research", "The agent researches companies and scores how well each fits."], ["Draft for approval", "It drafts outreach. James approves or edits every message."], ["Odoo CRM", "Approved leads are filed into Odoo."], ["Website chat", "A visitor starts a chat with Nia."], ["Spam filter", "Spam and vendor pitches are screened out before the AI model."], ["Nia answers", "Nia answers questions about our work and prices."], ["Lead + alert", "Real enquiries become Odoo leads with a to-do and an email to James."]], "support-and-lead-intake-agents": [["Customer message", "A customer or prospect starts a conversation."], ["AI agent", "The agent answers from the business's own information."], ["Lead captured", "New enquiries are qualified with a few short questions."], ["Sales team", "Lead details are passed straight to the team."], ["Human handoff", "Complex or sensitive conversations go to a person."]]}

import html as _h, json as _j, re as _re
def flow_fig(cid, title=None):
    st = FLOWS[cid]
    label = "Animated diagram: " + " → ".join(s[0] for s in st)
    data = _h.escape(_j.dumps(st, ensure_ascii=False), quote=True)
    return (f'<figure class="flow-viz" data-steps="{data}" data-agent="1">'
            f'<canvas role="img" aria-label="{_h.escape(label, quote=True)}"></canvas>'
            f'<figcaption class="flow-caption"><b>Step 1 · {st[0][0]}</b> {st[0][1]}</figcaption></figure>')

def fig_html(f):
    m = _re.match(r"KES ([\d.]+)M$", f)
    if m:
        return f'<span class="fig" data-count="{m.group(1)}" data-prefix="KES " data-suffix="M" data-dec="1">{f}</span>'
    return f'<span class="fig">{f}</span>'

def case_full(c):
    steps = "".join(f"<li>{s}</li>" for s in c["steps"])
    stack = "".join(f'<li>{s}</li>' for s in c["stack"])
    res = ""
    if c["results"]:
        res = '<div class="case-results">' + "".join(
            f'<div class="edge">{fig_html(f)}<p>{l}</p></div>' for f, l in c["results"]) + "</div>"
    return (f'<article class="case" id="{c["id"]}"><div class="case-meta"><span class="chip">{c["tag"]}</span>'
            f'<span class="label">{c["industry"]}</span></div>'
            f'<h2>{c["title"]}</h2><p class="lede">{c["summary"]}</p>{res}{flow_fig(c["id"])}'
            f'<div class="case-body"><div><h3>The challenge</h3><p>{c["challenge"]}</p>'
            f'<h3 style="margin-top:22px">Connected to</h3><ul class="chips">{stack}</ul></div>'
            f'<div><h3>{"What the agents do" if c.get("own") else "What the agent does"}</h3><ol class="flow">{steps}</ol></div></div>'
            + (f'<p class="meta" style="margin-top:18px">{c["todo"]}</p>' if c.get("todo") else "") + '</article>')

def case_cards(ids=None):
    chosen = [c for c in CASES if ids is None or c["id"] in ids]
    return '<div class="grid g4">' + "".join(
        f'<a class="service" href="{{{{/work/#{c["id"]}}}}}"><span class="chip" style="align-self:flex-start">{c["tag"]}</span>'
        f'<h3>{c["title"]}</h3><p>{c["summary"]}</p>'
        + (f'<p class="card-fig"><b data-count="5.4" data-prefix="KES " data-suffix="M" data-dec="1">{c["results"][0][0]}</b> {c["results"][0][1]}</p>' if c["results"] and c["results"][0][0].startswith("KES ") else (f'<p class="card-fig"><b>{c["results"][0][0]}</b> {c["results"][0][1]}</p>' if c["results"] else ""))
        + '<span class="more">Read the case study →</span></a>'
        for c in chosen) + "</div>"

def cases_band(label, heading, alt=True):
    return (f'<section class="band{" alt" if alt else ""}"><div class="wrap"><div class="sec-head"><p class="label">{label}</p>'
            f'<h2>{heading}</h2></div>' + case_cards(FEATURED_CASES) +
            '<div class="btn-row"><a class="btn ghost" href="{{/work/}}">See all our work</a></div></div></section>')

WORK_BODY = ('<section class="band"><div class="wrap"><div class="cases">' + "".join(case_full(c) for c in CASES) +
             '</div><p class="meta" style="margin-top:28px">The client agents were designed and built by our founder, James, in a previous role as an implementation engineer; client names withheld. The sales agents are Sahara Nova\'s own, and you can try Nia in the chat on this page. Want an agent like these? See our <a href="{{/services/ai-automation/}}">AI services</a> or <a href="{{/contact/}}">book a 30-minute AI call</a>.</p></div></section>'
             + demos_html() + testimonials_html())

# ---------------------------------------------------------------------------
# The three offers (Assess -> Build -> Run). Prices sit inside <details> so
# visitors see the value first; the numbers stay in the HTML for search engines.
# ---------------------------------------------------------------------------
OFFERS = [
 dict(id="kickstart", tag="Assess", name="AI Kickstart", outcome="Find where AI pays off, and get your first win live.",
      items=["Process audit of how the work flows today", "Ranked automation opportunities, each with an ROI estimate",
             "A roadmap: what to build first, what to leave alone", "Your first 1–2 workflows automated, with error alerts and documentation",
             "Delivered in about 2 weeks"],
      price="$1,200", unit="from", affects="Price depends on how many teams and processes are in scope.",
      cta="Start with a Kickstart"),
 dict(id="custom-agent", tag="Build", name="Custom AI Agent", outcome="An agent that does real work inside your ERP, CRM, email or WhatsApp.",
      items=["Starts with a short paid discovery week that ends in a fixed, itemised quote",
             "Built with a demo every week, connected to the systems you already run",
             "A person approves anything important",
             "Website and WhatsApp assistants included: official WhatsApp Business API, handoff to a person, conversations logged to your CRM"],
      price="$3,500", unit="from", affects="Includes an $800 discovery week, credited to the build. Price depends on how many systems the agent works in, its channels and languages, and how clean your data is.",
      cta="Scope my agent"),
 dict(id="care-plan", tag="Run", name="AI Care Plan", outcome="Keep your agents accurate, monitored and improving.",
      items=["Monitoring and error alerts", "Fixes, prompt and knowledge updates", "A monthly review of what the agents did and what to improve",
             "Running costs, such as AI model usage and WhatsApp fees, billed at cost"],
      price="$250", unit="a month, from", affects="Price depends on how many agents you run and how much traffic they handle.",
      cta="Ask about the Care Plan"),
]

def offer_cards(featured="kickstart"):
    out = ""
    for o in OFFERS:
        lis = "".join(f"<li>{x}</li>" for x in o["items"])
        out += (f'<div class="plan{" feature" if o["id"] == featured else ""}" id="{o["id"]}"><span class="tag">{o["tag"]}</span>'
                f'<h3>{o["name"]}</h3><p>{o["outcome"]}</p><ul>{lis}</ul>'
                f'<details class="reveal" data-offer="{o["name"]}"><summary>See starting price</summary>'
                f'<div class="price">{o["price"]} <small>{o["unit"]}</small></div><p class="meta">{o["affects"]}</p></details>'
                f'<a class="btn{"" if o["id"] == featured else " ghost"}" href="{{{{/contact/}}}}">{o["cta"]}</a></div>')
    return '<div class="grid g3">' + out + '</div>'

def supporting_html(intro=True):
    """Software, web and SEO: offered when the work needs them, not as equal headline services."""
    items = [("/services/software-development/", "Custom software &amp; apps", "Internal tools, portals and MVPs when an agent needs a system that doesn't exist yet."),
             ("/services/web-development/", "Websites", "Fast, search-ready websites that bring in the enquiries your agents then handle."),
             ("/services/digital-marketing-seo/", "SEO &amp; AEO", "Search and AI-answer visibility, so the right buyers find you.")]
    cards = "".join(f'<a class="edge" href="{{{{{u}}}}}" style="color:inherit;text-decoration:none"><h3>{t}</h3><p>{d} <span class="more">Learn more →</span></p></a>' for u, t, d in items)
    head = ('<div class="sec-head"><p class="label">When the work needs it</p><h2>The software, web and SEO around your AI</h2>'
            '<p class="lede">The same team builds what your AI work depends on, so you don\'t have to manage another supplier.</p></div>') if intro else ""
    return head + '<div class="grid g3">' + cards + '</div>'

HOME_HERO = """<header class="hero">
<svg class="stars" viewBox="0 0 1200 500" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<g fill="#F4F1EA"><circle cx="820" cy="60" r="1.4"/><circle cx="1010" cy="130" r="1"/><circle cx="930" cy="250" r="1.2"/><circle cx="1120" cy="70" r="1.6"/><circle cx="700" cy="140" r="1"/><circle cx="1080" cy="300" r="1"/><circle cx="760" cy="330" r="1.3"/><circle cx="640" cy="40" r="1"/><circle cx="1160" cy="210" r="1.1"/></g>
</svg>
<div class="wrap">
<p class="label">AI adoption partner · Nairobi · East Africa &amp; worldwide</p>
<h1 style="margin-top:18px">AI that works inside your business, <em>from strategy to agents in production.</em></h1>
<p class="lede">We help businesses in East Africa and beyond decide where AI pays off, then build agents that work inside your ERP, CRM and WhatsApp, with your team in control.</p>
<div class="btn-row"><a class="btn" href="{{/contact/}}">Book a 30-minute AI call</a><a class="btn ghost" href="{{/work/}}">See agents we've built</a></div>
</div>
<svg class="dune" viewBox="0 0 1440 90" preserveAspectRatio="none" aria-hidden="true"><path d="M0 60 C 240 10, 420 10, 640 45 S 1100 95, 1440 30 L1440 90 L0 90 Z" style="fill:var(--bg)"/></svg>
</header>"""

HOME_BODY = """<section class="band" style="padding-top:24px" aria-label="Results"><div class="wrap">
<div class="grid g2" style="gap:24px">
<a class="edge" href="{{/work/#loan-top-up-agent}}" style="color:inherit;text-decoration:none"><span class="fig">KES 5.4M</span><p>in loan top-up applications taken in during a lender's first week with its AI agent. A credit analyst still made every decision. <span class="more">Case study →</span></p></a>
<a class="edge" href="{{/work/#hubspot-crm-agent}}" style="color:inherit;text-decoration:none"><span class="fig">~5 days → instant</span><p>average reply time to new leads after a CRM agent took over first replies. <span class="more">Case study →</span></p></a>
</div>
<p class="meta" style="margin-top:14px">Agents built by our founder, James, in a previous role; client names withheld. <a href="{{/work/}}">See all our work</a>.</p>
</div></section>

<section class="band alt" id="how-we-work"><div class="wrap">
<div class="sec-head"><p class="label">What we do</p><h2>Assess, build, run</h2>
<p class="lede">A chatbot on its own rarely changes much. We start from how your business actually runs, build agents that act in the systems you already use, such as <a href="{{/blog/automate-email-orders-into-odoo-with-ai/}}">turning emailed orders into Odoo quotations</a>, and stay on to keep them working.</p></div>
<div class="steps">
<div class="step" data-w="Step 1 · Assess"><h3>Find what's worth automating</h3><p>We map how the work is done today, rank the processes worth automating and estimate the return on each, so you know where AI pays off before you pay for a build. Start with an <a href="{{/pricing/#kickstart}}">AI Kickstart</a>: the audit, a roadmap and your first one or two workflows live.</p></div>
<div class="step" data-w="Step 2 · Build"><h3>Build inside your systems</h3><p>A <a href="{{/pricing/#custom-agent}}">Custom AI Agent</a> starts with a short paid discovery that ends in a fixed, itemised quote. Then we build with weekly demos, connected to your ERP, CRM, email or WhatsApp, with a person approving anything important.</p></div>
<div class="step" data-w="Step 3 · Run"><h3>Keep it working</h3><p>Once an agent is live, the <a href="{{/pricing/#care-plan}}">AI Care Plan</a> covers monitoring, error alerts, fixes and improvements, with running costs such as AI model usage billed at cost.</p></div>
</div>
<div class="btn-row"><a class="btn" href="{{/contact/}}">Book a 30-minute AI call</a><a class="btn ghost" href="{{/services/ai-automation/}}">AI services in detail</a></div>
</div></section>

<section class="band"><div class="wrap">""" + supporting_html() + """</div></section>

""" + cases_band("Our work", "AI agents our team has built", alt=False) + """
<section class="band"><div class="wrap">
<div class="sec-head"><p class="label">Why Sahara Nova</p><h2>We start from how your business actually runs</h2></div>
<div class="grid g3">
<div class="edge"><h3>Founder-led</h3><p>James leads every project, and specialists join for design, engineering and SEO. The person on your first call is accountable for the result. <a href="{{/about/}}">About us</a>.</p></div>
<div class="edge"><h3>ERP background, AI agents now</h3><p>James is an SAP-certified ERP implementation consultant turned AI agent builder, so we map the process before we touch the AI.</p></div>
<div class="edge"><h3>Your team stays in control</h3><p>Agents draft, check and prepare. A person approves anything that matters, such as a credit decision, a quotation or a message to a customer.</p></div>
</div>
</div></section>

<section class="band alt" id="try-nia"><div class="wrap">
<div class="grid g2" style="align-items:center;gap:48px">
<div class="sec-head" style="margin:0"><p class="label">Try one of our agents</p><h2>Talk to Nia</h2>
<p class="lede">The chat in the corner is Nia, an AI agent we built and run. She answers questions about our work and passes real enquiries to James. Ask her anything, or read <a href="{{/blog/how-we-built-our-ai-sales-agents/}}">how we built her</a>.</p>
<div class="btn-row"><button class="btn" type="button" data-open-chat>Chat with Nia</button><a class="btn ghost" href="{{/work/#our-own-sales-agents}}">How Nia works</a></div></div>
<div class="grid" style="gap:16px">
<div class="edge"><h3>Filters before it thinks</h3><p>Spam and vendor pitches are screened out before a message reaches the AI model.</p></div>
<div class="edge"><h3>Hands real enquiries to a person</h3><p>A genuine enquiry is filed in our CRM with a to-do for James, and he gets an email alert.</p></div>
</div>
</div>
</div></section>

<section class="band"><div class="wrap">
<div class="grid g2" style="align-items:start;gap:48px">
<div class="sec-head" style="margin:0"><p class="label">Kenya &amp; East Africa</p><h2>Built for how East Africa does business</h2>
<p class="lede">Our home market has its own needs: M-Pesa and mobile money, WhatsApp-first customers, patchy mobile data and Android phones on 3G. We design for all of it, and we can meet you in person in Nairobi. Working with a team abroad? See <a href="{{/why-kenya/}}">why companies hire a team in Kenya</a>.</p>
<div class="btn-row"><a class="btn" href="{{/east-africa/}}">Work with us in East Africa</a></div></div>
<div class="grid g2" style="gap:16px">
<div class="edge"><h3>M-Pesa &amp; mobile money</h3><p>STK Push checkouts, Paybill and Till payments, and reconciliation with your orders. Read our <a href="{{/blog/mpesa-stk-push-integration-guide/}}">M-Pesa STK Push guide</a>.</p></div>
<div class="edge"><h3>WhatsApp as a channel</h3><p>Agents that answer, qualify and hand over to your team on WhatsApp, where your customers already are. See <a href="{{/blog/whatsapp-ai-chatbot-rules-and-costs-2026/}}">WhatsApp AI rules and costs in Kenya</a>.</p></div>
<div class="edge"><h3>Light, fast sites</h3><p>Pages built to load on budget Android phones and slow connections.</p></div>
<div class="edge"><h3>Local search</h3><p>Google Business Profile and "near me" SEO for Nairobi, Kampala, Dar and Kigali. See our <a href="{{/services/digital-marketing-seo/}}">SEO and AEO services</a>.</p></div>
</div>
</div>
</div></section>
"""

HOME_FAQ = [
 ("What does Sahara Nova do?", "We help businesses adopt AI properly. We find the processes worth automating and estimate the return, build AI agents that work inside your existing systems (such as Odoo, SAP, HubSpot, email and WhatsApp) with a person approving anything important, and then monitor and improve them. We also build the websites, software and SEO around that work."),
 ("Is this just a chatbot?", "No. A chat assistant is one small part. Most of the value comes from agents that act in your systems: reading orders into your ERP, qualifying leads into your CRM or taking in applications for your credit team. See <a href=\"{{/work/}}\">agents we've built</a>."),
 ("Where do you work?", "We're based in Nairobi and work with businesses in Kenya and across East Africa, with in-person meetings in Nairobi, and remotely with businesses anywhere in the world. We invoice in US dollars, and Kenyan clients can pay in shillings."),
 ("How much does an AI agent cost?", "We keep it to three offers. An AI Kickstart, with the process audit, a roadmap and your first one or two workflows automated, starts at $1,200. A Custom AI Agent that acts in your ERP, CRM or WhatsApp starts at $3,500, after an $800 discovery week that is credited to the build. The AI Care Plan, which keeps agents running, starts at $250 a month, with running costs billed at cost. See our <a href=\"{{/pricing/}}\">pricing page</a>."),
 ("How much does a website cost?", "Our Website Launch package starts from $1,500 for up to six pages with on-page SEO. Larger sites and e-commerce get a fixed quote within two working days of a short call. See our <a href=\"{{/pricing/}}\">pricing page</a>."),
 ("How do we communicate?", "You get one accountable lead (James), a shared Slack or Teams channel if you like, a weekly video call and a demo every week during a build. Most of our day overlaps with UK and European business hours."),
 ("Who owns the code and content?", "You do. Full ownership of code, designs and content transfers to you on final payment. We sign NDAs and data processing agreements on request."),
]

SERVICES_BODY = """<section class="band"><div class="wrap">
<div class="sec-head"><p class="label">AI strategy &amp; agents</p><h2>One job: making AI work inside your business</h2>
<p class="lede">We find where AI pays off, build agents that act in the systems you already run, such as Odoo, SAP, HubSpot, email and WhatsApp, and keep them working. A person approves anything important.</p></div>
<div class="steps">
<div class="step" data-w="Assess"><h3>AI Kickstart</h3><p>A process audit, ranked opportunities with an ROI estimate, a roadmap, and your first one or two workflows automated.</p></div>
<div class="step" data-w="Build"><h3>Custom AI Agent</h3><p>An agent that reads, checks and acts in your ERP, CRM, email or WhatsApp, built with weekly demos.</p></div>
<div class="step" data-w="Run"><h3>AI Care Plan</h3><p>Monitoring, fixes and improvements once your agents are live.</p></div>
</div>
<div class="btn-row"><a class="btn" href="{{/services/ai-automation/}}">AI strategy &amp; agents in detail</a><a class="btn ghost" href="{{/work/}}">See agents we've built</a><a class="btn ghost" href="{{/pricing/}}">Pricing</a></div>
</div></section>
<section class="band alt"><div class="wrap">""" + supporting_html() + """</div></section>"""

def service_page(path, crumb, title, desc, eyebrow, h1, lede, svc, sections, faq):
    return dict(path=path, title=title, description=desc, eyebrow=eyebrow, h1=h1, lede=lede,
                crumbs=[("/services/", "Services"), ("/" + path, crumb)], service=svc,
                body=sections, faq=faq)

def deliverables(items):
    return '<div class="grid g3">' + "".join(
        f'<div class="edge"><h3>{t}</h3><p>{d}</p></div>' for t, d in items) + "</div>"

WEB = service_page(
 "services/web-development/", "Web design & development",
 "Website Developer in Kenya & East Africa | Sahara Nova",
 "Websites, online stores and web apps for businesses in Kenya and East Africa: fast on mobile, SEO-ready and M-Pesa-ready. Fixed prices from $1,500.",
 "Service · Web design &amp; development",
 "Website development for businesses in Kenya and East Africa",
 "Fast, search-ready websites and online stores that bring in enquiries, built by a senior team in Nairobi at a fixed price.",
 {"name": "Web design and development", "type": "Website design and development", "from": "1500"},
 """<section class="band"><div class="wrap"><div class="grid g2" style="gap:48px">
<div class="prose">
<h2 style="margin-top:0">A website should bring in customers</h2>
<p>For most small businesses, the website is the best salesperson they have. Too many sites are slow, hard to update and invisible on Google. We build sites to load in under two seconds, rank for the searches your customers make, and make it obvious what to do next.</p>
<p>When you outsource web development to Sahara Nova you get a designer, a developer and an SEO specialist working as one team. Keyword research shapes the sitemap, the sitemap shapes the design, and the site launches ready to rank.</p>
<h3>What we build</h3>
<ul>
<li><strong>Marketing websites</strong> for service businesses, consultancies and B2B companies</li>
<li><strong>E-commerce stores</strong> on Shopify or WooCommerce, with payments, shipping and product SEO</li>
<li><strong>Landing pages</strong> for campaigns, built to convert and tested with analytics</li>
<li><strong>Web apps and portals</strong>: booking systems, client dashboards, membership sites</li>
<li><strong>Redesigns and migrations</strong> that keep your existing Google rankings through proper redirects</li>
</ul>
<h3>Built for your market</h3>
<p>Selling in Kenya or East Africa? We build M-Pesa checkouts and WhatsApp ordering into your site. See <a href="{{/east-africa/}}">web design for East African businesses</a> and our <a href="{{/blog/mpesa-stk-push-integration-guide/}}">M-Pesa STK Push guide</a>. Want your site to answer questions and capture leads around the clock? See the <a href="{{/work/#support-and-lead-intake-agents}}">support and lead-intake agents</a> we've built.</p>
<h3>Technology</h3>
<p>We choose the stack that fits your team, not our favourite. That might be WordPress if you want to edit content yourself, Shopify for commerce, Webflow for marketing teams, or custom Next.js and static builds when speed and flexibility matter most.</p>
</div>
<div class="grid" style="align-content:start">
<div class="plan feature"><span class="tag">Most popular</span><h3>Website Launch</h3><div class="price">$1,500 <small>from, fixed price</small></div>
<ul><li>Up to 6 pages, custom design</li><li>Mobile-first, Core Web Vitals optimised</li><li>On-page SEO, schema &amp; sitemap</li><li>Analytics &amp; Search Console setup</li><li>Live in 2–3 weeks</li></ul><a class="btn" href="{{/contact/}}">Get a quote</a></div>
<div class="plan"><h3>Growth Website</h3><div class="price">$3,500 <small>from</small></div><ul><li>Up to 15 pages + blog/CMS</li><li>Conversion tracking &amp; CRM forms</li><li>Keyword map &amp; 3 launch articles</li></ul></div>
<div class="plan"><h3>E-commerce Website</h3><div class="price">$4,500 <small>from</small></div><ul><li>Shopify or WooCommerce</li><li>Up to 50 products loaded</li><li>Payments, shipping, product schema</li></ul></div>
</div>
</div></div></section>
<section class="band alt"><div class="wrap"><div class="sec-head"><p class="label">Included in every build</p><h2>How much does a website cost in Kenya?</h2>
<p>Our fixed packages start at $1,500 for a Website Launch site, with Growth and E-commerce Website packages above it, all priced in USD and payable in KES by bank transfer. For the wider market, from KES 15,000 template sites to custom builds, and the yearly costs to budget for after launch, read our guide to <a href="{{/blog/website-cost-in-kenya/}}">how much a website costs in Kenya in 2026</a>. Full package details are on our <a href="{{/pricing/}}">pricing page</a>.</p>
<p>We build for businesses across Nairobi, Kenya and East Africa, and for clients abroad. Need more than a website? See our <a href="{{/services/ai-automation/}}">AI automation services</a> and <a href="{{/east-africa/}}">how we work with East African businesses</a>.</p>

<h2>The details that make a site rank and convert</h2></div>""" +
 deliverables([("Speed", "Optimised images, minimal scripts and good hosting, aiming for green Core Web Vitals on mobile."),
               ("Search foundations", "Clean URLs, unique titles and meta descriptions, schema markup, XML sitemap and internal linking."),
               ("Accessibility", "Semantic HTML, keyboard navigation and colour contrast checked against WCAG 2.2 AA."),
               ("Measurement", "GA4 or Plausible, Search Console and conversion events on every form and button that matters."),
               ("Security", "HTTPS, security headers, spam-protected forms and automatic backups."),
               ("Handover", "Training video, admin access and full ownership of code and content.")]) +
 "</div></section>",
 [("How long does it take to build a small business website?", "A Website Launch project usually goes live in 2–3 weeks. A Growth Website takes 4–6 weeks and e-commerce 4–8 weeks, depending on content and product count."),
  ("Can you redesign my website without losing Google rankings?", "Yes. We crawl your current site, map every URL to its new equivalent, set up 301 redirects and monitor Search Console after launch to protect your rankings."),
  ("Will I be able to edit the website myself?", "Yes. If you want to edit content yourself we build on a CMS such as WordPress, Webflow or Shopify, and we include a short training video."),
  ("Do you write the content?", "We can. Our SEO team writes page copy based on keyword research, or we can polish content you supply.")])

SOFT = service_page(
 "services/software-development/", "Custom software & apps",
 "Custom Software Development for Small Businesses | Nairobi",
 "MVPs, internal tools and mobile apps built in weekly sprints by a senior Nairobi team, with a demo link every Friday. MVPs from $8,000.",
 "Service · Custom software &amp; apps",
 "Custom software development for small businesses",
 "MVPs, internal tools and mobile apps, scoped tightly, built in weekly sprints and handed over with clean, documented code.",
 {"name": "Custom software and app development", "type": "Software development", "from": "8000"},
 """<section class="band"><div class="wrap"><div class="grid g2" style="gap:48px">
<div class="prose">
<h2 style="margin-top:0">Software that fits how your business works</h2>
<p>Off-the-shelf tools only take you so far. Eventually you need a customer portal, an internal dashboard, or a product of your own. We help small and mid-sized businesses build that software without a full in-house engineering team.</p>
<h3>What we build</h3>
<ul>
<li><strong>MVPs and SaaS products:</strong> from idea to a first version live in 6–10 weeks</li>
<li><strong>Internal tools:</strong> dashboards, admin panels, quoting and inventory systems</li>
<li><strong>Customer portals:</strong> bookings, accounts, document sharing, payments</li>
<li><strong>Mobile apps:</strong> cross-platform iOS and Android with React Native or Flutter</li>
<li><strong>Integrations:</strong> connecting your CRM, accounting, payments and data sources through APIs</li>
</ul>
<h3>How we work</h3>
<p>Every project starts with a paid discovery week ($800, credited to the build if you go ahead). We map the users, the core workflows and the smallest version worth shipping. After that we build in one-week sprints, and you get a working demo link every Friday. You can change priorities between sprints without renegotiating the whole contract.</p>
<h3>Recent work</h3>
<p>We've built an <a href="{{/work/#odoo-order-to-cash-agent}}">order-to-cash agent for an Odoo ERP client</a> (see <a href="{{/blog/automate-email-orders-into-odoo-with-ai/}}">how to automate email orders into Odoo</a>) and a <a href="{{/work/#loan-top-up-agent}}">loan top-up agent for a digital lender</a>. If you're weighing up an offshore team, read <a href="{{/why-kenya/}}">why companies hire developers in Kenya</a>.</p>
<h3>Typical stack</h3>
<p>TypeScript, React and Next.js, Node.js, Python, PostgreSQL, React Native and Flutter, hosted on AWS, Google Cloud, Vercel or your own infrastructure.</p>
</div>
<div class="grid" style="align-content:start">
<div class="plan feature"><span class="tag">Start here</span><h3>MVP / Web App</h3><div class="price">$8,000 <small>from</small></div>
<ul><li>$800 discovery week (credited) &amp; clickable prototype</li><li>Design + build of core features</li><li>Weekly demos, fixed milestones</li><li>Deployment, docs &amp; handover</li></ul><a class="btn" href="{{/contact/}}">Scope my project</a></div>
<div class="plan"><h3>Dedicated Developer</h3><div class="price">$6,000 <small>/mo per developer, from</small></div><ul><li>Full-time engineer on your hours</li><li>Managed by our tech lead</li><li>Scale up or down monthly</li></ul></div>
</div>
</div></div></section>""",
 [("How much does it cost to build an MVP?", "Most MVPs we scope fall between $8,000 and $30,000, depending on the number of user roles, integrations and platforms. A discovery week gives you a fixed, itemised quote."),
  ("Fixed price or hourly?", "Discovery and well-defined projects are fixed price. Ongoing product work runs on a monthly Dedicated Developer plan, so you can change priorities freely."),
  ("Is outsourcing software development to Kenya safe?", "We sign NDAs and IP assignment clauses, use your repositories or give you access to ours from day one, and follow GDPR-aligned data practices. You own all the code."),
  ("Can you take over an existing codebase?", "Yes. We start with a code audit covering architecture, security and test coverage, then propose a plan to stabilise it and keep building.")])

SEO = service_page(
 "services/digital-marketing-seo/", "Digital marketing & SEO",
 "SEO Services for Small Businesses | Sahara Nova",
 "Affordable SEO services for small businesses: technical SEO and AEO for AI search, keyword strategy, content and link building, plus Google Ads. From $900.",
 "Service · Digital marketing &amp; SEO",
 "SEO services for small businesses",
 "Technical SEO, content and paid campaigns that compound into a steady flow of inbound leads, reported in plain English every month.",
 {"name": "SEO, AEO and digital marketing", "type": "Search engine optimisation", "from": "900"},
 """<section class="band"><div class="wrap"><div class="grid g2" style="gap:48px">
<div class="prose">
<h2 style="margin-top:0">Be found by customers who are already searching</h2>
<p>SEO is the marketing channel that keeps paying after you stop spending. We fix the technical problems that hold your site back, target the keywords your buyers search for, and publish content that earns rankings and links.</p>
<h3>Our SEO process</h3>
<ol>
<li><strong>Technical audit:</strong> crawlability, indexing, Core Web Vitals, schema, duplicate content and redirects</li>
<li><strong>Keyword map:</strong> every important page gets one primary search intent and a clear job</li>
<li><strong>On-page optimisation:</strong> titles, headings, internal links and content improvements</li>
<li><strong>Content:</strong> articles built around topic clusters that support your service pages</li>
<li><strong>Authority:</strong> digital PR, directory citations and relevant, earned backlinks</li>
<li><strong>Reporting:</strong> rankings, traffic and, most importantly, leads, every month</li>
</ol>
<h3>SEO built into every website</h3>
<p>Every site we build ships with the technical foundations already in place. See our <a href="{{/services/web-development/}}">web design and development</a> service, or compare packages on the <a href="{{/pricing/}}">pricing page</a>.</p>
<h3>AEO: being the answer in AI search</h3>
<p>Answer engine optimisation (AEO) is SEO for the answers people now get from Google's AI Overviews, ChatGPT, Perplexity and similar tools. These systems summarise the web and cite sources, so the aim is to be one of the sources they cite. In practice that means content that answers specific questions clearly, accurate structured data, consistent business details across the web, and making sure the crawlers these tools use can reach your site. Good SEO and AEO overlap heavily, so both are built into our SEO packages. No one controls what an AI tool cites, so we report what we see rather than promise placements.</p>
<h3>Paid media</h3>
<p>SEO takes months to compound. When you need leads sooner, we run Google Ads and Meta campaigns with proper conversion tracking, so you can see which campaigns bring in enquiries.</p>
<div class="callout"><p><strong>Honest timelines:</strong> we plan on long-tail rankings in 3–6 months and competitive terms in 9–18 months. Google itself gives no timeline, and anyone promising page one in a few weeks is guessing.</p></div>
</div>
<div class="grid" style="align-content:start">
<div class="plan feature"><span class="tag">One-off</span><h3>SEO &amp; AEO Foundation</h3><div class="price">$900 <small>from</small></div>
<ul><li>Full technical audit + fixes that need no developer time</li><li>Keyword research &amp; page map</li><li>AEO setup: structured data, FAQ markup and AI-crawler access</li><li>Google Business Profile &amp; Search Console</li><li>Prioritised 90-day roadmap</li></ul><a class="btn" href="{{/contact/}}">Book an audit</a></div>
<div class="plan"><h3>SEO, AEO &amp; Content Retainer</h3><div class="price">$750 <small>/month, from</small></div><ul><li>2 optimised articles a month, written to answer real questions</li><li>On-page improvements &amp; link building</li><li>AI-answer visibility checks for your key questions</li><li>Monthly report and strategy call</li></ul></div>
</div>
</div></div></section>""",
 [("What is AEO, and is it different from SEO?", "AEO (answer engine optimisation) aims to make your business one of the sources AI tools such as Google's AI Overviews, ChatGPT and Perplexity cite in their answers. It builds on SEO: clear answers to real questions, accurate structured data, consistent business details and crawler access. We include both in our SEO packages, and we report what AI tools cite rather than promise placements."),
  ("How long does SEO take to work?", "We plan on early movement on long-tail keywords within 3–6 months and competitive terms in 9–18 months, but nobody can promise a timeline. Technical fixes can show results sooner if your site had indexing problems."),
  ("Do you guarantee first-page rankings?", "No. Nobody controls Google's rankings. We commit to the work, the process and transparent reporting on rankings, traffic and leads."),
  ("Do you offer white-label SEO for agencies?", "Yes. We deliver audits, content and technical fixes under your brand, with your client reporting templates."),
  ("What's included in a monthly SEO report?", "Organic traffic, keyword rankings, Search Console impressions and clicks, conversions from organic search, work completed and next month's priorities.")])

AI = service_page(
 "services/ai-automation/", "AI strategy & agents",
 "AI Automation & AI Agents for Businesses in Kenya | Sahara Nova",
 "AI strategy, agents and automation for businesses in Kenya and East Africa: KES 5.4M in loan applications in week one, lead replies ~5 days → instant.",
 "Service · AI strategy &amp; agents",
 "AI automation and AI agents for businesses in Kenya and East Africa",
 "We help businesses adopt AI properly: find the processes worth automating, build agents that work inside your existing systems, and keep them running. Based in Nairobi, working across East Africa and worldwide.",
 {"name": "AI and business process automation", "type": "Business process automation", "from": "1200"},
 """<section class="band"><div class="wrap"><div class="grid g2" style="gap:48px">
<div class="prose">
<h2 style="margin-top:0">Results from agents we've built</h2>
<div class="grid g2" style="gap:16px;margin:18px 0 8px">
<div class="edge"><span class="fig">KES 5.4M</span><p>in loan top-up applications taken in during a Kenyan lender's first week with its AI agent. A credit analyst still makes every decision.</p></div>
<div class="edge"><span class="fig">~5 days → instant</span><p>average reply time to new leads after a CRM agent took over first replies across WhatsApp, email, Instagram and Facebook.</p></div>
</div>
<p class="meta">Built by our founder, James, in a previous role as an implementation engineer. Client names withheld. <a href="{{/work/}}">Read the case studies</a>.</p>
<p>We work in three stages: <strong>assess</strong> where AI pays off, <strong>build</strong> agents inside your systems, then <strong>run</strong> them with monitoring and improvements. You can start at any stage.</p>

<h2 id="assess">1. Assess: find where AI pays off</h2>
<p>Most businesses lose hours every week to manual work: re-keying orders into the ERP, chasing leads, building the same report, answering the same questions. Not all of it is worth automating. We map how the work is done today and pick the processes with a clear payback. Our guide to <a href="{{/blog/which-processes-to-automate-with-ai/}}">choosing which processes to automate with AI</a> explains how we judge them.</p>
<h3>AI Kickstart</h3>
<ul>
<li><strong>Process audit:</strong> how each team's work actually flows, and where time goes</li>
<li><strong>Ranked opportunities:</strong> a list of processes worth automating, from quick wins to bigger agents</li>
<li><strong>ROI estimate:</strong> hours saved or revenue gained for each, against the cost to build and run</li>
<li><strong>Roadmap:</strong> what to build first, what to leave alone and what needs a person</li>
<li><strong>A first win:</strong> one or two workflows automated, with error alerts and documentation</li>
</ul>
<p>The Kickstart also gets your first one or two workflows automated, so you see a result in about two weeks, not just a report. See <a href="{{/pricing/#kickstart}}">pricing</a>.</p>

<h2 id="build">2. Build: agents that work inside your systems</h2>
<p>An AI agent doesn't just answer questions. It reads, checks and acts in the systems you already run, such as Odoo, SAP, HubSpot, email and WhatsApp, and a person approves anything important. A Custom AI Agent starts with a paid discovery week ($800, credited to the build) that ends in a fixed, itemised quote. Then we build with a demo every week.</p>
<h3>Agents and automations we build</h3>
<ul>
<li><strong>Orders and documents:</strong> emailed orders, PDFs and spreadsheets read into your ERP as quotations for approval. See <a href="{{/blog/automate-email-orders-into-odoo-with-ai/}}">automating email orders into Odoo</a></li>
<li><strong>Leads and CRM:</strong> instant first replies, qualification, follow-ups and a CRM that stays up to date</li>
<li><strong>Lending:</strong> loan top-up offers, application intake and compliant repayment reminders. See <a href="{{/blog/ai-agents-for-lenders-kenya/}}">AI agents for lenders and SACCOs</a></li>
<li><strong>Reporting:</strong> weekly dashboards assembled automatically from ads, CRM and accounting</li>
<li><strong>Operations:</strong> onboarding checklists, reminders, approvals and data syncs between tools</li>
</ul>
<h3>Tools</h3>
<p>We connect agents through each system's API, and use Make, Zapier or n8n for fast, maintainable workflows where they fit. When a no-code tool isn't enough, we write custom code with leading AI model APIs. Every agent ships with documentation and error alerts, so nothing fails silently.</p>

<h2 id="run">3. Run: monitoring and improvement</h2>
<p>An agent needs looking after once it's live: prompts and knowledge go out of date, systems change and edge cases turn up. Our <strong>AI Care Plan</strong>, from $250 a month, covers monitoring, error alerts, fixes, prompt and knowledge updates and a monthly review. Running costs, such as AI model usage, WhatsApp message fees and automation plans, are billed at cost. Our guide to <a href="{{/blog/ai-automation-cost-kenya/}}">AI automation costs in Kenya</a> breaks down all three cost layers.</p>

<h3>Where chat assistants fit</h3>
<p>A chat assistant on your website or WhatsApp is often the front door to an agent: it answers from your own documents, asks the qualifying questions and hands over to a person. We build it as part of a Custom AI Agent, connected to your CRM, rather than as a standalone bot. See <a href="{{/blog/whatsapp-ai-chatbot-rules-and-costs-2026/}}">WhatsApp AI rules and costs</a>, or try Nia, our own agent, in the chat on this page.</p>
<h3>Built for Kenyan and East African businesses</h3>
<p>Our agents work where your customers already are: WhatsApp, SMS, Instagram and Facebook, in English or Swahili. They connect to M-Pesa payments, and they follow Kenya's Data Protection Act on consent and opt-outs. We work in person in Nairobi and remotely across East Africa and beyond. See <a href="{{/east-africa/}}">how we work with East African businesses</a>.</p>
<h3>Responsible AI</h3>
<p>We keep a human in the loop for anything customer-facing, minimise the personal data sent to AI services, and document which models and vendors process your data.</p>
</div>
<div class="grid" style="align-content:start">
<div class="sec-head" style="margin:0"><p class="label">Three offers</p><h3>Assess, build, run</h3></div>
<div class="plan feature"><span class="tag">Assess</span><h3>AI Kickstart</h3><p>Audit, ROI estimate, roadmap and your first 1–2 workflows live.</p></div>
<div class="plan"><span class="tag">Build</span><h3>Custom AI Agent</h3><p>An agent inside your ERP, CRM, email or WhatsApp. Website and WhatsApp assistants included.</p></div>
<div class="plan"><span class="tag">Run</span><h3>AI Care Plan</h3><p>Monitoring, fixes and improvements once it's live.</p></div>
<div class="btn-row"><a class="btn" href="{{/contact/}}">Book a 30-minute AI call</a><a class="btn ghost" href="{{/pricing/}}">See pricing</a></div>
</div>
</div></div></section>
<section class="band"><div class="wrap"><div class="sec-head"><p class="label">Watch an agent work</p><h2>From an emailed order to an approved quotation</h2>
<p class="lede">This is the order agent built for an Odoo ERP client. Each step used to be done by hand. Hover over or tap a step to see what the agent does. Our guide explains <a href="{{/blog/automate-email-orders-into-odoo-with-ai/}}">how to automate email orders into Odoo</a> step by step.</p></div>""" + flow_fig("odoo-order-to-cash-agent") + """
<div class="btn-row"><a class="btn ghost" href="{{/work/#odoo-order-to-cash-agent}}">Read the case study</a></div></div></section>""" + cases_band("Our work", "AI agents we've built"),
 [("What can a small business automate?", "Good candidates are frequent, rule-based and digital: lead routing, follow-up emails, invoicing reminders, reporting, data entry between tools and first-line support questions."),
  ("Do I need to change my existing software?", "Usually not. We connect the tools you already use, such as Odoo, HubSpot, Pipedrive, Xero, QuickBooks, Google Workspace, Microsoft 365 or Shopify, through their APIs."),
  ("Can you build AI agents for Odoo or HubSpot?", "Yes. We have built an agent that reads emailed orders, including PDFs and spreadsheets, checks stock and prepares quotations in Odoo for approval, and a HubSpot agent that follows up with leads, sets reminders and keeps the CRM up to date. See our <a href=\"{{/work/}}\">case studies</a>, our guide to <a href=\"{{/blog/automate-email-orders-into-odoo-with-ai/}}\">automating email orders into Odoo</a>, or our comparison of <a href=\"{{/blog/hubspot-breeze-vs-custom-ai-agent/}}\">HubSpot's own agents vs a custom agent</a>, or our <a href=\"{{/blog/hubspot-agent-builder/}}\">guide to HubSpot Agent Builder</a>."),
  ("Is our data safe with AI tools?", "We choose business-tier AI services that don't train on your data, minimise what's sent, and document every data flow. We sign a data processing agreement on request."),
  ("How do you measure ROI?", "Before building, we estimate hours saved per month. After launch, we track runs and time saved so you can see the payback."),
  ("How much does AI automation cost in Kenya?", "Our AI Kickstart, with the process audit, a roadmap and one to two workflows automated, starts at $1,200. A Custom AI Agent that acts in your ERP, CRM or WhatsApp, website and WhatsApp assistants included, starts at $3,500. Kenyan clients pay the same published prices, in USD or KES by bank transfer. See our <a href=\"{{/pricing/}}\">pricing</a> and our guide to <a href=\"{{/blog/ai-automation-cost-kenya/}}\">AI automation costs in Kenya</a>."),
  ("Do you only work with businesses in Kenya?", "No. We're based in Nairobi and work with businesses across East Africa and worldwide. Our working day overlaps 6–8 hours with the UK and Europe."),
  ("What does it cost to run an AI agent?", "Running costs are billed at cost: AI model usage, WhatsApp message fees and any automation plan such as Make, Zapier or n8n. Our AI Care Plan, from $250 a month, covers monitoring, fixes and updates. Our guide to <a href=\"{{/blog/ai-automation-cost-kenya/}}\">AI automation costs in Kenya</a> breaks down all three cost layers.")])

WHY_KENYA_BODY = """<section class="band"><div class="wrap">
<div class="cta">
<p class="label" style="color:#F2B544">Working with Sahara Nova from abroad</p>
<h2>Senior work on your hours, at a fraction of onshore agency rates</h2>
<p>You get senior work and fast turnaround from a founder-led team in Nairobi. Our 08:00–18:00 EAT day overlaps 6–8 hours with the UK and Europe, and the first 1–2 hours of the US East Coast day.</p>
<div class="clock" role="group" aria-label="Current local times" style="margin-top:8px">
<div class="home"><b data-tz="Africa/Nairobi">--:--</b><span>Nairobi · us</span></div>
<div><b data-tz="Europe/London">--:--</b><span>London</span></div>
<div><b data-tz="Europe/Berlin">--:--</b><span>Berlin</span></div>
<div><b data-tz="Asia/Dubai">--:--</b><span>Dubai</span></div>
<div><b data-tz="America/New_York">--:--</b><span>New York</span></div>
</div>
</div>
<div class="grid g3" style="margin-top:32px">
<div class="edge"><span class="fig">40–60%</span><h3>Lower cost</h3><p>Offshore rates can run 40–60% below onshore agencies (Qubit Labs, 2026), and Kenyan rates sit well below UK, EU and US agencies. We pass that saving on, with James leading your project.</p></div>
<div class="edge"><span class="fig">UTC+3</span><h3>Your working day</h3><p>East Africa Time overlaps most of the European day. Calls happen live, and feedback gets same-day answers.</p></div>
<div class="edge"><span class="fig">2 days</span><h3>Fast quotes, faster sprints</h3><p>A written proposal within two working days of our call. Weekly demos after that, so you always see progress.</p></div>
</div>
</div></section>
<section class="band" style="padding-top:0"><div class="wrap"><div class="grid g2" style="gap:48px">
<div class="prose">
<h2 style="margin-top:0">Africa's tech hub, in Europe's working day</h2>
<p>Nairobi, nicknamed the "Silicon Savannah", is home to a large and growing community of software engineers, designers and digital marketers. M-Pesa, the mobile money platform that changed payments in Kenya, launched and scaled here, and the city's fintech, e-commerce and startup scene keeps producing experienced tech talent.</p>
<h3>1. Time zone overlap</h3>
<p>Kenya runs on East Africa Time (UTC+3) all year, with no daylight saving. That gives you 6–8 hours of live overlap with the UK and Europe, the same time zone as Saudi Arabia and Qatar (one hour behind the UAE), and 1–2 hours at the start of the US East Coast day. That is more overlap with Europe than South Asia offers.</p>
<h3>2. English-first communication</h3>
<p>English is an official language of Kenya and the language of business, university and government, so briefs, calls and documentation need no translation.</p>
<h3>3. Cost</h3>
<p>Kenyan agency rates generally range from under $25 to $99 an hour, compared with $50–$199 in Western Europe and up to $300 in major US cities. Qubit Labs estimates that offshore prices can be 40–60% lower than onshore rates.</p>
<h3>4. Legal and commercial familiarity</h3>
<p>Kenya's legal system is based on English common law, and its Data Protection Act 2019 closely follows GDPR principles. Contracts, NDAs and data processing agreements will look familiar to UK and EU businesses.</p>
<h3>What does it cost?</h3>
<p>For project-level prices and a comparison with other outsourcing regions, read our guide to <a href="{{/blog/outsourcing-web-development-to-kenya/}}">the cost of outsourcing web development to Kenya</a>, or see <a href="{{/pricing/}}">our published prices</a>. You can also <a href="{{/about/}}">meet the team behind Sahara Nova</a>.</p>
<h3>How to choose a Kenyan agency</h3>
<ul>
<li>Ask to meet the people who will actually do the work.</li>
<li>Insist on weekly demos and access to the code repository from day one.</li>
<li>Check reviews on independent platforms such as Clutch and GoodFirms.</li>
<li>Agree on communication hours, tools and response times in writing.</li>
<li>Make sure IP assignment and confidentiality are in the contract.</li>
</ul>
</div>
<div class="grid" style="align-content:start;gap:20px">
<div class="table-wrap"><table><thead><tr><th>Your city</th><th>Your 09:00 is</th><th>Overlap*</th></tr></thead><tbody>
<tr><td>London (BST)</td><td class="num">11:00 EAT</td><td class="num">7 h</td></tr>
<tr><td>Berlin / Paris (CEST)</td><td class="num">10:00 EAT</td><td class="num">8 h</td></tr>
<tr><td>Dubai (GST)</td><td class="num">08:00 EAT</td><td class="num">8 h</td></tr>
<tr><td>New York (EDT)</td><td class="num">16:00 EAT</td><td class="num">2 h</td></tr>
<tr><td>Sydney (AEST)</td><td class="num">02:00 EAT</td><td class="num">async</td></tr>
</tbody></table><p class="meta" style="padding:0 16px 14px">*Against a 09:00–17:00 day at your end and our 08:00–18:00 EAT core hours. Summer time shown; in winter, UK and EU overlap drops by one hour.</p></div>
<div class="table-wrap"><table><thead><tr><th>Region</th><th>Typical agency rate</th></tr></thead><tbody>
<tr><td>US (major cities)</td><td class="num">$50–$300/h</td></tr>
<tr><td>Western Europe &amp; UK</td><td class="num">$50–$199/h</td></tr>
<tr><td>Eastern Europe</td><td class="num">$25–$149/h</td></tr>
<tr><td>Kenya</td><td class="num">&lt;$25–$99/h</td></tr>
</tbody></table><p class="meta" style="padding:0 16px 14px">Source: <a href="https://qubit-labs.com/?p=8417">Qubit Labs, Offshore Software Development Rates by Country</a>, updated April 2026.</p></div>
</div>
</div></div></section>"""

PRICING_BODY = """<section class="band"><div class="wrap">
<div class="sec-head"><p class="label">Three offers</p><h2>Assess, build, run</h2><p class="lede">Start with a Kickstart, build an agent once the payback is clear, and keep it running with a Care Plan. Every project starts with a free 30-minute call and gets a written, fixed quote within two working days of it.</p></div>
""" + offer_cards() + """
<p class="meta" style="margin-top:14px">Prices are starting points in USD; Kenyan clients can pay in KES by bank transfer at the day's exchange rate. Your fixed quote depends on scope and integrations, and lists third-party costs separately.</p>
</div></section>
<section class="band alt" id="other-services"><div class="wrap">
<div class="sec-head"><p class="label">When the work needs it</p><h2>Software, websites and SEO</h2>
<p class="lede">The same team builds the software, websites and search visibility around your AI work. These are quoted the same way: a free call, then a fixed quote.</p></div>
<details class="reveal" data-offer="Other services"><summary>See software, website and SEO prices</summary>
<div class="table-wrap" style="margin-top:16px"><table><thead><tr><th>Service</th><th>From</th><th>Includes</th></tr></thead><tbody>
<tr><td><strong><a href="{{/services/web-development/}}">Website Launch</a></strong></td><td class="num">$1,500</td><td>Up to 6 pages, custom design, on-page SEO, analytics; 2–3 weeks</td></tr>
<tr><td><strong>Growth Website</strong></td><td class="num">$3,500</td><td>Up to 15 pages, CMS/blog, conversion tracking, keyword map + 3 articles; 4–6 weeks</td></tr>
<tr><td><strong>E-commerce Website</strong></td><td class="num">$4,500</td><td>Shopify or WooCommerce, up to 50 products, payments and shipping; 4–8 weeks</td></tr>
<tr><td><strong><a href="{{/services/software-development/}}">MVP / Web App</a></strong></td><td class="num">$8,000</td><td>$800 discovery week (credited), core features, weekly demos; 6–10 weeks</td></tr>
<tr><td><strong><a href="{{/services/digital-marketing-seo/}}">SEO &amp; AEO Foundation</a></strong></td><td class="num">$900</td><td>Technical audit and quick fixes, keyword map, AEO setup, Google Business Profile, 90-day roadmap</td></tr>
<tr><td><strong>SEO, AEO &amp; Content Retainer</strong></td><td class="num">$750/mo</td><td>2 articles a month, on-page work, link building, AI-answer checks, monthly report</td></tr>
<tr><td><strong>Website Care Plan</strong></td><td class="num">$150/mo</td><td>Hosting, updates, backups, uptime monitoring, 2 hours of changes</td></tr>
<tr><td><strong>Ad Management</strong></td><td class="num">$500/mo</td><td>Google or Meta campaigns and conversion tracking (ad spend separate)</td></tr>
<tr><td><strong>Dedicated Developer</strong></td><td class="num">$6,000/mo</td><td>Full-time engineer on your hours</td></tr>
</tbody></table></div>
<p class="meta" style="margin-top:10px">SEO &amp; AEO Foundation fixes cover anything that needs no developer time; larger fixes are quoted separately. Mobile apps, and M-Pesa integration for an existing site, are quoted after discovery.</p>
</details>
<p class="meta" style="margin-top:18px">Projects: 50% to start, 50% on launch. Monthly plans: paid in advance, cancel with 30 days' notice. Prices exclude any applicable taxes.</p>
</div></section>"""

PRICING_FAQ = [
 ("Why only three offers?", "Because most AI work follows the same path: find where AI pays off (AI Kickstart), build the agent that captures it (Custom AI Agent), then keep it running (AI Care Plan). Website and WhatsApp assistants are part of a Custom AI Agent, not a separate product. Software, websites and SEO are quoted separately when the work needs them."),
 ("How much does a website cost for a small business?", "A professional small business website with custom design and on-page SEO typically costs $1,500–$5,000 with us. UK agencies typically charge £3,000–£5,000 for a five-page site, and UK freelancers £1,500–£3,000 (Whito, October 2026). E-commerce and web apps cost more because of payments, integrations and custom features."),
 ("Why are your prices lower than UK or US agencies?", "Our team is based in Nairobi, where operating costs are lower. You get the same process and quality standards, with the saving passed on to you."),
 ("Are there hidden costs?", "No. Your quote lists everything, including third-party costs such as hosting, premium plugins, stock images, ad spend, AI model usage, WhatsApp message fees and automation plans such as Make, Zapier or n8n. You pay those directly or we pass them through at cost."),
 ("Which currencies and payment methods do you accept?", "We invoice in US dollars, paid by bank transfer. Clients in Kenya can also pay the equivalent in Kenyan shillings by bank transfer."),
]

TEAM_SECTION = """<section class="band alt" id="team"><div class="wrap">
<div class="sec-head"><p class="label">The team</p><h2>Who you'll work with</h2>
<p class="lede">Founder-led. James leads every project and specialists join for design, engineering and SEO, so the person on your first call is accountable for the result.</p></div>
<div class="grid g2" style="gap:48px;align-items:start">
<div class="plan"><p class="label">""" + FOUNDER["role"] + """</p><h3 style="font-size:1.5rem">""" + FOUNDER["name"] + """</h3>
<p>""" + FOUNDER["bio"] + """</p>
<p class="meta">Based in Nairobi · English and Swahili</p></div>
<div class="prose"><h3 style="margin-top:0">What that means for your project</h3>
<ul>
<li><strong>Business systems first.</strong> An ERP implementation background means we start from how your business actually runs, not from a template.</li>
<li><strong>AI that has shipped.</strong> Our agents run in real lending, ERP and CRM workflows. See <a href="{{/work/}}">our case studies</a>.</li>
<li><strong>One accountable lead.</strong> Specialists join for design, engineering and SEO, and one person owns the result.</li>
</ul>
<p>Follow Sahara Nova on <a href="https://www.linkedin.com/company/saharanova/" rel="noopener">LinkedIn</a>.</p></div>
</div></div></section>
"""

ABOUT_BODY = """<section class="band"><div class="wrap"><div class="grid g2" style="gap:48px">
<div class="prose">
<h2 style="margin-top:0">Why we started Sahara Nova</h2>
<p>Plenty of businesses have tried AI as a chatbot added to the website, and seen little change. The value sits in the processes underneath: orders, leads, applications and approvals, running in systems such as Odoo, SAP and HubSpot.</p>
<p>We started Sahara Nova in Nairobi to work on that layer, for businesses across East Africa and beyond. We start from how the business actually runs, automate the steps that pay off, keep a person in charge of the decisions, and stay on to run what we build. Software, websites and SEO sit in the same team, so the work around the AI gets done too.</p>
<p>The name comes from two ideas. The <em>Sahara</em> stands for where we come from, a young continent, with a median age of about 19. A <em>nova</em> is a star that suddenly shines brighter, which is what we want every client's business to do online.</p>
<h3>How we work</h3>
<ul>
<li><strong>Founder-led.</strong> James leads every project, and specialists join for design, engineering and SEO.</li>
<li><strong>Transparent by default.</strong> Published pricing, fixed quotes, weekly demos, and your code in your repository.</li>
<li><strong>Measured outcomes.</strong> We agree success metrics up front, such as leads, speed or hours saved, and report on them.</li>
<li><strong>Long-term thinking.</strong> We build things your team can maintain, and we stay available after launch.</li>
</ul>
</div>
<div class="grid" style="align-content:start;gap:18px">
<div class="edge"><span class="fig">Nairobi</span><p>Headquartered in Kenya's tech capital, working with businesses across East Africa and beyond.</p></div>
<div class="edge"><span class="fig">EAT</span><p>Core hours 08:00–18:00 East Africa Time, Monday to Friday.</p></div>
<div class="edge"><span class="fig">USD · KES</span><p>Invoiced in US dollars, or shillings in Kenya.</p></div>
</div>
</div></div></section>
""" + TEAM_SECTION + """<section class="band" id="how-we-work"><div class="wrap">
<div class="sec-head"><p class="label">How a typical website project runs</p><h2>From first call to launch in about four weeks</h2><p class="lede">Software and AI projects follow the same rhythm: a short discovery, a fixed plan, then weekly demos until launch.</p></div>
<div class="steps">
<div class="step" data-w="Day 1"><h3>Discovery call</h3><p>30 minutes on goals, audience and budget. You get a fixed quote within two working days of the call.</p></div>
<div class="step" data-w="Week 1"><h3>Strategy &amp; design</h3><p>Keyword research, sitemap and page designs, all approved before we write any code.</p></div>
<div class="step" data-w="Weeks 2–3"><h3>Build &amp; content</h3><p>Development with weekly demo links. SEO, analytics and schema are built in from day one.</p></div>
<div class="step" data-w="Week 4"><h3>Launch &amp; grow</h3><p>Go live, submit to Google, then optional monthly SEO and care plans.</p></div>
</div>
</div></section>
<section class="band"><div class="wrap"><div class="grid g3">
<a class="service" href="{{/work/}}"><h3>See our work</h3><p>AI agents we've built for lending, ERP and CRM teams, with real results.</p><span class="more">View case studies →</span></a>
<a class="service" href="{{/why-kenya/}}"><h3>Working with us from abroad</h3><p>Time zone overlap, English-first communication and fair rates.</p><span class="more">Why Kenya →</span></a>
<a class="service" href="{{/east-africa/}}"><h3>Based in East Africa?</h3><p>Meet us in Nairobi. We build for M-Pesa, WhatsApp and mobile-first customers.</p><span class="more">Kenya &amp; East Africa →</span></a>
</div></div></section>"""

CONTACT_INTRO = """<section class="band" style="padding-bottom:0"><div class="wrap"><p class="lede" style="max-width:68ch">Planning an AI agent or automation? See <a href="{{/services/ai-automation/}}">what we build</a> and <a href="{{/pricing/}}">our prices</a> first, or just send a short description below. We meet clients in Nairobi and work remotely across East Africa and beyond.</p></div></section>
"""

CONTACT_BODY = """<section class="band"><div class="wrap"><div class="grid g2" style="gap:48px;align-items:start">
<form class="contact" name="contact" method="POST" action="/thanks/" data-netlify="true" netlify-honeypot="company_website" data-email=\"""" + SITE["email"] + """\">
<input type="hidden" name="form-name" value="contact">
<p class="hp"><label for="company_website">Leave this empty</label><input id="company_website" name="company_website" tabindex="-1" autocomplete="off"></p>
<div class="form-row">
<div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required></div>
<div class="field"><label for="f-email">Work email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
</div>
<div class="form-row">
<div class="field"><label for="f-company">Company &amp; website</label><input id="f-company" name="company" autocomplete="organization"></div>
<div class="field"><label for="f-country">Country</label><input id="f-country" name="country" autocomplete="country-name"></div>
</div>
<div class="form-row">
<div class="field"><label for="f-service">What do you need?</label><select id="f-service" name="service">
<option>AI strategy / assessment</option><option>AI &amp; automation</option><option>New website</option><option>E-commerce store</option><option>Custom software / MVP</option><option>Mobile app</option><option>SEO / digital marketing</option><option>Dedicated developer</option><option>Not sure yet</option></select></div>
<div class="field"><label for="f-budget">Budget (USD)</label><select id="f-budget" name="budget">
<option>Under $2,000</option><option>$2,000–$5,000</option><option>$5,000–$15,000</option><option>$15,000–$50,000</option><option>$50,000+</option><option>Monthly retainer</option></select></div>
</div>
<div class="field"><label for="f-msg">Tell us about the project</label><textarea id="f-msg" name="message" required placeholder="Goals, timeline, links to examples you like…"></textarea></div>
<p class="form-note">We use your details only to reply to your enquiry. See our <a href="{{/privacy/}}">privacy policy</a>.</p>
<div><button class="btn" type="submit">Send my brief</button></div>
<p class="form-msg" role="status" aria-live="polite"></p>
</form>
<div class="contact-list">
<h2>What happens next</h2>
<div><b>The same working day</b>We reply to confirm we've read your brief and book a 30-minute call. Messages after 16:00 EAT, or at the weekend, get a reply the next working day.</div>
<div><b>Within 2 working days of the call</b>You receive a written proposal with scope, timeline and a fixed price.</div>
<div><b>Email</b><span style="user-select:all">""" + SITE["email"] + """</span></div>
<div><b>WhatsApp</b><a href="https://wa.me/""" + SITE["whatsapp"] + """?text=Hi%20Sahara%20Nova%2C%20I%27d%20like%20to%20ask%20about%20a%20project">""" + SITE["phone"] + """</a> · quickest for a short question</div>
<div><b>Location</b>Nairobi, Kenya · East Africa Time (UTC+3). In-person meetings available in Nairobi.</div>
<div><b>Payment</b>USD or KES by bank transfer</div>
<div><b>Hours</b>Mon–Fri, 08:00–18:00 EAT</div>
</div>
</div></div></section>"""

ANALYTICS_NONE = "this website currently runs no analytics and sets no advertising or tracking cookies."
ANALYTICS_GA = ("only if you click Accept on the cookie bar, we use Google Analytics 4, which sets cookies (_ga, _ga_*) to count visits and see which pages people use: "
                "pages visited, referrer, approximate location (country/city), device and browser. Google does not log or store IP addresses for Analytics 4. "
                "If you decline, no analytics code loads. You can change your choice at any time with the Cookie settings link at the bottom of every page. "
                "We use no advertising cookies.")

PRIVACY_BODY = """<section class="band"><div class="wrap"><div class="prose">
<p><em>Last updated: 15 October 2026</em></p>
<h2>Who we are</h2><p>Sahara Nova ("we", "us") is a digital agency based in Nairobi, Kenya. This policy explains how we handle personal data collected through this website. Contact: """ + SITE["email"] + """.</p>
<h2>What we collect</h2><ul><li><strong>Contact form:</strong> name, email, company, country, budget and project details you choose to send.</li><li><strong>Website chat:</strong> the messages you type into our chat assistant, plus any contact details you choose to share in the conversation. The assistant is an AI agent, and our team may read the conversation to follow up with you.</li><li><strong>Analytics:</strong> """ + (ANALYTICS_GA if SITE["ga4_id"] else ANALYTICS_NONE) + """</li></ul>
<h2>Why we use it</h2><p>To reply to your enquiry, prepare proposals and improve our website. Our lawful bases are your consent and our legitimate interest in responding to business enquiries.</p>
<h2>Sharing and transfers</h2><p>We use trusted processors to run this website and our business, for example website hosting and form handling (Netlify, Inc., USA), our website chat assistant (Lua Global Inc., which runs the AI agent and stores chat conversations), email""" + (", and website analytics (Google LLC, USA, only if you accept analytics cookies)" if SITE["ga4_id"] else "") + """. Some of these providers process data outside Kenya and the EU/UK under appropriate safeguards. We never sell your data.</p>
<h2>Retention</h2><p>Enquiries that don't become projects are deleted after 24 months. Client records are kept as long as required by law.</p>
<h2>Your rights</h2><p>Under Kenya's Data Protection Act 2019 and, where applicable, the EU/UK GDPR, you can request access to, correction of or deletion of your personal data, or object to its processing. Email us and we will respond within 30 days.</p>
</div></div></section>"""

BLOG_BODY = """<section class="band"><div class="wrap"><div class="sec-head"><p class="label">Latest</p><h2>Latest guides</h2></div><div class="grid g2">
<a class="post-card" href="{{/blog/one-ai-agent-across-crm-erp-whatsapp/}}"><span class="meta">Guide · 21 Dec 2026 · 8 min read</span><h3>One AI agent across your CRM, ERP and WhatsApp: when it&rsquo;s worth it</h3><p>When joining your systems with one agent beats each platform&rsquo;s own AI, when it doesn&rsquo;t, and how to design it so it can&rsquo;t do damage.</p><span class="more" style="color:var(--accent-ink);font-weight:600">Read the guide →</span></a>
<a class="post-card" href="{{/blog/how-we-built-our-ai-sales-agents/}}"><span class="meta">Guide · 21 Dec 2026 · 7 min read</span><h3>How we built our own AI sales agents, and what we kept human</h3><p>A prospecting agent and a website agent filing leads into Odoo, the automatic-sending mistake we fixed, and Kenya&rsquo;s data protection rules.</p><span class="more" style="color:var(--accent-ink);font-weight:600">Read the guide →</span></a>
<a class="post-card" href="{{/blog/ai-automation-cost-kenya/}}"><span class="meta">Guide · 16 Nov 2026 · 8 min read</span><h3>AI automation for businesses in Kenya: what it costs and how to choose</h3><p>The three layers of cost, the Kenya-specific checks, and seven questions that separate a serious provider from a demo.</p><span class="more" style="color:var(--accent-ink);font-weight:600">Read the guide →</span></a>
<a class="post-card" href="{{/blog/hubspot-agent-builder/}}"><span class="meta">Guide · 16 Nov 2026 · 7 min read</span><h3>HubSpot Agent Builder: what it can and can&rsquo;t do</h3><p>What agents built inside HubSpot can reach, what they cost in credits, and the point where a custom agent makes more sense.</p><span class="more" style="color:var(--accent-ink);font-weight:600">Read the guide →</span></a>
<a class="post-card" href="{{/blog/whatsapp-ai-chatbot-rules-and-costs-2026/}}"><span class="meta">Guide · 3 Nov 2026 · 9 min read</span><h3>WhatsApp AI chatbots in 2026: rules, costs and what's not allowed</h3><p>Meta's AI-provider rules, the October 2026 pricing change, messaging limits, and how to design a bot that stays compliant.</p><span class="more" style="color:var(--accent-ink);font-weight:600">Read the guide →</span></a>
<a class="post-card" href="{{/blog/automate-email-orders-into-odoo-with-ai/}}"><span class="meta">Guide · 30 Oct 2026 · 9 min read</span><h3>How to automate email orders into Odoo with AI</h3><p>Turn order emails, PDFs and spreadsheets into Odoo quotations, with careful matching, human approval and the API changes to plan for.</p><span class="more" style="color:var(--accent-ink);font-weight:600">Read the guide →</span></a>
<a class="post-card" href="{{/blog/hubspot-breeze-vs-custom-ai-agent/}}"><span class="meta">Guide · 28 Oct 2026 · 8 min read</span><h3>HubSpot's AI agents vs a custom AI agent: which do you need?</h3><p>What Breeze agents do and cost today, when they're the right choice, and when a custom agent is worth building.</p><span class="more" style="color:var(--accent-ink);font-weight:600">Read the guide →</span></a>
<a class="post-card" href="{{/blog/which-processes-to-automate-with-ai/}}"><span class="meta">Guide · 27 Oct 2026 · 8 min read</span><h3>Which processes should you automate with AI? A practical audit</h3><p>Map the work, score each candidate, and choose between simple automation, an AI step or an agent, before you spend anything.</p><span class="more" style="color:var(--accent-ink);font-weight:600">Read the guide →</span></a>
<a class="post-card" href="{{/blog/ai-agents-for-lenders-kenya/}}"><span class="meta">Guide · 27 Oct 2026 · 7 min read</span><h3>AI agents for digital lenders and SACCOs in Kenya</h3><p>How a WhatsApp top-up agent took in KES 5.4M in applications in its first week, with a credit analyst still making every decision.</p><span class="more" style="color:var(--accent-ink);font-weight:600">Read the guide →</span></a>
<a class="post-card" href="{{/blog/website-cost-in-kenya/}}"><span class="meta">Guide · 22 Oct 2026 · 7 min read</span><h3>How much does a website cost in Kenya in 2026?</h3><p>What you get at each price level, from KES 15,000 template sites to custom builds, plus the yearly costs after launch.</p><span class="more" style="color:var(--accent-ink);font-weight:600">Read the guide →</span></a>
<a class="post-card" href="{{/blog/mpesa-stk-push-integration-guide/}}"><span class="meta">Guide · 22 Oct 2026 · 9 min read</span><h3>M-Pesa STK Push integration: a step-by-step guide</h3><p>How Daraja STK Push works, what you need before you start, and the mistakes behind most failed integrations.</p><span class="more" style="color:var(--accent-ink);font-weight:600">Read the guide →</span></a>
<a class="post-card" href="{{/blog/outsourcing-web-development-to-kenya/}}"><span class="meta">Guide · 23 Sep 2026 · 8 min read</span><h3>What it costs to outsource web development to Kenya in 2026, and how to do it well</h3><p>Rates by region, how the EAT time zone overlaps with yours, and a checklist for vetting a Kenyan agency.</p><span class="more" style="color:var(--accent-ink);font-weight:600">Read the guide →</span></a>
</div></div></section>"""

ARTICLE_BODY = """<section class="band"><div class="wrap"><article class="prose">
<p class="meta">Published 23 September 2026 · Updated 28 October 2026 · By <a href="{{/about/#team}}">James Njoroge</a>, founder · 8 min read</p>
<p>If you run a small or mid-sized business in the UK, Europe or the US and are weighing up an offshore team for a new website or app, Kenya, and Nairobi in particular, is worth a close look.</p>
<p>This guide covers what it costs, how the time zones work, where Kenya fits against other outsourcing regions, and how to pick a partner without getting burned.</p>

<h2>Why Kenya?</h2>
<p>Nairobi has built a reputation as the "Silicon Savannah". Mobile money platform M-Pesa launched and scaled here, and the city hosts a busy startup scene, international tech companies and a steady stream of computer science graduates. Three practical factors matter most to a small business buyer:</p>
<ul>
<li><strong>English as a working language.</strong> English is an official language and the default for business and education.</li>
<li><strong>A Europe-friendly time zone.</strong> East Africa Time is UTC+3 all year round.</li>
<li><strong>Competitive rates</strong> for experienced engineers and designers.</li>
</ul>

<h2>How much does it cost to outsource web development to Kenya?</h2>
<p>Published rate guides put Kenyan development rates between under $25 and $99 an hour, depending on seniority and agency size. For comparison:</p>
<div class="table-wrap"><table><thead><tr><th>Region</th><th>Typical hourly rate (USD)</th></tr></thead><tbody>
<tr><td>North America</td><td class="num">$50–$300</td></tr>
<tr><td>Western Europe &amp; UK</td><td class="num">$50–$199</td></tr>
<tr><td>Latin America</td><td class="num">$25–$199</td></tr>
<tr><td>Eastern Europe</td><td class="num">$25–$149</td></tr>
<tr><td>Kenya</td><td class="num">&lt;$25–$99</td></tr>
</tbody></table></div>
<p class="meta">Source: <a href="https://qubit-labs.com/?p=8417">Qubit Labs, Offshore Software Development Rates by Country</a>, updated April 2026.</p>
<p>Rates vary widely within Kenya too, from large vendors at the low end of that range to premium studios at the top. Compare like with like: ask who will do the work, how senior they are, and whether the price is fixed. For reference, our own published packages start at <a href="{{/pricing/}}">$1,500 for a small business website</a>.</p>

<h2>Time zones: the underrated advantage</h2>
<p>With outsourcing, time zone overlap often matters more than the hourly rate. When your developer is asleep during your whole working day, every question costs 24 hours. Kenya doesn't observe daylight saving, so overlap with Europe stays predictable:</p>
<ul>
<li><strong>UK:</strong> 2 hours behind Nairobi in summer, 3 in winter, giving 6–7 hours of shared working time</li>
<li><strong>Central Europe:</strong> 1–2 hours behind, giving 7–8 hours of overlap</li>
<li><strong>Gulf:</strong> the same time as Nairobi in Saudi Arabia, Qatar, Kuwait and Bahrain, and 1 hour ahead in the UAE and Oman, giving almost a full shared day</li>
<li><strong>US East Coast:</strong> 7–8 hours behind, so your morning is our late afternoon, with 1–2 hours of overlap (2 in US summer, 1 in winter) plus async handoffs</li>
</ul>

<h2>Kenya vs other outsourcing destinations</h2>
<p><strong>Eastern Europe</strong> offers strong engineering and a good EU time zone, at rates between Kenya's and Western Europe's. <strong>South and Southeast Asia</strong> offer low rates but shorter overlap with Europe and almost none with the US East Coast. <strong>Latin America</strong> is the natural nearshore choice for US companies. Kenya sits in a useful spot: good overlap with Europe and the Middle East, English as an official language, and rates similar to or below Eastern Europe's.</p>

<h2>What to watch out for</h2>
<ul>
<li><strong>Bait-and-switch staffing.</strong> A senior person sells the project and juniors deliver it. Ask who exactly will work on yours.</li>
<li><strong>No visibility.</strong> Insist on weekly demos and access to the code repository from day one.</li>
<li><strong>Vague scope.</strong> A fixed price only protects you if the scope is written down in detail.</li>
<li><strong>IP and data.</strong> Your contract should assign all intellectual property to you and include confidentiality and, for EU/UK clients, a data processing agreement. Kenya's Data Protection Act 2019 follows many GDPR principles.</li>
<li><strong>Payment terms.</strong> A 30–50% deposit is normal. 100% upfront is a red flag.</li>
</ul>

<h2>A simple vetting checklist</h2>
<ol>
<li>Review their portfolio and ask for two client references you can speak to.</li>
<li>Check independent reviews on Clutch or GoodFirms.</li>
<li>Run a small paid pilot (1–2 weeks) before committing to a large build.</li>
<li>Agree communication tools, meeting times and response times in writing.</li>
<li>Confirm who owns the code, domains, hosting accounts and design files.</li>
</ol>

<p>For the wider case beyond cost, including the talent pool, legal system and data protection, see <a href="{{/why-kenya/}}">why companies hire developers in Kenya</a>.</p>
<h2>The bottom line</h2>
<p>For small and mid-sized businesses in Europe, the UK and the Middle East, Kenya combines lower cost, English-first communication and real working-hours overlap. The key is choosing a partner that works transparently and that you can hold accountable.</p>
<p>If you'd like to see how that works in practice, <a href="{{/contact/}}">send us your brief</a> and after a short call we'll send a fixed quote within two working days, or see our <a href="{{/services/web-development/}}">web development</a> and <a href="{{/pricing/}}">pricing</a> pages.</p>
</article></div></section>"""


BYLINE = '<p class="meta">Published {date} · By <a href="{{{{/about/#team}}}}">James Njoroge</a>, founder · {mins} min read</p>'

WEBSITE_COST_KENYA_BODY = """<section class="band"><div class="wrap"><article class="prose">
""" + BYLINE.format(date="22 October 2026 · Updated 28 October 2026", mins=7) + """
<p>Ask five web designers in Nairobi what a website costs and you'll get five answers between KES 5,000 and KES 1 million. They're not all wrong. They're quoting for very different things. This guide breaks down what each price level gets you in 2026, what you'll pay every year after launch, and how to tell which one your business needs.</p>

<h2>The short answer</h2>
<div class="table-wrap"><table><thead><tr><th>Type of website</th><th>Cost (KES)</th><th>Good for</th></tr></thead><tbody>
<tr><td>Do it yourself (WordPress or a site builder)</td><td class="num">About 2,100 a year (domain and hosting)</td><td>Testing an idea, a simple online presence</td></tr>
<tr><td>5-page site from a freelance web designer</td><td class="num">15,000–80,000</td><td>A brochure site that mainly needs to look credible</td></tr>
<tr><td>Custom business website with SEO</td><td class="num">From about 195,000</td><td>Businesses that want Google enquiries</td></tr>
<tr><td>Online shop with M-Pesa checkout</td><td class="num">From about 585,000</td><td>Selling products online</td></tr>
<tr><td>Web app or customer portal</td><td class="num">From about 1,000,000</td><td>Bookings, accounts, dashboards, SaaS</td></tr>
</tbody></table></div>
<p class="meta">DIY and freelancer ranges, domain and shared hosting prices: <a href="https://hostiko.co.ke/blog/how-much-website-cost-kenya-2026">Hostiko, "How much does a website cost in Kenya"</a>, April 2026. Custom, shop and web app figures are Sahara Nova's published starting prices ($1,500, $4,500 and $8,000), converted at about KES 130 to the dollar (October 2026).</p>

<h2>Why the prices are so far apart</h2>
<p>The gap isn't mostly about design. A KES 30,000 site and a KES 200,000 site can look similar on the day they launch. The difference is in the work you can't see:</p>
<ul>
<li><strong>Research before design.</strong> A cheaper site starts from a template. A custom site starts from what your customers search for and what they need to see before they call you.</li>
<li><strong>Speed on real phones.</strong> Most Kenyan visitors arrive on mobile data and mid-range Android phones. Heavy themes and plugins load slowly on those connections, and visitors give up before the page appears.</li>
<li><strong>SEO foundations.</strong> Page titles, structured data, a sitemap, internal links and Google Business Profile setup decide whether anyone finds the site at all. Our <a href="{{/services/digital-marketing-seo/}}">SEO and AEO services</a> cover all of it.</li>
<li><strong>Content.</strong> Writing that answers real questions takes time. Many cheap quotes assume you'll supply all the text.</li>
<li><strong>Integrations.</strong> M-Pesa checkout, WhatsApp ordering, a CRM or eTIMS-ready invoicing each add real engineering work.</li>
</ul>

<h2>Costs after launch</h2>
<p>A website keeps costing money after it goes live. Budget for these every year:</p>
<ul>
<li><strong>A .co.ke domain:</strong> around KES 1,200 a year (<a href="https://hostiko.co.ke/blog/how-much-website-cost-kenya-2026">Hostiko, 2026</a>).</li>
<li><strong>Hosting:</strong> basic shared hosting can cost under KES 1,000 a year. A busy shop or web app needs more capable hosting, priced by traffic and resources.</li>
<li><strong>Email:</strong> business email on your domain. Some providers have free plans for very small teams; paid plans charge per mailbox each month.</li>
<li><strong>Maintenance:</strong> updates, backups, security fixes and small changes. Ours is the Website Care Plan from $150 a month (about KES 19,500).</li>
<li><strong>Marketing:</strong> SEO content or ads if you want the site to keep bringing in enquiries.</li>
</ul>
<div class="callout"><p><strong>Make sure you own your domain.</strong> A common and costly problem is a domain registered in a former designer's name or account. When it lapses, the website and email go down. Ask for the domain to be registered to your business, with login details you keep.</p></div>

<h2>Which one do you need?</h2>
<p><strong>A template or freelancer site is fine</strong> if most customers find you through referrals or social media, and the website is mainly somewhere to check you're legitimate.</p>
<p><strong>A custom site with SEO pays for itself</strong> if your customers search Google before they buy, for example "plumber in Kilimani", "accounting firm Westlands" or "school management system Kenya", and one new client is worth more than the site costs.</p>
<p><strong>An online shop or web app</strong> makes sense when the site needs to take payments, bookings or logins. Budget for proper M-Pesa integration. We explain how it works in our <a href="{{/blog/mpesa-stk-push-integration-guide/}}">M-Pesa STK Push integration guide</a>.</p>

<h2>Questions to ask before you pay a deposit</h2>
<ol>
<li>Will the domain, hosting and code be registered in my name?</li>
<li>Who writes the content, and is it included in the price?</li>
<li>How fast does the site load on a phone over mobile data? Can I see a recent example?</li>
<li>What SEO work is included: page titles, Google Business Profile, Search Console, a sitemap?</li>
<li>What does it cost each year after launch, and what happens if I want to move to another developer?</li>
</ol>

<h2>The bottom line</h2>
<p>Expect to pay KES 15,000–80,000 for a simple five-page site from a freelancer. Our own custom business sites, built to win enquiries from Google, start at about KES 195,000. Online shops and web apps cost more because of payments and custom features. Whatever you choose, keep your domain in your own name. If you'd like a fixed price for your project, see <a href="{{/pricing/}}">our pricing</a> or <a href="{{/contact/}}">send us a short brief</a>. You can pay in KES by bank transfer. More on how we work with local businesses is on our <a href="{{/east-africa/}}">Kenya and East Africa page</a>.</p>
</article></div></section>"""

MPESA_NODE_CODE = r'''<p><strong>daraja.js</strong>: token, STK Push and status query</p>
<pre><code>// daraja.js — Node.js 18+ (built-in fetch). Keep credentials in environment variables.
const BASE = process.env.DARAJA_ENV === "production"
  ? "https://api.safaricom.co.ke"
  : "https://sandbox.safaricom.co.ke";
const { CONSUMER_KEY, CONSUMER_SECRET, SHORTCODE, PASSKEY, CALLBACK_URL } = process.env;

let cached = { token: null, expiresAt: 0 };

export async function getToken() {
  if (cached.token &amp;&amp; Date.now() &lt; cached.expiresAt) return cached.token;
  const auth = Buffer.from(`${CONSUMER_KEY}:${CONSUMER_SECRET}`).toString("base64");
  const res = await fetch(`${BASE}/oauth/v1/generate?grant_type=client_credentials`, {
    headers: { Authorization: `Basic ${auth}` },
  });
  if (!res.ok) throw new Error(`Token request failed: ${res.status}`);
  const data = await res.json();
  // Refresh a minute early. expires_in is in seconds (about an hour).
  cached = { token: data.access_token, expiresAt: Date.now() + (Number(data.expires_in) - 60) * 1000 };
  return cached.token;
}

// yyyyMMddHHmmss in Nairobi time
export function timestamp(d = new Date()) {
  const p = Object.fromEntries(new Intl.DateTimeFormat("en-GB", {
    timeZone: "Africa/Nairobi", year: "numeric", month: "2-digit", day: "2-digit",
    hour: "2-digit", minute: "2-digit", second: "2-digit", hourCycle: "h23",
  }).formatToParts(d).map((x) =&gt; [x.type, x.value]));
  return `${p.year}${p.month}${p.day}${p.hour}${p.minute}${p.second}`;
}

export function password(ts) {
  return Buffer.from(`${SHORTCODE}${PASSKEY}${ts}`).toString("base64");
}

// 0712 345 678, +254712345678 or 712345678 -&gt; 254712345678
export function normalisePhone(input) {
  const digits = String(input).replace(/\D/g, "");
  const local = digits.replace(/^(254|0)/, "");
  if (!/^[17]\d{8}$/.test(local)) throw new Error("Not a valid Kenyan mobile number");
  return `254${local}`;
}

export async function stkPush({ phone, amount, orderRef }) {
  const ts = timestamp();
  const msisdn = normalisePhone(phone);
  const res = await fetch(`${BASE}/mpesa/stkpush/v1/processrequest`, {
    method: "POST",
    headers: { Authorization: `Bearer ${await getToken()}`, "Content-Type": "application/json" },
    body: JSON.stringify({
      BusinessShortCode: SHORTCODE,
      Password: password(ts),
      Timestamp: ts,
      TransactionType: "CustomerPayBillOnline", // "CustomerBuyGoodsOnline" for a Till
      Amount: Math.round(amount),               // whole shillings
      PartyA: msisdn,
      PartyB: SHORTCODE,                        // for a Till: the till number
      PhoneNumber: msisdn,
      CallBackURL: CALLBACK_URL,
      AccountReference: orderRef,
      TransactionDesc: `Order ${orderRef}`.slice(0, 13),
    }),
  });
  const data = await res.json();
  if (data.ResponseCode !== "0") throw new Error(data.errorMessage || data.ResponseDescription);
  return data.CheckoutRequestID; // save this against the order, status "pending"
}

export async function stkQuery(checkoutRequestId) {
  const ts = timestamp();
  const res = await fetch(`${BASE}/mpesa/stkpushquery/v1/query`, {
    method: "POST",
    headers: { Authorization: `Bearer ${await getToken()}`, "Content-Type": "application/json" },
    body: JSON.stringify({
      BusinessShortCode: SHORTCODE, Password: password(ts), Timestamp: ts,
      CheckoutRequestID: checkoutRequestId,
    }),
  });
  return res.json(); // ResultCode "0" = paid; errorCode means "not known yet"
}

// Turn CallbackMetadata.Item into { Amount, MpesaReceiptNumber, ... }
export function parseCallback(body) {
  const cb = body?.Body?.stkCallback;
  if (!cb) throw new Error("Not an STK callback");
  const meta = Object.fromEntries((cb.CallbackMetadata?.Item ?? [])
    .filter((i) =&gt; "Value" in i).map((i) =&gt; [i.Name, i.Value]));
  return { checkoutRequestId: cb.CheckoutRequestID, resultCode: Number(cb.ResultCode),
           resultDesc: cb.ResultDesc, ...meta };
}</code></pre>
<p><strong>server.js</strong>: the callback endpoint (Express)</p>
<pre><code>import express from "express";
import { parseCallback, stkQuery } from "./daraja.mjs";
const app = express();
app.use(express.json());

// Use a long random path, and no "mpesa" or "safaricom" in it.
app.post("/api/payments/stk-result/:secret", async (req, res) =&gt; {
  if (req.params.secret !== process.env.CALLBACK_SECRET) return res.sendStatus(404);
  res.json({ ResultCode: 0, ResultDesc: "Accepted" }); // acknowledge first

  const result = parseCallback(req.body);
  const order = await db.findPendingByCheckoutId(result.checkoutRequestId);
  if (!order) return; // unknown or already settled: ignore (idempotent)

  // Callbacks aren't signed, so confirm with a status query before trusting them.
  const status = await stkQuery(result.checkoutRequestId);
  if (status.ResultCode === "0" &amp;&amp; Number(result.Amount) === order.amount) {
    await db.markPaid(order.id, result.MpesaReceiptNumber);
  } else {
    await db.recordResult(order.id, result.resultCode); // see the result-code table
  }
});</code></pre>'''

MPESA_PY_CODE = r'''<p><strong>daraja.py</strong>: token, STK Push and status query</p>
<pre><code># daraja.py — Python 3.9+, pip install requests flask
import base64, os, re, time
from datetime import datetime
from zoneinfo import ZoneInfo
import requests

BASE = ("https://api.safaricom.co.ke" if os.getenv("DARAJA_ENV") == "production"
        else "https://sandbox.safaricom.co.ke")
SHORTCODE, PASSKEY = os.getenv("SHORTCODE", ""), os.getenv("PASSKEY", "")
_cache = {"token": None, "expires_at": 0}

def get_token():
    if _cache["token"] and time.time() &lt; _cache["expires_at"]:
        return _cache["token"]
    r = requests.get(f"{BASE}/oauth/v1/generate", params={"grant_type": "client_credentials"},
                     auth=(os.environ["CONSUMER_KEY"], os.environ["CONSUMER_SECRET"]), timeout=15)
    r.raise_for_status()
    data = r.json()
    _cache.update(token=data["access_token"], expires_at=time.time() + int(data["expires_in"]) - 60)
    return _cache["token"]

def timestamp(now=None):
    return (now or datetime.now(ZoneInfo("Africa/Nairobi"))).strftime("%Y%m%d%H%M%S")

def password(ts):
    return base64.b64encode(f"{SHORTCODE}{PASSKEY}{ts}".encode()).decode()

def normalise_phone(value):
    local = re.sub(r"^(254|0)", "", re.sub(r"\D", "", str(value)))
    if not re.fullmatch(r"[17]\d{8}", local):
        raise ValueError("Not a valid Kenyan mobile number")
    return "254" + local

def stk_push(phone, amount, order_ref):
    ts, msisdn = timestamp(), normalise_phone(phone)
    r = requests.post(f"{BASE}/mpesa/stkpush/v1/processrequest", timeout=30,
        headers={"Authorization": f"Bearer {get_token()}"},
        json={"BusinessShortCode": SHORTCODE, "Password": password(ts), "Timestamp": ts,
              "TransactionType": "CustomerPayBillOnline",  # "CustomerBuyGoodsOnline" for a Till
              "Amount": round(amount), "PartyA": msisdn,
              "PartyB": SHORTCODE,                         # for a Till: the till number
              "PhoneNumber": msisdn, "CallBackURL": os.environ["CALLBACK_URL"],
              "AccountReference": order_ref, "TransactionDesc": f"Order {order_ref}"[:13]})
    data = r.json()
    if data.get("ResponseCode") != "0":
        raise RuntimeError(data.get("errorMessage") or data.get("ResponseDescription"))
    return data["CheckoutRequestID"]  # save against the order as "pending"

def stk_query(checkout_request_id):
    ts = timestamp()
    r = requests.post(f"{BASE}/mpesa/stkpushquery/v1/query", timeout=30,
        headers={"Authorization": f"Bearer {get_token()}"},
        json={"BusinessShortCode": SHORTCODE, "Password": password(ts), "Timestamp": ts,
              "CheckoutRequestID": checkout_request_id})
    return r.json()  # ResultCode "0" = paid; an errorCode means "not known yet"

def parse_callback(body):
    cb = body["Body"]["stkCallback"]
    meta = {i["Name"]: i["Value"] for i in cb.get("CallbackMetadata", {}).get("Item", []) if "Value" in i}
    return {"checkout_request_id": cb["CheckoutRequestID"], "result_code": int(cb["ResultCode"]),
            "result_desc": cb["ResultDesc"], **meta}</code></pre>
<p><strong>app.py</strong>: the callback endpoint (Flask)</p>
<pre><code># app.py — Flask callback endpoint
import os
from flask import Flask, request, jsonify, abort
from daraja import parse_callback, stk_query

app = Flask(__name__)

@app.post("/api/payments/stk-result/&lt;secret&gt;")   # no "mpesa" or "safaricom" in the path
def stk_result(secret):
    if secret != os.environ["CALLBACK_SECRET"]:
        abort(404)
    result = parse_callback(request.get_json(force=True))
    order = db.find_pending_by_checkout_id(result["checkout_request_id"])
    if order:  # unknown or already settled: ignore (idempotent)
        # Callbacks aren't signed, so confirm with a status query before trusting them.
        status = stk_query(result["checkout_request_id"])
        if status.get("ResultCode") == "0" and float(result.get("Amount", 0)) == order.amount:
            db.mark_paid(order.id, result["MpesaReceiptNumber"])
        else:
            db.record_result(order.id, result["result_code"])
    return jsonify(ResultCode=0, ResultDesc="Accepted")</code></pre>'''

MPESA_GUIDE_BODY = """<section class="band"><div class="wrap"><article class="prose">
""" + BYLINE.format(date="22 October 2026 · Updated 5 December 2026", mins=14) + """
<div class="callout"><p><strong>Short answer:</strong> to add M-Pesa STK Push to a website, get an access token from Safaricom&rsquo;s Daraja API, send an STK Push request from your server with your shortcode, passkey and a callback URL, then confirm each payment with the STK Push query before you mark the order paid. Full Node.js and Python code is below, along with every result code you&rsquo;ll see and what to do about it.</p></div>
<p>STK Push, also called Lipa na M-Pesa Online or M-Pesa Express, is the checkout most Kenyan customers now expect. They enter their phone number on your site, a prompt appears on their phone, they type their M-Pesa PIN, and the payment is done. No copying Paybill numbers, no mistyped account references.</p>
<p>This guide explains how an STK Push integration works through Safaricom's Daraja API, what you need before you start, and the mistakes that cause most failed integrations. It's written for business owners who want to understand the process and for developers doing it for the first time.</p>

<h2>What you need first</h2>
<ul>
<li><strong>A Paybill or Till number</strong> registered to your business. You can build and test without one in the sandbox, but you need one to go live.</li>
<li><strong>A Daraja account</strong> on Safaricom's developer portal, with an app created to get a Consumer Key and Consumer Secret.</li>
<li><strong>A server you control.</strong> The payment request must come from your backend, never from the browser, because it uses your secret credentials.</li>
<li><strong>A public HTTPS callback URL</strong> where Safaricom sends the payment result.</li>
</ul>

<h2>How the flow works</h2>
<ol>
<li>The customer enters their phone number at checkout.</li>
<li>Your server gets an access token from Daraja using your Consumer Key and Secret.</li>
<li>Your server sends the STK Push request: amount, phone number, your shortcode and a callback URL.</li>
<li>Safaricom shows the PIN prompt on the customer's phone.</li>
<li>The customer enters their PIN, cancels, or ignores it.</li>
<li>Safaricom posts the result to your callback URL, and your server marks the order paid or failed.</li>
</ol>

<h2>Step 1: get an access token</h2>
<p>Daraja uses OAuth. Send your Consumer Key and Secret as HTTP Basic authentication to the token endpoint. The token is valid for about an hour, so cache it and reuse it instead of requesting a new one for every payment.</p>
<pre><code>GET https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials
Authorization: Basic base64(CONSUMER_KEY:CONSUMER_SECRET)</code></pre>

<h2>Step 2: send the STK Push request</h2>
<p>The request needs a password, which is your shortcode, your passkey and a timestamp joined together and Base64-encoded. The timestamp uses the format <code>yyyyMMddHHmmss</code>, and you build a new password for every request.</p>
<pre><code>POST https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest
Authorization: Bearer ACCESS_TOKEN

{
  "BusinessShortCode": "174379",
  "Password": "base64(ShortCode + Passkey + Timestamp)",
  "Timestamp": "20261022143000",
  "TransactionType": "CustomerPayBillOnline",
  "Amount": 1500,
  "PartyA": "2547XXXXXXXX",
  "PartyB": "174379",
  "PhoneNumber": "2547XXXXXXXX",
  "CallBackURL": "https://yourdomain.co.ke/api/payments/stk-result/long-random-string",
  "AccountReference": "ORDER1042",
  "TransactionDesc": "Order 1042"
}</code></pre>
<ul>
<li><strong>TransactionType</strong> is <code>CustomerPayBillOnline</code> for a Paybill and <code>CustomerBuyGoodsOnline</code> for a Till. For a Till, <code>BusinessShortCode</code> is your head office or store number and <code>PartyB</code> is the till number.</li>
<li><strong>CallBackURL</strong> must be public HTTPS, and Safaricom&rsquo;s documentation says to keep words such as &ldquo;M-PESA&rdquo;, &ldquo;Safaricom&rdquo;, &ldquo;exec&rdquo;, &ldquo;cmd&rdquo;, &ldquo;SQL&rdquo; and &ldquo;query&rdquo; out of your URLs. A path like <code>/api/mpesa/callback</code> can be rejected.</li>
<li><strong>Amount</strong> is a whole number of shillings. No decimals.</li>
<li><strong>Phone numbers</strong> use the 2547… or 2541… format: no plus sign, no leading zero, no spaces. Normalise whatever the customer types.</li>
<li><strong>AccountReference and TransactionDesc</strong> are short. Keep them to an order number.</li>
</ul>
<p>A successful response includes a <code>CheckoutRequestID</code>. Save it against the order. A response code of 0 here only means Safaricom accepted the request. <strong>It does not mean the customer paid.</strong></p>
<div class="callout"><p><strong>The prompt expires quickly.</strong> The PIN prompt only stays on the customer's phone briefly. Reports range from about 30 seconds to three minutes, depending on the phone and network. Only send an STK Push when the customer has just pressed "Pay" and is holding their phone. Don't fire one from a reminder, a scheduled job or a chat the customer may not be watching, because it will usually time out unseen.</p></div>
<p>If the prompt times out, don't resend it automatically. After 30–45 seconds without a result, show a "Resend M-Pesa prompt" button, confirm the previous attempt has failed before sending another, and use a new reference for each attempt. Offer Paybill or Till details as a fallback.</p>

<h2>Step 3: handle the callback</h2>
<p>When the customer finishes, Safaricom posts a JSON result to your callback URL. Inside <code>Body.stkCallback</code> you'll find the <code>CheckoutRequestID</code>, a <code>ResultCode</code> and, only for successful payments, <code>CallbackMetadata</code> with the amount, the M-Pesa receipt number, the transaction time and the phone number.</p>
<p><strong>Daraja callbacks aren't signed.</strong> Anyone who finds your callback URL could post a fake &ldquo;success&rdquo;, so treat the callback as a signal and confirm every payment with the STK Push query (Step 4) before you mark an order paid or release goods.</p>
<h3>M-Pesa STK Push result codes, and what to do with each</h3>
<p>Sort result codes into three groups, not just &ldquo;paid&rdquo; and &ldquo;failed&rdquo;:</p>
<div class="table-wrap"><table><thead><tr><th>ResultCode</th><th>Meaning</th><th>What to do</th></tr></thead><tbody>
<tr><td class="num">0</td><td>Paid</td><td>Confirm with a status query, check the amount, save the receipt number, fulfil the order once</td></tr>
<tr><td class="num">1032</td><td>Cancelled by the customer, or the prompt was dismissed</td><td>Final: show &ldquo;Payment cancelled&rdquo; and a retry button</td></tr>
<tr><td class="num">2001</td><td>Wrong M-Pesa PIN</td><td>Final: let them try again</td></tr>
<tr><td class="num">1</td><td>Insufficient balance (also returned when a Fuliza overdraft is declined)</td><td>Final: tell the customer clearly</td></tr>
<tr><td class="num">1019</td><td>The request expired before the customer responded</td><td>Final: offer a retry</td></tr>
<tr><td class="num">1037</td><td>&ldquo;DS timeout, user cannot be reached&rdquo;: the phone didn't respond in time</td><td><strong>Not known yet.</strong> Payments have completed minutes after a 1037, so keep the order pending and keep querying</td></tr>
<tr><td class="num">1001</td><td>Another M-Pesa session is already open on that phone</td><td>Not known yet: wait, then query or let the customer retry</td></tr>
<tr><td class="num">1025, 9999</td><td>Safaricom couldn't send the prompt</td><td>Not known yet: query, then offer a retry or Paybill/Till details</td></tr>
</tbody></table></div>
<p class="meta">Sources: Code With Karani, Kenzobe and Codeskop result-code guides (2026); Nduhukire Medard, &ldquo;M-Pesa ResultCode 1037 doesn't mean the payment failed&rdquo;, DEV Community (November 2026); Codecapsules Daraja tutorial (November 2026). Branch on <code>ResultCode</code>, not the description text, which can change.</p>
<p>Reply to every callback quickly with an HTTP 200, and do any slow work, such as sending emails, after you respond.</p>

<h2>Step 4: check when no callback arrives</h2>
<p>Callbacks sometimes arrive late or not at all. Don't count on Safaricom resending one you missed: a developer who tested failed deliveries saw no retry within the following 30–40 minutes. Run a background job that uses the STK Push query endpoint (<code>/mpesa/stkpushquery/v1/query</code>) with the <code>CheckoutRequestID</code>. A sensible schedule: first query about 30 seconds after the push, then at roughly 1, 2, 5 and 10 minutes. If the result is still unknown after that, flag the order for a person to check against your M-Pesa statement. Don't allow a second push for the same order until the first has a final result.</p>
<p>Read query results carefully. A "transaction does not exist" response (<code>500.001.1001</code>) has been seen for payments that did exist, and "still under processing" means the payment is in progress, not failed. Treat both as "unknown, check again later", and only show the customer a failure once a query confirms it. Meanwhile, show a "waiting for payment" screen that polls your own server.</p>

<h2>Mistakes that cause most failed integrations</h2>
<ul>
<li><strong>Trusting the callback blindly.</strong> Callbacks aren't signed, so anyone who finds your callback URL could post a fake success. Use a long, unguessable callback path, confirm the <code>CheckoutRequestID</code> matches an order you created, check the amount, and confirm every payment with the query endpoint before marking it paid.</li>
<li><strong>Treating 1037 as a failure.</strong> Telling a customer their payment failed when it later goes through makes them pay twice. Keep 1037 orders pending and query again.</li>
<li><strong>Processing or charging twice.</strong> Duplicates happen: double-clicks, your own retries, and occasionally a repeated callback. Store each attempt by <code>CheckoutRequestID</code> with a unique constraint before the callback arrives, ignore callbacks for attempts already marked paid or failed, and block a new STK Push while one is pending for the same order.</li>
<li><strong>Calling Daraja from the browser.</strong> This exposes your Consumer Secret and passkey. Keep every Daraja call on the server.</li>
<li><strong>Using a local, HTTP or keyword-filled callback URL.</strong> Safaricom needs a public HTTPS address, and words like &ldquo;mpesa&rdquo; or &ldquo;safaricom&rdquo; in the path can get it rejected.</li>
<li><strong>Forgetting go-live differences.</strong> Production uses <code>api.safaricom.co.ke</code>, your own shortcode and a production passkey, not the sandbox values.</li>
<li><strong>No reconciliation.</strong> Match M-Pesa receipt numbers against your Paybill or Till statement regularly, so missed callbacks don't turn into unhappy customers.</li>
</ul>

<h2>Complete code: Node.js</h2>
<p>This works with Node.js 18 or later (built-in <code>fetch</code>) and Express. Credentials come from environment variables, and <code>db</code> stands for your own database code. The helpers were checked against Safaricom&rsquo;s documented request format and sample callback payloads. Run every flow in the sandbox before going live.</p>
""" + MPESA_NODE_CODE + """

<h2>Complete code: Python</h2>
<p>The same flow for Python 3.9 or later, using <code>requests</code> and Flask. Both versions build the same password and parse callbacks the same way.</p>
""" + MPESA_PY_CODE + """

<h2>Going live</h2>
<p>When everything works in the sandbox, start a Go Live application in the Daraja portal with the same account. You'll need your business registration, KRA PIN, the signatory's ID, an active Paybill or Till, and an authorisation letter if the applicant isn't the owner or a director. Safaricom reviews applications manually. Developer guides report a few business days, sometimes longer. Approval also needs the username of a Business Administrator or Business Manager on the M-Pesa Org Portal, and Safaricom sends a one-time PIN to that person&rsquo;s registered line. Once approved you receive production credentials: Consumer Key and Secret, shortcode and passkey.</p>
<p>Swap the base URL, the shortcode and the passkey. Keep credentials in environment variables, not in your code. Run a few small real payments and check each one against your M-Pesa statement before you announce it.</p>

<h2>Do it yourself or hire help?</h2>
<p>Sending the prompt is the easy part. The work that protects your money is everything around it: timeouts and customer-triggered retries, callbacks you can trust, duplicate protection, status queries and reconciliation. If those aren't in place, you will eventually ship goods for payments that never arrived, or charge someone twice. If you'd like it done for you, as part of a new website or added to an existing one, see our <a href="{{/east-africa/}}">work for Kenyan and East African businesses</a> or <a href="{{/contact/}}">send us a brief</a>. Planning a full new site? Our guide to <a href="{{/blog/website-cost-in-kenya/}}">what a website costs in Kenya</a> covers budgets.</p>
</article></div></section>"""

WHATSAPP_BOTS_BODY = """<section class="band"><div class="wrap"><article class="prose">
""" + BYLINE.format(date="3 November 2026 · Updated 5 December 2026", mins=11) + """
<div class="callout"><p><strong>Short answer:</strong> in Kenya and the rest of East Africa, a WhatsApp chatbot pays Meta $0.0040 (about KES 0.52) per reply after the first 1,000 free replies each month, and $0.0225 (about KES 2.93) per marketing message. A support bot handling 3,000 replies and 500 order updates a month costs about KES 1,300 a month in Meta fees, before your provider's fees and the AI model. Business chatbots are allowed. General-purpose AI assistants are not.</p></div>
<p>WhatsApp is where most of your customers in Kenya and East Africa already are, which makes it an obvious place for an AI chatbot that answers questions, takes orders or qualifies leads. In the last year Meta has changed both the rules and the prices. AI providers are now restricted, and since 1 October 2026 service replies are no longer free beyond a monthly allowance. This guide sets out what's allowed, what it costs and how to design a bot that stays on the right side of both.</p>

<h2>First: the WhatsApp Business app won't run an AI chatbot</h2>
<p>There are two products. The free <strong>WhatsApp Business app</strong> is for people replying by hand, with simple greetings, away messages and quick replies. To connect an AI chatbot, you need the <strong>WhatsApp Business Platform</strong>, the API, either directly through Meta's Cloud API or through a Business Solution Provider (BSP) such as a messaging platform. The new charges below apply to the Platform. The Business app isn't affected by them.</p>

<h2>What kind of chatbot is allowed</h2>
<p>Since 15 January 2026, WhatsApp's Business Solution Terms bar "providers and developers of artificial intelligence or machine learning technologies", including large language models and general-purpose assistants, from using the Platform when that technology is "the primary (rather than incidental or ancillary) functionality". In plain terms, you can't offer a ChatGPT-style assistant on WhatsApp where the AI itself is the product.</p>
<p>Business chatbots are a different matter. A bot that answers questions about your products, takes orders, books appointments, updates customers on deliveries or qualifies leads is supporting your business, not selling AI, and that is the use the Platform is built for.</p>
<p class="meta">Regulators have challenged the AI-provider restriction in Europe. Italy's competition authority ordered Meta to suspend it in December 2025, and the European Commission has since taken over the investigation. If you serve users in the EU, check the current position.</p>

<h2>Business categories WhatsApp restricts</h2>
<p>Separately from AI, WhatsApp's Business Policy prohibits using the Platform to buy, sell or promote certain goods and services, whatever licence your business holds. The list includes payday loans, paycheck advances, peer-to-peer lending and debt collection. It also prohibits asking people to share full card or bank account numbers in chat. Check your product against the policy before you build. We cover the lending side in detail in <a href="{{/blog/ai-agents-for-lenders-kenya/}}">AI agents for lenders and SACCOs</a>.</p>

<h2>Who can start a conversation</h2>
<ul>
<li><strong>When a customer messages you,</strong> a 24-hour customer service window opens. Inside it, your bot can reply freely with ordinary messages.</li>
<li><strong>When you message first,</strong> or the window has closed, you must use a message template Meta has approved, and only to people who have opted in to hear from you. Templates fall into three categories: marketing, utility (such as order updates) and authentication (such as one-time codes).</li>
<li><strong>Messaging limits</strong> cap how many different customers you can start conversations with in 24 hours. New businesses start at 250. The limit rises automatically as you use it and keep a good quality rating, and it applies across your whole business portfolio, not per number. Conversations customers start themselves aren't capped.</li>
</ul>

<h2>What it costs since 1 October 2026</h2>
<ul>
<li><strong>Customer messages to you:</strong> free.</li>
<li><strong>Your replies inside the 24-hour window (service messages):</strong> the first 1,000 per phone number each month are free, then each one is charged.</li>
<li><strong>Marketing, utility and authentication templates:</strong> charged per delivered message, by category and the recipient's country.</li>
<li><strong>Utility templates sent inside the 24-hour window:</strong> charged since 1 October 2026. They used to be free.</li>
<li><strong>Conversations started from a qualifying Click-to-WhatsApp ad or Facebook Page button:</strong> free while that free entry point window is open, for up to 7 days.</li>
</ul>
<p>Paid service replies are charged at the utility rate of the recipient's market. Prices depend on the <strong>customer's</strong> country code, not yours.</p>

<h2>WhatsApp rates for Kenya and East Africa (from 1 October 2026)</h2>
<p>Kenya, Uganda, Tanzania, Rwanda and Ethiopia are all in Meta&rsquo;s &ldquo;Rest of Africa&rdquo; pricing group, so the same rates apply to customers in any of them:</p>
<div class="table-wrap"><table class="compact"><thead><tr><th>Message type</th><th>USD</th><th>About KES</th></tr></thead><tbody>
<tr><td>Marketing template</td><td class="num">$0.0225</td><td class="num">2.93</td></tr>
<tr><td>Utility or authentication template</td><td class="num">$0.0040</td><td class="num">0.52</td></tr>
<tr><td>Service reply, after the first 1,000 a month</td><td class="num">$0.0040</td><td class="num">0.52</td></tr>
<tr><td>Customer messages to you</td><td class="num">Free</td><td class="num">Free</td></tr>
</tbody></table></div>
<p class="meta">USD per delivered message, before volume discounts. KES at the Central Bank of Kenya indicative rate of KSh 130.16 per US dollar (3 December 2026). Meta prices this group in US dollars, so the KES cost moves with the exchange rate and your provider&rsquo;s billing. Sources: Meta&rsquo;s WhatsApp Business Platform pricing documentation (service-message rules and the 40 countries in Rest of Africa) and Meta&rsquo;s rate cards effective 1 October 2026, as published by FlowCall (rechecked 20 November 2026) and FormBeep (29 October 2026), which match. Checked 5 December 2026.</p>
<p>A marketing message costs over five times a utility message, so the cheapest bots answer customers who message first and keep promotions for opted-in lists.</p>

<h2>Worked examples: what a WhatsApp bot costs per month in Kenya</h2>
<h3>1. A support bot</h3>
<p>One phone number sends 3,000 service replies and 500 order-update templates (utility) a month. The first 1,000 replies are free, so you pay for 2,000 replies plus 500 templates, which is 2,500 messages at $0.0040:</p>
<ul>
<li>Meta total: <strong>$10.00 a month, about KES 1,302</strong>, for customers anywhere in Kenya, Uganda, Tanzania, Rwanda or Ethiopia.</li>
</ul>
<h3>2. A sales bot that sends product images</h3>
<p>A Kenyan shop sends 1,000 marketing templates a month with product photos, and its bot sends 6,000 replies, including images and catalogue links. Meta&rsquo;s rate card prices each delivered message by category and market, with no separate charge for images or documents:</p>
<ul>
<li>1,000 marketing templates × $0.0225 = <strong>$22.50 (about KES 2,929)</strong></li>
<li>5,000 billable replies (6,000 minus 1,000 free) × $0.0040 = <strong>$20.00 (about KES 2,603)</strong></li>
<li>Meta total: <strong>$42.50 a month, about KES 5,532</strong></li>
</ul>
<h3>3. What these examples leave out</h3>
<p>Add your Business Solution Provider&rsquo;s fees, if you use one, and the cost of the AI model that writes the replies, which your AI provider charges separately by usage. For a busy bot, the AI model can cost more than Meta&rsquo;s message fees, so ask for both in any quote.</p>
<p>Two practical consequences: a chatty bot that splits one answer into five messages costs five times as much, and an account with no payment method stops delivering service replies once the free 1,000 run out.</p>

<h3>If you also message customers abroad</h3>
<p>Rates depend on the customer&rsquo;s country code, not yours. For comparison (USD per message):</p>
<div class="table-wrap"><table class="compact"><thead><tr><th>Market</th><th>Marketing</th><th>Utility &amp; service*</th></tr></thead><tbody>
<tr><td>South Africa</td><td class="num">$0.0379</td><td class="num">$0.0095</td></tr>
<tr><td>India</td><td class="num">$0.0118</td><td class="num">$0.0014</td></tr>
<tr><td>Brazil</td><td class="num">$0.0625</td><td class="num">$0.0068</td></tr>
<tr><td>Peru</td><td class="num">$0.0703</td><td class="num">$0.0300</td></tr>
<tr><td>United States</td><td class="num">Paused</td><td class="num">$0.0034</td></tr>
</tbody></table></div>
<p class="meta">*Authentication templates cost the same as utility. India and Brazil are billed in local currency, and South Africa and India also have a higher &ldquo;authentication-international&rdquo; rate. Meta has paused marketing templates to US (+1) numbers since 1 April 2025. Same sources as above.</p>

<h2>Designing a bot that works and stays compliant</h2>
<ul>
<li><strong>Keep it in scope.</strong> Answer from your own products, policies and order data, and decline anything else. That keeps the bot useful, and clearly a business bot rather than a general assistant.</li>
<li><strong>Never let it invent prices, stock or terms.</strong> Pull them from your systems at the moment of the reply. If the data isn't there, the bot says so and hands over.</li>
<li><strong>Make the handover to a person easy.</strong> Customers should be able to ask for a human at any point, and the bot should hand over automatically for complaints, custom deals or anything it isn't sure about, passing the conversation history along.</li>
<li><strong>Say it's automated.</strong> People are more forgiving of a bot that's honest about being one.</li>
<li><strong>Write in fewer, fuller messages.</strong> It reads better and, since October, it costs less.</li>
<li><strong>Respect opt-outs immediately.</strong> In Kenya, the Data Protection Act 2019 and its 2021 regulations require consent and a free, simple opt-out for marketing messages. Other countries have their own equivalents.</li>
<li><strong>Take payments at the right moment.</strong> If the customer pays by M-Pesa, send the STK Push prompt only when they've just asked to pay and are in the chat. The prompt only stays open briefly, from about 30 seconds to three minutes. See our <a href="{{/blog/mpesa-stk-push-integration-guide/}}">M-Pesa STK Push guide</a>.</li>
<li><strong>Log and review conversations,</strong> especially in the first weeks, and fix the answers that go wrong.</li>
</ul>

<h2>Where a WhatsApp agent earns its keep</h2>
<p>The strongest cases are where speed decides the sale. In a <a href="{{/work/#hubspot-crm-agent}}">CRM agent we built</a>, leads had been waiting about five days for a reply. The agent now replies instantly on WhatsApp and other channels, and hands over to a person for custom offers and price negotiation. Order intake, booking and delivery updates are also good fits. A bot that only repeats your FAQ page is rarely worth the setup.</p>

<h2>Get a WhatsApp agent built for your business</h2>
<p>We build WhatsApp agents for businesses in Kenya and East Africa that take orders, answer questions, book appointments and qualify leads, connected to your CRM, ERP or booking system, with M-Pesa payments and a clear handover to your team. See our <a href="{{/services/ai-automation/}}">AI automation services in Kenya</a>, <a href="{{/pricing/}}">published prices</a>, or <a href="{{/contact/}}">tell us what you&rsquo;d like your WhatsApp agent to handle</a>.</p>

<h2>Quick checklist</h2>
<ol>
<li>Are you on the WhatsApp Business Platform, directly or through a BSP?</li>
<li>Is the bot clearly supporting your business, not offering AI as the product?</li>
<li>Is your product outside WhatsApp's restricted categories?</li>
<li>Do you have opt-in for every number you'll message first, and approved templates?</li>
<li>Have you estimated monthly replies and templates at your country's rates, plus BSP and AI model costs?</li>
<li>Is there a clear handover to a person, and a working opt-out?</li>
</ol>
<p>If you'd like a WhatsApp agent built around your business, see our <a href="{{/services/ai-automation/}}">AI and automation services</a> or <a href="{{/contact/}}">tell us what you'd like it to handle</a>. Not sure it's worth automating yet? Start with <a href="{{/blog/which-processes-to-automate-with-ai/}}">how to choose which processes to automate</a>.</p>
<p class="meta">Sources: WhatsApp Business Solution Terms (as quoted by PPC Land); WhatsApp Business Policy; Tech-ish, "WhatsApp Business Platform charges start today, but the first 1,000 replies are free" (1 October 2026); Techpoint Africa, WhatsApp per-message charges guide (2026); respond.io, WhatsApp messaging limits (22 October 2026); Global Banking &amp; Finance Review / Reuters on the EU and Italian investigations (8 June 2026). Checked 3 November 2026.</p>
</article></div></section>"""

ODOO_ORDERS_BODY = """<section class="band"><div class="wrap"><article class="prose">
""" + BYLINE.format(date="30 October 2026 · Updated 5 December 2026", mins=9) + """
<div class="callout"><p><strong>Short answer:</strong> Odoo can&rsquo;t read the order lines in an email by itself. To automate email orders, connect an AI agent (or a well-chosen app) that reads the email, PDF or spreadsheet, matches the customer and products to Odoo records, checks stock and creates a quotation for a person to approve. Keep a person approving every quotation until the agent&rsquo;s accuracy is proven.</p></div>
<p><strong>From our work:</strong> we built this for an Odoo client whose orders arrived in a shared inbox as email text, PDFs and Excel sheets. The agent creates a quotation for approval, notifies the approver on WhatsApp, prepares a restock request when stock is short, and hands any product it can&rsquo;t match to a person. <a href="{{/work/#odoo-order-to-cash-agent}}">Read the case study</a>.</p>
<p>If your customers order by email, someone on your team spends part of every day reading those emails and typing them into Odoo. The orders arrive in every shape: a few lines typed into the message, a PDF purchase order, a spreadsheet with forty rows. Re-keying them is slow, and the mistakes show up later as wrong deliveries and credit notes.</p>
<p>AI is now good at the reading part. This guide covers what Odoo does and doesn't do out of the box, the flow we use for an order agent, and the design decisions that separate a reliable setup from one that quietly creates bad orders. It draws on an <a href="{{/work/#odoo-order-to-cash-agent}}">order agent we built for an Odoo client</a>.</p>

<h2>What Odoo does out of the box, and what it doesn't</h2>
<ul>
<li><strong>Email aliases</strong> can turn an incoming email into a record in Odoo. That gets the email into the system, but it doesn't read the order lines and build a quotation from them.</li>
<li><strong>Odoo 19's AI features</strong> include an "Ask AI" assistant, AI fields, configurable AI agents and AI server actions. Odoo's documentation is clear about the limits: Ask AI can open views and reports but can't create or change data, and an AI server action "does not enforce business rules" or "guarantee the correctness of the operation". The business rules still have to come from you.</li>
<li><strong>Document digitisation (OCR)</strong> is built for supplier bills on the accounting side, not for customer purchase orders.</li>
<li><strong>Third-party apps</strong> on the Odoo Apps store offer AI order extraction. Some will fit simple cases. Evaluate them against the design points below before relying on one.</li>
</ul>
<p>So for most businesses, reading customer orders and turning them into clean quotations needs either a well-chosen app or a custom agent connected to Odoo.</p>

<h2>The flow that works</h2>
<ol>
<li><strong>Watch one shared orders inbox.</strong> Ask customers to send orders to a single address, so the agent has one place to look.</li>
<li><strong>Read the order in whatever format it arrives.</strong> Email text, PDF attachments and Excel sheets each need handling, and scanned PDFs need text recognition first.</li>
<li><strong>Match the customer and every product to Odoo records.</strong> This is the step that decides accuracy. Anything the agent can't match confidently goes to a person, never to a guess.</li>
<li><strong>Check stock</strong> for each line before anything is promised.</li>
<li><strong>Create a quotation, not a confirmed order.</strong> Then notify the approver, who reviews it in Odoo and confirms.</li>
<li><strong>Prepare a restock request when stock is short,</strong> for a person to approve before anything goes to a supplier.</li>
</ol>
<p>Once a person confirms the quotation, Odoo's normal process takes over: delivery, invoicing and payment follow the workflow you already use.</p>

<h2>Design decisions that matter</h2>
<h3>Start with quotations and a human approver</h3>
<p>Confirming a quotation in Odoo commits you to the order and starts the rest of your workflow, such as delivery orders when Inventory is installed. Keep a person approving every quotation until you have weeks of evidence that the agent's quotations need no edits. Track how often the approver changes something. That number tells you whether more autonomy is safe.</p>

<h3>Matching is the hard part</h3>
<p>Customers rarely use your product names. They use their own codes, old descriptions, or "the same as last time". Build the matching around your real data: internal references, any customer-specific codes you keep, and past orders from the same customer. Set a clear rule: if a line can't be matched with confidence, the agent flags it for a person rather than picking the closest product.</p>

<h3>Take prices from Odoo, not from the email</h3>
<p>Use your Odoo pricelists to price the quotation. If the customer's PO states a different price, flag the difference for the approver instead of copying it.</p>

<h3>Catch duplicates</h3>
<p>Customers resend orders, forward them with "please confirm", or send an amended version. Check each new email against recent quotations, for example by the customer's PO number and the email thread, before creating anything.</p>

<h3>Don't fight your replenishment settings</h3>
<p>If you already use Odoo's reordering rules or make-to-order routes, they may create purchase requests on their own. Decide which mechanism owns restocking so you don't get two requests for the same shortfall.</p>

<h3>Notifications: WhatsApp rules apply</h3>
<p>Notifying the approver on WhatsApp works well because people see it quickly. A message your business starts on WhatsApp must use an approved template and go to someone who has opted in, and template messages are charged per message. Keep the message short (customer, order value, a link to the quotation) and leave the details in Odoo.</p>

<h3>Leave an audit trail</h3>
<p>Log on each quotation what the agent did and which email it came from, so anyone can trace an order back to its source.</p>

<h2>Technical prerequisites</h2>
<ul>
<li><strong>API access.</strong> On Odoo Online, the external API is only available on the Custom plan, not on One App Free or Standard. Odoo.sh and on-premise installations can use it.</li>
<li><strong>Use the JSON-2 API.</strong> Odoo's new JSON-2 API is available from Odoo 19 (and Odoo Online 18.4). The older XML-RPC and JSON-RPC endpoints are deprecated, with removal scheduled for Odoo Online 21.1 (winter 2027) and Odoo 22 (autumn 2028). Don't build a new integration on them.</li>
<li><strong>A dedicated integration user</strong> with only the access rights the agent needs, using an API key you rotate, rather than a staff member's login.</li>
<li><strong>Real samples to test with.</strong> Collect a few weeks of actual order emails, including the messy ones, before building. They are your test set.</li>
</ul>

<h2>How to measure it</h2>
<p>Before you switch it on, record the current time per order and how often orders are entered wrongly. Afterwards, track:</p>
<ul>
<li>the share of orders matched completely without help</li>
<li>how often the approver edits a quotation</li>
<li>the time from email to approved quotation</li>
<li>errors that reach the customer</li>
</ul>
<p>Widen what the agent does on its own only when those numbers support it.</p>

<h2>When not to do this</h2>
<ul>
<li>You receive only a handful of email orders a week.</li>
<li>Most customers could use a portal or online shop instead, which gives you structured orders without AI.</li>
<li>Your product data in Odoo is incomplete or duplicated. Clean it first, or the agent will match against bad records.</li>
</ul>

<h2>The bottom line</h2>
<p>An order agent removes the re-keying, but the value comes from the design: one inbox, careful matching, quotations a person approves, prices from Odoo and a clear handoff for anything uncertain. If you'd like help deciding whether your order volume justifies it, see our <a href="{{/services/ai-automation/}}">AI and automation services</a>, read <a href="{{/blog/which-processes-to-automate-with-ai/}}">how to choose which processes to automate</a>, or <a href="{{/contact/}}">send us a few sample orders</a>, with personal details removed.</p>
<p class="meta">Sources: Odoo documentation on AI features and inbound email, as summarised by Carly (July 2026); Apideck, "How to integrate with the Odoo API" (updated 27 October 2026); Xyphen IT, "Odoo 19 and the end of XML-RPC" (May 2026); WhatsApp Business Policy and pricing. Checked 30 October 2026.</p>
</article></div></section>"""

AI_COST_KENYA_BODY = """<section class="band"><div class="wrap"><article class="prose">
""" + BYLINE.format(date="16 November 2026", mins=8) + """
<div class="callout"><p><strong>Short answer:</strong> in Kenya, AI automation has three costs: the one-off build, the monthly running costs, and maintenance. As a benchmark from our own published prices, an AI Kickstart (process audit, roadmap and one or two workflows automated) starts at $1,200 and a custom AI agent that acts in your ERP, CRM or WhatsApp at $3,500, assistants included, with running costs billed at cost and maintenance from $250 a month. Prices are in USD; Kenyan businesses can pay in KES. Choose a provider on process fit, system reach, human approval points and written maintenance terms, not on the demo.</p></div>

<p>&ldquo;What does AI automation cost?&rdquo; is usually the first question we get from Kenyan business owners, and most providers answer it with &ldquo;it depends&rdquo;. It does depend, but you can still put real numbers on it. This guide breaks the cost into its three layers, shows what moves each one up or down, and gives you the questions that separate a serious provider from a demo.</p>

<h2>First: automation, assistant or agent?</h2>
<p>The word &ldquo;AI&rdquo; covers three different purchases, and the price differences follow from what each one does:</p>
<ul>
<li><strong>Workflow automation.</strong> Rules move structured data between systems: a form submission becomes a CRM lead, an invoice triggers a WhatsApp reminder. Often no AI is needed at all, which makes this the cheapest and most predictable option.</li>
<li><strong>AI assistant.</strong> Answers questions from your own content, on your website or internally, and hands over to a person when it is out of its depth.</li>
<li><strong>AI agent.</strong> Does multi-step work in your real systems: reads an emailed order, checks stock in the ERP, prepares the quotation, asks a person to approve. This is the most powerful and the most expensive, because it has to be designed around your process.</li>
</ul>
<p>If you are not sure which you need, start with our <a href="{{/blog/which-processes-to-automate-with-ai/}}">practical audit of what to automate with AI</a>. The honest answer is sometimes that a rule-based workflow in Make, Zapier or n8n covers it, with no AI bill at all.</p>

<h2>The three layers of cost</h2>
<p>Whoever you hire, insist on seeing all three layers in writing. The build quote gets the attention; the other two decide what the system really costs over a year.</p>
<h3>1. The build (one-off)</h3>
<p>As a benchmark, these are our own published prices, in USD, payable in KES by Kenyan businesses:</p>
<div class="table-wrap"><table><thead><tr><th>Project</th><th>From</th><th>Notes</th></tr></thead><tbody>
<tr><td>AI Kickstart (audit, roadmap, 1&ndash;2 workflows)</td><td class="num">$1,200</td><td>About 2 weeks</td></tr>
<tr><td>Custom AI agent (assistants included)</td><td class="num">$3,500</td><td>Starts with an $800 discovery week, credited to the build</td></tr>
</tbody></table></div>
<p class="meta">Source: <a href="{{/pricing/}}">our published pricing</a>. Other agencies price differently; use these as a sanity check, not a market survey.</p>
<p>What moves a build up from the &ldquo;from&rdquo; price: the number of systems the agent must work in, approval steps and compliance requirements, extra channels (adding voice or Instagram to a WhatsApp agent), and messy data that needs cleaning before anything can be automated.</p>
<h3>2. Running costs (monthly, usage-based)</h3>
<p>These are not the agency&rsquo;s fees; they are bills from the platforms the automation runs on, and a fair provider passes them through at cost: AI model usage, WhatsApp message fees, and any automation plan such as Make, Zapier or n8n. For a WhatsApp-heavy assistant, the message fees can be the largest line, and Meta changed its pricing model this year, so read our <a href="{{/blog/whatsapp-ai-chatbot-rules-and-costs-2026/}}">guide to WhatsApp chatbot rules and costs in 2026</a> before you budget.</p>
<h3>3. Maintenance (monthly)</h3>
<p>Models change, APIs change, and your business changes. Someone has to notice when the agent starts failing and fix it. Our <a href="{{/pricing/}}">AI Care Plan</a> is from $250 a month for monitoring, error alerts, fixes and knowledge updates. If a provider has no maintenance offer, ask who you call six months after launch.</p>

<h2>What results look like when it works</h2>
<p>Two results from our own projects, both with the client&rsquo;s numbers rather than projections: a loan top-up agent for a Kenyan digital lender took in <strong>KES 5.4M in applications in its first week</strong> (<a href="{{/work/#loan-top-up-agent}}">case study</a>, and a full guide to <a href="{{/blog/ai-agents-for-lenders-kenya/}}">AI agents for lenders and SACCOs</a>), and a CRM sales agent cut a client&rsquo;s average reply time to new leads <strong>from about five days to instant</strong> (<a href="{{/work/#hubspot-crm-agent}}">case study</a>). Ask any provider you talk to for equivalent, specific results.</p>

<h2>Kenya-specific checks before you build</h2>
<ul>
<li><strong>WhatsApp policy.</strong> Meta restricts what some businesses, including some lending products, may do on WhatsApp regardless of how good the bot is. Check the policy before you design around the channel.</li>
<li><strong>M-Pesa behaviour.</strong> An STK Push prompt only stays open briefly (reports range from about 30 seconds to three minutes), so &ldquo;send a payment prompt with the reminder&rdquo; fails in practice. Trigger prompts only when the customer has just asked to pay; our <a href="{{/blog/mpesa-stk-push-integration-guide/}}">M-Pesa integration guide</a> covers the details.</li>
<li><strong>Data protection.</strong> Automated outreach and customer data fall under the Data Protection Act 2019, including consent and opt-out duties, and your business may need to be registered with the ODPC. Confirm your obligations with your own legal or compliance adviser before an agent starts messaging customers.</li>
</ul>

<h2>Seven questions that separate providers</h2>
<ol>
<li><strong>Will you give me a fixed, itemised quote?</strong> &ldquo;It depends&rdquo; is fine before discovery, not after it.</li>
<li><strong>What happens before you build?</strong> A provider who starts building before mapping your process is guessing at your expense. (Ours is a paid discovery week, credited to the build.)</li>
<li><strong>Which of my systems can the agent actually work in?</strong> Get the list in writing: ERP, CRM, WhatsApp, M-Pesa, your own database.</li>
<li><strong>Where exactly does a person approve or take over?</strong> If the answer is &ldquo;the AI handles everything&rdquo;, walk away. Every agent we build hands decisions to a person at defined points.</li>
<li><strong>What are the running costs at my volumes?</strong> Ask for the model, message and platform fees estimated at your real numbers, billed at cost.</li>
<li><strong>Who maintains it, and what does that cost?</strong> Get the monthly figure and what it covers in writing.</li>
<li><strong>Can you show a specific, verifiable result?</strong> Numbers and a named system beat a slick demo.</li>
</ol>

<p>If you want the same questions answered about your own processes, our <a href="{{/services/ai-automation/}}">AI and automation service</a> starts with exactly that audit, and our <a href="{{/pricing/}}">prices are published</a> so you can sanity-check any quote, including ours.</p>
</article></div></section>
"""

AGENT_BUILDER_BODY = """<section class="band"><div class="wrap"><article class="prose">
""" + BYLINE.format(date="16 November 2026 · Updated 29 November 2026", mins=9) + """
<div class="callout"><p><strong>Short answer:</strong> Agent Builder is HubSpot&rsquo;s no-code tool for creating your own AI agents inside HubSpot. It&rsquo;s available on Starter, Professional and Enterprise editions of the main Hubs, reaches tools outside HubSpot through a fixed list of connectors plus Zapier, and runs on HubSpot Credits at $10 per 1,000. It&rsquo;s a good fit when the whole job lives in HubSpot and those connectors. When the process depends on an ERP, a credit system or an in-house database, or needs strictly enforced steps and approvals, a custom agent is usually the better build.</p></div>

<p>HubSpot opened Agent Hub, its home for AI agents, to public beta in July 2026 for Professional and Enterprise customers, and its help centre now lists Starter editions too. Agent Builder is the part of it most teams ask us about, and the question is usually the same: can you build the agent you need without leaving HubSpot? Often, yes. This guide covers what Agent Builder can do, where its limits are, and how to decide quickly.</p>

<h2>What is HubSpot Agent Builder?</h2>
<p>HubSpot groups its AI features under the Breeze name. Agent Hub is where agents live: HubSpot&rsquo;s pre-built agents, such as the customer and prospecting agents, alongside any agents you create yourself. Agent Builder is the no-code tool for creating your own. You describe the job, give the agent instructions and knowledge, choose which tools it may use, and set how much freedom it has to act.</p>
<p class="meta">Sources: <a href="https://www.hubspot.com/products/artificial-intelligence/ai-agents" rel="nofollow">HubSpot&rsquo;s AI agents page</a>; beta timing and editions as reported by <a href="https://www.cxtoday.com/ai-automation-in-cx/hubspot-takes-aim-at-ai-agent-sprawl/" rel="nofollow">CX Today</a>. Checked 16 November 2026.</p>

<h2>What can an agent built with it do?</h2>
<ul>
<li><strong>Work your CRM.</strong> Read and update contacts, deals and tickets, and answer from your own HubSpot content.</li>
<li><strong>Reach a defined set of outside tools.</strong> Supported connectors include Gmail, Google Calendar, Slack, Notion, Asana, Gong and Xero, with Zapier as the catch-all bridge.</li>
<li><strong>Act only with the permissions you set.</strong> Each tool is set to &ldquo;Always allow&rdquo;, &ldquo;Ask permission&rdquo; or &ldquo;Never allow&rdquo;, so you control what the agent does on its own.</li>
</ul>
<p>That covers a lot of real work: lead follow-ups, research on CRM records, routing conversations, and keeping internal tools updated.</p>

<h2>What can&rsquo;t Agent Builder reach?</h2>
<p>These are the limits behind most of the custom-build requests we get from businesses already on HubSpot:</p>
<ul>
<li><strong>Systems off the connector list.</strong> Most ERPs, including Odoo, lenders&rsquo; credit systems and in-house databases aren&rsquo;t supported connectors. Zapier can sometimes bridge the gap, but it adds another dependency, and each Zapier MCP tool call uses two Zapier tasks.</li>
<li><strong>Strictly enforced steps.</strong> Agent Builder steers behaviour through instructions and settings. A fixed sequence of qualifying questions, an approval before any commitment, or a hard rule about exactly when a person takes over live in prompts, not code. A custom agent can enforce them in code.</li>
<li><strong>One conversation across the whole business.</strong> When a single conversation has to check stock in an ERP, create an order, update the CRM and alert a person, it is often simpler to build one agent with direct access to each system than to chain connectors.</li>
<li><strong>Limits that vary by edition.</strong> Agent Builder works on Starter, Professional and Enterprise editions of Marketing, Sales, Service, Data and Content Hub, but Starter accounts trigger agents from simpler automations rather than full workflows, and Starter includes only 500 credits a month. HubSpot&rsquo;s ready-made customer agent still needs Professional or Enterprise.</li>
</ul>

<h2>How to build an agent in Agent Builder, step by step</h2>
<ol>
<li><strong>Check access.</strong> A Super Admin turns on HubSpot&rsquo;s generative AI settings (including CRM data and Breeze Assistant access). You need Super Admin or Agent Builder permission.</li>
<li><strong>Create the agent.</strong> Go to Agents &rsaquo; Agent Hub, then choose Create &rsaquo; Agents. Alternatively, describe the agent to Breeze Assistant and it drafts one for you to refine.</li>
<li><strong>Write the instructions:</strong> the agent&rsquo;s role, goal, approach and expected output.</li>
<li><strong>Add actions</strong> from the HubSpot, Default or MCP tabs. Default actions include web browsing and reading or writing CRM records, and MCP connects supported outside tools.</li>
<li><strong>Add knowledge,</strong> such as knowledge vaults, your brand kit and ideal customer profiles, so the agent has the context on every run.</li>
<li><strong>Define inputs,</strong> such as the CRM record the agent works on.</li>
<li><strong>Set access:</strong> who can use and edit the agent.</li>
<li><strong>Test it.</strong> HubSpot says testing doesn&rsquo;t consume credits. Check the output, refine the instructions and test again.</li>
<li><strong>Check costs and set limits.</strong> Run history shows estimated credits per run, and you can cap monthly runs.</li>
<li><strong>Publish and run it</strong> from a workflow (Professional and Enterprise) or an automation (Starter), or add it to CRM record cards.</li>
</ol>
<p class="meta">Source: HubSpot Knowledge Base, &ldquo;Create and customize agents in the agent builder&rdquo; (updated 13 October 2026) and &ldquo;Build agents with Breeze Assistant&rdquo; (updated 21 October 2026). Checked 29 November 2026.</p>

<h2>What do agents cost to run?</h2>
<p>Agents run on HubSpot Credits, priced at $10 per 1,000 credits ($0.01 each).</p>
<div class="table-wrap"><table><thead><tr><th>Item</th><th>Credits</th><th>Cost</th></tr></thead><tbody>
<tr><td>Customer agent: one resolved text conversation</td><td class="num">50</td><td class="num">$0.50</td></tr>
<tr><td>Customer agent: one minute of voice (beta)</td><td class="num">50</td><td class="num">$0.50</td></tr>
<tr><td>Prospecting agent: outreach recommended for one lead</td><td class="num">100</td><td class="num">$1.00</td></tr>
<tr><td>Data agent: one response for one record</td><td class="num">10</td><td class="num">$0.10</td></tr>
<tr><td>AI action in a workflow</td><td class="num">10</td><td class="num">$0.10</td></tr>
<tr><td>Custom agents (beta): one action unit</td><td class="num">1</td><td class="num">$0.01</td></tr>
</tbody></table></div>
<p>A custom agent&rsquo;s cost per run depends on how many action units its work needs, so run it in test, then check the estimate in Run history before you switch it on. The monthly allowance for most Hubs is 500 credits on Starter, 3,000 on Professional and 5,000 on Enterprise (Data Hub and Customer Platform include more). Allowances don&rsquo;t add up across products: you get the highest one that applies. A customer-agent conversation counts as resolved when the agent handles it and it isn&rsquo;t handed to a person within 72 hours.</p>
<p class="meta">Source: HubSpot Product and Services Catalog (credits rate sheet) and HubSpot&rsquo;s customer agent page, checked 29 November 2026. Customers on HubSpot&rsquo;s flexible seats-and-credits pricing have different rates. HubSpot changes pricing often, so confirm current rates before you budget.</p>

<h2>When is Agent Builder enough?</h2>
<ul>
<li>The work lives in HubSpot: your contacts, deals, tickets and content are already there.</li>
<li>Every outside tool you need is on the connector list, or a simple Zapier step covers it.</li>
<li>The job is standard: follow-ups, qualification, support answers, research on CRM records.</li>
<li>You want HubSpot to maintain the platform while you own the instructions and content.</li>
</ul>
<p>If most of those are true, build it in Agent Builder first and measure for a month. That result becomes your baseline for any custom-build decision.</p>

<h2>When do you need a custom agent instead?</h2>
<p>When the process runs through systems HubSpot can&rsquo;t reach directly, needs strictly enforced steps and approvals, or spans several business systems in one conversation. That is the kind of agent we build: one agent with access to each of the client&rsquo;s systems, and to its people. One <a href="{{/work/#hubspot-crm-agent}}">HubSpot CRM agent we built</a> replies to leads across WhatsApp, email, Instagram and Facebook, qualifies them into the CRM and hands over to a person for custom offers; the client&rsquo;s average reply time went from about five days to instant. A custom agent can also write everything back into HubSpot through its API, so HubSpot stays your single record either way.</p>
<p>For the full decision, read our comparison: <a href="{{/blog/hubspot-breeze-vs-custom-ai-agent/}}">HubSpot&rsquo;s AI agents vs a custom AI agent</a>.</p>

<h2>How to decide in ten minutes</h2>
<ol>
<li>Write down the process end to end, including every system it touches. Our <a href="{{/blog/which-processes-to-automate-with-ai/}}">AI automation audit</a> shows how.</li>
<li>Tick off each system against the connector list above. All covered? Agent Builder is the cheap experiment.</li>
<li>Price the credits at your real monthly volume and compare with a quoted build and running cost.</li>
<li>Whichever route you choose, decide where a person approves or takes over before you build.</li>
</ol>
</article></div></section>
"""

BREEZE_VS_CUSTOM_BODY = """<section class="band"><div class="wrap"><article class="prose">
""" + BYLINE.format(date="28 October 2026 · Updated 5 December 2026", mins=9) + """
<p>If your business runs on HubSpot, you have two ways to add AI agents: switch on HubSpot's own Breeze agents, or build a custom agent around your process. Agencies that build agents, ourselves included, have an obvious bias here, so we'll say it up front: for many HubSpot customers, the built-in agents are the right place to start.</p>
<p>This guide sets out what HubSpot's agents do today, what they cost, and the specific situations where a custom agent is worth building instead.</p>
<div class="callout"><p><strong>Short answer:</strong> start with HubSpot&rsquo;s built-in agents if the work lives in HubSpot, the systems you need are on its connector list and your edition includes the agent you need (the ready-made customer agent needs Professional or Enterprise). Build a custom agent when the process runs through systems HubSpot can&rsquo;t reach, such as an ERP or an in-house database, needs strictly enforced steps and approvals, or spans several systems in one conversation.</p></div>
<p><strong>Looking for HubSpot Agent Builder?</strong> Our <a href="{{/blog/hubspot-agent-builder/}}">HubSpot Agent Builder guide</a> covers how to build an agent step by step, which editions include it and what it costs in credits.</p>

<h2>What HubSpot's agents do today</h2>
<p>HubSpot groups its AI under the Breeze name. The two agents most businesses ask about are:</p>
<ul>
<li><strong>Customer agent.</strong> Answers customer questions from your own content, can take actions in your CRM, and hands over to your team with full context. HubSpot lists email, chat, forms, WhatsApp, Facebook Messenger and voice as channels. It requires a Professional or Enterprise edition. HubSpot quotes an average resolution rate of 70% on its <a href="https://www.hubspot.com/products/artificial-intelligence/ai-customer-service-agent">customer agent page</a> and 65% in its <a href="https://www.hubspot.com/agent-hub-roi-calculator">ROI calculator</a>.</li>
<li><strong>Prospecting agent.</strong> Researches leads in your CRM and recommends personalised outreach.</li>
</ul>
<p>HubSpot also offers agents for content, data enrichment and deal progression, plus an Agent Builder for creating your own agents inside HubSpot (covered in detail in our <a href="{{/blog/hubspot-agent-builder/}}">Agent Builder guide</a>). Those agents can reach outside HubSpot through a set of supported connectors, including Gmail, Google Calendar, Slack, Notion, Asana, Gong and Xero, and through Zapier. You set each tool to "Always allow", "Ask permission" or "Never allow".</p>

<h2>What they cost</h2>
<p>Agents run on HubSpot Credits, priced at $10 per 1,000 credits ($0.01 each).</p>
<div class="table-wrap"><table><thead><tr><th>Item</th><th>Credits</th><th>Cost</th></tr></thead><tbody>
<tr><td>Customer agent: one resolved text conversation</td><td class="num">50</td><td class="num">$0.50</td></tr>
<tr><td>Customer agent: one minute of voice (beta)</td><td class="num">50</td><td class="num">$0.50</td></tr>
<tr><td>Prospecting agent: outreach recommended for one lead</td><td class="num">100</td><td class="num">$1.00</td></tr>
</tbody></table></div>
<p>The monthly allowance for most Hubs is 500 credits on Starter, 3,000 on Professional and 5,000 on Enterprise.</p>
<p class="meta">Source: HubSpot Product and Services Catalog and HubSpot's customer agent page, checked 28 October 2026. HubSpot changes pricing often, so confirm current rates before you budget.</p>
<p>A resolution counts when the agent handles the conversation and it isn't handed to a person within 72 hours. Run the numbers for your own volume. A Professional allowance of 3,000 credits covers 60 resolved conversations a month, and each additional 1,000 resolutions costs $500 in credits. That is often a good price for support work. It's simply a cost to put in the comparison, not a reason to avoid the agent.</p>

<h2>When HubSpot's own agents are the better choice</h2>
<ul>
<li><strong>The work lives in HubSpot.</strong> Your knowledge base, tickets, contacts and deals are already there, so the agent has the context it needs.</li>
<li><strong>You're already on Professional or Enterprise.</strong> You can test the agents without new contracts or a build project.</li>
<li><strong>The job is standard.</strong> Answering support questions, qualifying inbound leads and recommending outreach are what these agents are designed for.</li>
<li><strong>You want the vendor to maintain it.</strong> HubSpot handles hosting, model updates and the interface. Your job is content quality and settings.</li>
</ul>
<p>If most of those are true, start there. Measure resolution rates and handoffs for a month before deciding you need anything more.</p>

<h2>When a custom agent is worth building</h2>
<ul>
<li><strong>The process runs through systems HubSpot can't reach directly.</strong> An ERP like Odoo, a lender's credit system or your own database usually isn't on the supported connector list. Zapier can sometimes bridge the gap, but it adds another dependency, and each Zapier MCP tool call uses two Zapier tasks.</li>
<li><strong>You need strict control over the steps.</strong> For example: a fixed sequence of qualifying questions, approval before any commitment, or rules about exactly when a person takes over. A custom agent can enforce those in code rather than in prompt instructions.</li>
<li><strong>One agent has to work across the whole business.</strong> When a single conversation needs to check stock in the ERP, create an order, update the CRM and alert a person in Slack, it can be simpler to build one agent with access to each system than to chain several tools.</li>
<li><strong>Your edition or setup doesn't fit.</strong> The customer agent needs Professional or Enterprise. If you're on Starter, or your customer data is split between HubSpot and other tools, compare the cost of upgrading with the cost of building.</li>
</ul>

<h2>The costs of a custom agent, honestly</h2>
<p>A custom agent isn't automatically cheaper. You pay to design and build it, then for AI model usage, hosting, monitoring and maintenance as APIs and models change. Someone also has to own it when it breaks. Ask any provider, including us, to put the build cost, monthly running cost and maintenance terms in writing, and compare those with your HubSpot credit spend at realistic volumes.</p>

<h2>Often the answer is both</h2>
<p>The two aren't mutually exclusive. A common, sensible setup is to use HubSpot's customer agent for support questions inside HubSpot, and a custom agent for a cross-system process that writes its results back into HubSpot through its API. HubSpot stays your single record of customers and deals either way.</p>

<h2>An example from our work</h2>
<p>We built a <a href="{{/work/#hubspot-crm-agent}}">HubSpot CRM agent</a> for a business that was taking about five days to reply to leads and missing many inbound enquiries. The agent sources prospects from Google Places, qualifies them into HubSpot, replies instantly across WhatsApp, email, Instagram and Facebook, and hands over to a person when the lead asks for one or wants a custom offer or a better price. Average reply time went from about five days to instant.</p>
<p>The lesson wasn't about the platform. The result came from designing the process: which leads to pursue, what to say first, and exactly when a person should step in. Whichever route you take, do that design work first. Our guide to <a href="{{/blog/which-processes-to-automate-with-ai/}}">choosing which processes to automate with AI</a> walks through it.</p>

<h2>Need help with HubSpot Breeze?</h2>
<p>We help businesses decide whether HubSpot&rsquo;s own agents will do the job, then set them up and test them properly: instructions, knowledge sources, handoff rules and credit limits. When the process runs beyond HubSpot, into an ERP, WhatsApp or an in-house system, we build a custom agent that writes its results back to HubSpot. We&rsquo;re platform-neutral, so if Breeze is enough, we&rsquo;ll tell you. See our <a href="{{/services/ai-automation/}}">AI automation services</a> or <a href="{{/contact/}}">book a call</a>.</p>

<h2>A quick decision checklist</h2>
<ol>
<li>Is the data the agent needs already in HubSpot? If yes, try HubSpot's agents first.</li>
<li>Does the process need systems that aren't on HubSpot's connector list? If yes, price a custom agent or a hybrid setup.</li>
<li>What will it cost at your real monthly volume, in credits on one side and build plus running costs on the other?</li>
<li>Who maintains it, and how will you know when it gets something wrong?</li>
<li>What are the handoff rules, and are they enforced or just suggested?</li>
</ol>
<p>If you'd like a second opinion on your setup, our <a href="{{/services/ai-automation/}}">AI and automation team</a> can review it and tell you honestly whether HubSpot's own agents will do the job. Or <a href="{{/contact/}}">describe your process</a> and we'll reply within one working day.</p>
<p class="meta">Sources: HubSpot, <a href="https://www.hubspot.com/products/artificial-intelligence/ai-customer-service-agent">AI customer agent product page</a> and <a href="https://www.hubspot.com/agent-hub-roi-calculator">Agent Hub ROI calculator</a>; HubSpot Product and Services Catalog (HubSpot Credits); HubSpot Knowledge Base, "Connect apps to HubSpot's AI agents" (updated 18 September 2026); Zapier MCP documentation. All checked 28 October 2026.</p>
</article></div></section>"""

AI_AUDIT_BODY = """<section class="band"><div class="wrap"><article class="prose">
""" + BYLINE.format(date="27 October 2026", mins=8) + """
<p>Most AI projects that disappoint don't fail because the AI is weak. They fail because someone picked a tool before they understood the process. Gartner predicts that more than 40% of agentic AI projects will be cancelled by the end of 2027 because of escalating costs, unclear business value or inadequate risk controls.</p>
<p>The fix is unglamorous: audit the work first, then choose the simplest technology that does the job. This is how we approach it before building anything.</p>

<h2>Step 1: map the process as it really runs</h2>
<p>Write down what actually happens, not what the procedure document says. For each process, record:</p>
<ul>
<li><strong>The trigger:</strong> an email arrives, a form is submitted, a payment comes in.</li>
<li><strong>Every step and who does it,</strong> including the copy-pasting between tools that nobody lists.</li>
<li><strong>Volume and time:</strong> how often it happens each week and how long each run takes. Measure it rather than guessing.</li>
<li><strong>Exceptions:</strong> how often a case doesn't fit the normal path, and what people do then.</li>
<li><strong>Systems and data:</strong> where the inputs live, and whether those tools have an API.</li>
</ul>
<p>Sitting with the person who does the work for an hour usually tells you more than a workshop. You'll find the workarounds, the spreadsheet that holds everything together, and the step that only one person knows.</p>

<h2>What is AI-led process discovery, and which tools do it?</h2>
<p><strong>AI-led process discovery uses software to map how work really happens, either from your systems' event logs (process mining) or from recorded desktop activity (task mining), then highlights repetitive steps worth automating. Established tools include Celonis, SAP Signavio, UiPath, Microsoft Power Automate Process Mining, Mimica and Skan.ai.</strong></p>
<ul>
<li><strong>Process mining, from system logs:</strong> Celonis, SAP Signavio Process Intelligence, UiPath Process Mining, Microsoft Power Automate Process Mining, IBM Process Mining and Apromore, which has a free Community Edition.</li>
<li><strong>Task mining, from desktop activity:</strong> Mimica and Skan.ai, which capture work across applications and use AI to build process maps, plus the task-mining modules from UiPath, Celonis and Microsoft.</li>
</ul>
<p>These tools are built for large organisations with high volumes and well-logged systems. For most small businesses, an hour shadowing the person who does the work, plus a simple log of volumes and time per task (Step 1 above), finds the same opportunities for far less. Consider a discovery tool once you have many people doing the same process across several systems.</p>
<p class="meta">Sources: Superkind, "The best AI tools for process mining in 2026" (23 August 2026); Mimica, "Top 10 task mining tools in 2026" (21 September 2026). Both publishers sell related products. Checked 29 November 2026.</p>

<h2>Step 2: score each candidate</h2>
<p>A good automation candidate scores well on most of these:</p>
<div class="table-wrap"><table><thead><tr><th>Question</th><th>Good sign</th><th>Warning sign</th></tr></thead><tbody>
<tr><td>How often does it happen?</td><td>Daily or many times a week</td><td>A few times a month</td></tr>
<tr><td>Is it digital end to end?</td><td>Inputs arrive by email, form or system</td><td>Paper, phone calls, in-person checks</td></tr>
<tr><td>Can the systems be connected?</td><td>Tools have APIs or built-in integrations</td><td>No API, or only screen access</td></tr>
<tr><td>How stable is the process?</td><td>Same steps every time, agreed by the team</td><td>Changes weekly, or nobody agrees how it works</td></tr>
<tr><td>What does a mistake cost?</td><td>Easy to spot and reverse</td><td>Money, legal or safety consequences</td></tr>
<tr><td>Does speed matter?</td><td>Customers wait on it</td><td>Nobody notices a delay</td></tr>
</tbody></table></div>
<p>Then estimate the payback: hours saved per month, plus anything speed is worth, against the cost to build and run it. If you can't name the benefit in a sentence, don't automate it yet.</p>

<h2>Step 3: pick the simplest tool that works</h2>
<p>"AI automation" covers three different things, and most processes only need the first:</p>
<ul>
<li><strong>Rule-based automation.</strong> If the inputs are structured, such as a form field or a payment status, a workflow tool like Make, Zapier or n8n, or the automation built into your CRM or ERP, is cheaper, faster and fully predictable. No AI needed.</li>
<li><strong>An AI step inside a workflow.</strong> Use AI where a person currently has to read something: free-text emails, PDFs, chat messages. The AI turns them into structured data, and ordinary rules take over from there.</li>
<li><strong>An AI agent.</strong> Use an agent when the work needs a back-and-forth conversation or a choice between several actions, such as qualifying a lead or collecting a complete application. Agents are the most flexible option and need the most guardrails.</li>
</ul>
<p>Gartner's own advice runs along the same lines: use agents where decisions are needed, automation for routine workflows, and assistants for simple retrieval.</p>

<h2>Step 4: design the human in the loop</h2>
<p>Before building, write down three lists:</p>
<ul>
<li><strong>What the AI may do on its own:</strong> reply to a lead, create a draft order, log activity.</li>
<li><strong>What needs approval:</strong> anything involving money, commitments or exceptions.</li>
<li><strong>When it must hand over:</strong> the customer asks for a person, the request is unusual, or the AI isn't confident.</li>
</ul>
<p>Log every action the AI takes, alert someone when a run fails, and review a sample of conversations every week at first. AI models can produce confident, wrong answers, so the design has to assume mistakes will happen and catch them.</p>

<h2>Step 5: measure, pilot one process, then expand</h2>
<p>Record the baseline before you build: time per run, response time, error rate, volume. Automate one process, run it alongside the old way for a short period if the stakes are high, and compare. Expand only when the numbers hold up.</p>

<h2>What this looks like in practice</h2>
<ul>
<li><strong>Emailed orders into Odoo.</strong> Orders arrived as email text, PDFs and spreadsheets that staff re-keyed. Reading those is a genuine AI task, so an <a href="{{/work/#odoo-order-to-cash-agent}}">order agent</a> reads each one, matches the customer and products to Odoo records, checks stock and creates a quotation for a person to approve. Once approved, Odoo's own workflow takes over.</li>
<li><strong>Lead replies in HubSpot.</strong> Leads were waiting about five days for a reply, and many inbound enquiries were missed. Speed matters here: a Harvard Business Review study of 1.25 million leads found that companies contacting leads within an hour were seven times as likely to qualify them as those that waited even an hour longer. Our <a href="{{/work/#hubspot-crm-agent}}">HubSpot CRM agent</a> replies instantly and hands over to a person for custom offers and price negotiation.</li>
<li><strong>Loan top-ups for a lender.</strong> The agent collects complete applications, and a credit analyst makes every decision. The <a href="{{/work/#loan-top-up-agent}}">loan top-up agent</a> took in KES 5.4M in applications in its first week.</li>
</ul>

<h2>When not to automate yet</h2>
<ul>
<li>The process isn't agreed or changes every week. Fix the process first.</li>
<li>It happens rarely, so the build and maintenance cost more than the time saved.</li>
<li>A mistake would be costly or hard to reverse and no one can review the output.</li>
<li>The data lives in tools with no API, so the "automation" would be fragile screen-clicking.</li>
<li>You can't measure the benefit.</li>
</ul>

<h2>The bottom line</h2>
<p>Map the process, score it honestly, use the simplest tool that does the job, and keep a person responsible for anything that matters. That sequence decides whether automation saves money or becomes another abandoned pilot. If you'd like a second opinion on which of your processes are worth automating, our <a href="{{/services/ai-automation/}}">AI Kickstart</a> starts with exactly this audit, or <a href="{{/contact/}}">send us a short description of the process</a>.</p>
<p class="meta">Sources: Gartner, "Gartner Predicts Over 40% of Agentic AI Projects Will Be Canceled by End of 2027", 25 June 2025. Oldroyd, McElheran and Elkington, "The Short Life of Online Sales Leads", Harvard Business Review, March 2011.</p>
</article></div></section>"""

LENDER_AGENTS_BODY = """<section class="band"><div class="wrap"><article class="prose">
""" + BYLINE.format(date="27 October 2026 · Updated 16 November 2026", mins=7) + """
<p>Digital lenders, microfinance banks and SACCOs in Kenya already hold one of their most valuable assets: customers with a repayment history. Going back to the good borrowers, offering them more and collecting a complete application takes staff time. An AI agent can do the repetitive parts of that work, provided it's designed around the rules lenders operate under.</p>
<p>This guide explains how a top-up agent works, using one we built for a Kenyan digital lender. In its first week live it took in <strong>KES 5.4M in loan top-up applications</strong>.</p>
<div class="callout"><p><strong>Short answer:</strong> an AI agent can find customers who repay on time, send each one a top-up offer by SMS, qualify them on WhatsApp and file complete applications in the CRM, while a credit analyst makes every lending decision. One agent we built this way took in KES 5.4M in top-up applications in its first week. Check WhatsApp policy before you build: some lending products can&rsquo;t be promoted there at all.</p></div>

<h2>The problem: good borrowers nobody has time to call</h2>
<p>A customer who has repaid on time is a known risk. But offering top-ups usually means a loan officer working through a list, contacting each customer, asking the same qualifying questions and typing the answers into a system. That limits how many eligible customers ever hear about an offer.</p>

<h2>How a top-up agent works</h2>
<ol>
<li><strong>Find eligible customers.</strong> The agent connects to the lender's credit or loan management system and picks out customers who are repaying well, using the lender's own eligibility rules.</li>
<li><strong>Make the offer by SMS.</strong> Customers who have consented to receive offers get a short SMS with a top-up offer, an opt-out, and a link that opens a WhatsApp chat with the agent.</li>
<li><strong>Qualify on WhatsApp.</strong> The agent asks the questions the credit team needs, such as the amount, the collateral offered and how the funds will be used, and follows up if an answer is missing or unclear.</li>
<li><strong>Log a complete application.</strong> Each finished application goes into the CRM in a structured format, ready for review.</li>
<li><strong>A person decides.</strong> A credit analyst reviews every application and makes the lending decision. The agent never approves a loan.</li>
</ol>

<h2>Why SMS first, then WhatsApp</h2>
<p>SMS reaches every phone, including feature phones, without mobile data, so it suits the first offer. WhatsApp suits a conversation: customers answer at their own pace and can come back to the chat later.</p>
<p>The order also matters for WhatsApp's rules and pricing. A business can only start a WhatsApp conversation with an approved message template, sent to someone who has opted in, and marketing templates are charged per message. When the customer taps the link and messages you first, a 24-hour customer service window opens for replies. Since 1 October 2026, only the first 1,000 of those service messages a month on each business number are free; after that, each is charged at <a href="https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing">Meta's published rates</a>. Budget for messaging costs at volume.</p>
<div class="callout"><p><strong>Check WhatsApp's lending rules before you build.</strong> Meta's WhatsApp Business Policy prohibits using WhatsApp to buy, sell or promote payday loans, paycheck advances, peer-to-peer lending and debt collection, "irrespective of" any licence the business holds, and Meta applies it at its own discretion. If your product could fall into those categories, run the conversation on a channel you control instead, such as your app, USSD or a web form, and keep the same agent behind it.</p></div>

<h2>Keep a human in the loop</h2>
<p>For lending, the agent should collect and organise information, not make credit decisions. Keeping an analyst responsible for every approval protects the lender's risk standards, keeps the process explainable to regulators and customers, and means the AI never gives a customer a promise the lender can't keep. The agent should also hand the conversation to a person whenever the customer asks for one.</p>

<h2>Compliance basics</h2>
<ul>
<li><strong>Consent for offers.</strong> A top-up offer is direct marketing. Under the Data Protection Act 2019 (section 37), using personal data for commercial purposes needs consent unless another law authorises it. The Data Protection (General) Regulations 2021 require a simple, free opt-out in marketing messages. In a case reported in April 2026, the ODPC ordered lender Platinum Credit to pay a customer KES 400,000 for promotional SMS and calls sent without his consent (<a href="https://www.businessdailyafrica.com/bd/corporate/companies/lender-to-pay-phone-user-for-unsolicited-loan-calls-texts-5287150">Business Daily</a>).</li>
<li><strong>Data minimisation.</strong> Send the AI only the data it needs and document where it is processed. Don't ask customers to type full card or bank account numbers into WhatsApp, which Meta's policy also prohibits.</li>
<li><strong>Full disclosure of terms.</strong> Licensed digital credit providers must give customers the loan terms, including the cost of credit, before a loan is granted. The agent should use the lender's approved wording and never improvise rates or terms.</li>
<li><strong>Collections conduct.</strong> The CBK Digital Credit Providers Regulations 2022 forbid using a borrower's phone contacts to chase repayments, and forbid threats or shaming. Any reminder agent must stay well inside those lines.</li>
<li><strong>Who regulates you.</strong> Digital credit providers are licensed by the Central Bank of Kenya. SASRA regulates deposit-taking SACCOs and some non-deposit-taking SACCOs, including larger and digital ones. The agent works inside your existing approval and disclosure process and doesn't replace it.</li>
</ul>
<p class="meta">This is a summary, not legal advice. Confirm your obligations with your compliance team or legal adviser. Sources: <a href="https://business.whatsapp.com/policy">WhatsApp Business Messaging Policy</a>; <a href="https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing">WhatsApp Business Platform pricing</a>; Data Protection Act 2019; Data Protection (General) Regulations 2021; CBK Digital Credit Providers Regulations 2022; SASRA.</p>

<h2>Other places an agent helps a lender</h2>
<ul>
<li><strong>New loan applications:</strong> the same structured intake for first-time borrowers, on whichever channel your product is allowed to use.</li>
<li><strong>Repayment reminders:</strong> a polite SMS before the due date with the Paybill and account number. Don't push an M-Pesa prompt with the reminder: an STK Push prompt only stays open briefly, from about 30 seconds to three minutes, so it times out unless the customer is holding the phone. Instead, let the customer ask to pay, for example by replying or tapping a link, and send the prompt at that moment. Our <a href="{{/blog/mpesa-stk-push-integration-guide/}}">M-Pesa STK Push guide</a> explains the timing. Keep reminders off WhatsApp, where debt collection is prohibited.</li>
<li><strong>Member questions:</strong> balances, statements and loan status, answered from your own system after the member is verified. This depends on your core system having an API the agent can safely read from.</li>
<li><strong>Lead follow-up:</strong> instant replies to enquiries from your website and social pages. A CRM agent we built cut the reply time to new leads <a href="{{/work/#hubspot-crm-agent}}">from about five days to instant</a>.</li>
</ul>

<h2>What it takes to build one</h2>
<p>The AI conversation is rarely the hard part. The work goes into:</p>
<ul>
<li>connecting your credit system, SMS gateway, the conversation channel and the CRM</li>
<li>agreeing eligibility rules, approved wording and handoff rules with your credit and compliance teams</li>
<li>consent records and opt-outs</li>
<li>testing the conversation against real customer answers</li>
</ul>
<p>Start with one use case, measure applications and approval rates, and expand from there.</p>
<p>Read the full <a href="{{/work/#loan-top-up-agent}}">loan top-up agent case study</a>, see our <a href="{{/services/ai-automation/}}">AI and automation services</a>, or <a href="{{/contact/}}">tell us about your lending process</a>.</p>
</article></div></section>"""

EAST_AFRICA_BODY = """<section class="band"><div class="wrap"><div class="grid g2" style="gap:48px">
<div class="prose">
<h2 style="margin-top:0">A Nairobi team that knows your market</h2>
<p>We're based in Nairobi and work across the region, with businesses in Kenya, Uganda, Tanzania and Rwanda, as well as clients abroad. Across East Africa, your customers pay by mobile money, message you on WhatsApp and browse on mid-range Android phones, and we build for exactly that. You get the same founder-led team and process we bring to every client, and in Nairobi you can meet us face to face.</p>
<h3>AI agents for East African businesses</h3>
<p>We help you find where AI pays off, then build agents that work inside your systems. One agent built for a digital lender took in <strong>KES 5.4M in loan top-up applications in its first week</strong>. Read the <a href="{{/work/#loan-top-up-agent}}">case study</a> and our guide to <a href="{{/blog/ai-agents-for-lenders-kenya/}}">AI agents for lenders and SACCOs</a>, or see our <a href="{{/services/ai-automation/}}">AI services</a>. New to budgeting for this? Start with <a href="{{/blog/ai-automation-cost-kenya/}}">what AI automation costs in Kenya</a>.</p>
<h3>Websites that work on East African connections</h3>
<p>Many of your visitors are on mobile data, so every kilobyte counts. We build lightweight, mobile-first sites that load quickly on 3G and budget phones, rank well on Google and don't drain your customers' bundles.</p>
<h3>M-Pesa and mobile money integration</h3>
<p>We integrate M-Pesa through the Daraja API: STK Push checkout, C2B Paybill and Till payments, B2C payouts and automatic reconciliation with your orders or accounting system. Our <a href="{{/blog/mpesa-stk-push-integration-guide/}}">M-Pesa STK Push integration guide</a> explains how it works.</p>
<p>Mobile money is just as central elsewhere in the region, through different providers. MTN and Airtel lead in Uganda (<a href="https://business.cornell.edu/centers/2025/12/23/why-fintechs-are-winning-in-nigeria/" rel="noopener">Cornell, 2025</a>), MTN is the largest in Rwanda, and in Tanzania M-Pesa, Mixx by Yas and Airtel Money hold about 89% of accounts (<a href="https://thecitizen.co.tz/tanzania/news/national/mobile-money-surge-fuels-cashless-growth-5578364" rel="noopener">TCRA data via The Citizen</a>). Each provider has its own API and onboarding, so outside Kenya we confirm the payment integration during discovery.</p>
<h3>AI agents on WhatsApp</h3>
<p>WhatsApp is where many East African customers expect to reach a business, so our agents use it as a channel. They answer common questions in English or Swahili, take orders or enquiries, log them in your systems and hand over to a person when needed. Read <a href="{{/blog/whatsapp-ai-chatbot-rules-and-costs-2026/}}">what WhatsApp chatbots are allowed to do and what they cost in 2026</a>.</p>
<h3>Local SEO in Nairobi and beyond</h3>
<p>We optimise your Google Business Profile, local citations and service-area pages so you show up when customers search for "near me" services in Nairobi, Mombasa, Kisumu, Kampala, Dar es Salaam or Kigali.</p>
<h3>Working with businesses across Nairobi</h3>
<p>We work remotely and meet clients at their offices, from Westlands, Kilimani and Upper Hill to the CBD, Industrial Area and Karen. Wondering about budget? Read <a href="{{/blog/website-cost-in-kenya/}}">how much a website costs in Kenya in 2026</a>, or see our <a href="{{/pricing/}}">published prices</a>.</p>
<h3>Business systems</h3>
<p>We build custom software for how East African businesses run: stock and order systems, SACCO and chama portals, school and clinic management tools, and field-sales apps.</p>
</div>
<div class="grid" style="align-content:start;gap:20px">
<div class="table-wrap"><table><thead><tr><th>Need</th><th>What we build</th></tr></thead><tbody>
<tr><td>Adopt AI</td><td>An assessment, then agents in your ERP, CRM and WhatsApp</td></tr>
<tr><td>Sell online</td><td>E-commerce with M-Pesa STK Push, delivery zones and WhatsApp order alerts</td></tr>
<tr><td>Get found</td><td>Google Business Profile, local SEO, Swahili/English pages</td></tr>
<tr><td>Serve customers faster</td><td>AI agents that answer on WhatsApp and hand over to your team</td></tr>
<tr><td>Run operations</td><td>Inventory, orders, bookings and invoicing</td></tr>
<tr><td>Grow a startup</td><td>MVPs, mobile apps and mobile money payment flows</td></tr>
</tbody></table></div>
<div class="plan"><h3>Paying us locally</h3><ul><li>Same published prices as all our clients</li><li>Pay in KES by bank transfer, at the day's exchange rate</li><li>Meetings at your office in Nairobi, or by video call</li></ul><div class="btn-row" style="margin-top:8px"><a class="btn" href="{{/contact/}}">Book a meeting</a><a class="btn ghost" href="https://wa.me/""" + SITE["whatsapp"] + """?text=Hi%20Sahara%20Nova%2C%20I%27d%20like%20to%20ask%20about%20a%20project">Chat on WhatsApp</a></div></div>
</div>
</div></div></section>"""

EAST_AFRICA_FAQ = [
 ("Do you build websites for businesses in Nairobi?", "Yes. We're a Nairobi-based agency and build websites, e-commerce stores, software and marketing campaigns for Kenyan businesses, with in-person meetings available."),
 ("Can you integrate M-Pesa into my website or app?", "Yes. We integrate M-Pesa through Safaricom's Daraja API, including STK Push checkout, Paybill and Till payments, B2C payouts and automatic reconciliation. Adding it to an existing site is quoted after a short discovery."),
 ("Do you work with businesses in Uganda, Tanzania and Rwanda?", "Yes. We work across East Africa, remotely by video call, and in person in Nairobi. Outside Kenya, we confirm the local mobile money integration during discovery."),
 ("Can I pay in Kenyan shillings?", "Yes. Our prices are published in USD and you can pay the equivalent in KES by bank transfer at the day's exchange rate."),
 ("Can you build a WhatsApp chatbot for my business?", "Yes, usually as part of an AI agent. It answers in English or Swahili, takes orders or enquiries, logs them in your CRM or ERP and hands over to your team when needed."),
]

WEB["updated"] = "2026-12-05"
SEO["updated"] = "2026-11-29"
AI["updated"] = "2026-12-14"
SOFT["updated"] = "2026-11-29"

ONE_AGENT_BODY = """<section class="band"><div class="wrap"><article class="prose">
""" + BYLINE.format(date="21 December 2026", mins=8) + """
<div class="callout"><p><strong>Short answer:</strong> one AI agent that works across your CRM, your ERP and WhatsApp is worth building when a single customer conversation or order needs information from more than one system, and the hand-off between systems is where work stalls today. If the whole job lives inside one platform, that platform&rsquo;s own AI is usually cheaper. Either way, the safe design is the same: give the agent narrow actions in each system, the minimum permissions, rules enforced in code rather than in the prompt, and a person approving anything that commits money or stock.</p></div>

<p>Most business processes don&rsquo;t stay inside one piece of software. A customer asks on WhatsApp whether something is in stock. The answer lives in the ERP. The lead belongs in the CRM. The approval sits with a manager who is out of the office. Every platform now sells its own AI, but each one mostly sees its own data. This guide covers when one agent across all of those systems is the right build, when it isn&rsquo;t, and how to design it so it can&rsquo;t do damage.</p>

<h2>Why the work falls between systems</h2>
<p>The slow part of most processes isn&rsquo;t inside any one system. It&rsquo;s the gap between them: someone reads a message in one place, looks something up in another and types the result into a third. That re-keying is where delays and mistakes come from, and it&rsquo;s exactly what a platform&rsquo;s built-in AI struggles to reach.</p>
<p>HubSpot is a good example. Its Agent Builder can reach tools outside HubSpot only through a fixed list of connectors, plus Zapier, and most ERPs aren&rsquo;t on that list. Our <a href="{{/blog/hubspot-agent-builder/}}">HubSpot Agent Builder guide</a> covers the detail. That&rsquo;s a sensible design for a CRM vendor, but it means the agent can&rsquo;t answer &ldquo;is it in stock?&rdquo; when the stock lives in Odoo or SAP.</p>

<h2>What it looks like in practice</h2>
<p>Three agents built by our team, each working across several systems:</p>
<ul>
<li><strong>Orders: inbox, Odoo and WhatsApp.</strong> An agent reads orders arriving in a shared inbox as email text, PDFs or spreadsheets, matches customers and products to Odoo, checks stock, creates a quotation and notifies the approver on WhatsApp. When stock is short it prepares a purchase request. <a href="{{/work/#odoo-order-to-cash-agent}}">Read the case study</a>.</li>
<li><strong>Bookings: three chat channels and a custom ERP.</strong> For a storage business in Nairobi, one agent answered customers on WhatsApp, Facebook Messenger and Instagram, checked unit availability and prices in the client&rsquo;s own ERP, booked site visits and units, and handed over to a person when someone wanted to bargain or asked for one. Before, enquiries that came in after hours or at the weekend waited until Monday. With the agent, customers could check availability and book at the weekend.</li>
<li><strong>Lending: credit system, SMS, WhatsApp and CRM.</strong> A top-up agent found customers repaying well in a lender&rsquo;s credit system, offered them a top-up by SMS, qualified them on WhatsApp and logged complete applications in the CRM for a credit analyst to decide. It took in <strong>KES 5.4M in applications in its first week</strong>. <a href="{{/work/#loan-top-up-agent}}">Read the case study</a>.</li>
</ul>
<p>In each case the value came from joining the systems up, not from the chat itself. The customer talks in one place, and the agent does the looking-up and the paperwork across the rest.</p>

<h2>When one agent across systems is worth it</h2>
<ul>
<li><strong>One conversation needs two or more systems.</strong> &ldquo;Price, stock and delivery date&rdquo; usually means the ERP; &ldquo;who is this customer and what did we promise them&rdquo; means the CRM.</li>
<li><strong>The hand-off is the bottleneck.</strong> Orders wait for someone to re-key them, or leads wait for someone to check availability before replying.</li>
<li><strong>Your customers already use one channel.</strong> In Kenya and much of East Africa that is often WhatsApp. One agent on that channel, connected to the back office, saves customers from being passed around.</li>
<li><strong>Volume is steady.</strong> Enough orders, enquiries or applications every week to repay the build. Our <a href="{{/blog/which-processes-to-automate-with-ai/}}">process audit guide</a> shows how to check.</li>
</ul>

<h2>When it isn&rsquo;t</h2>
<ul>
<li><strong>The whole job lives in one platform.</strong> If everything the agent needs is in HubSpot, use HubSpot&rsquo;s own agents first. Our comparison of <a href="{{/blog/hubspot-breeze-vs-custom-ai-agent/}}">HubSpot&rsquo;s agents and a custom agent</a> helps you decide.</li>
<li><strong>A system has no API you can use.</strong> On Odoo Online, for example, external API access needs the Custom plan. Check access for every system before planning anything.</li>
<li><strong>The data disagrees with itself.</strong> If there are three price lists, or stock that is counted once a week, an agent connected to them will answer quickly and wrongly. Fix the source data first.</li>
<li><strong>The process isn&rsquo;t agreed.</strong> If two staff members handle the same order differently, the agent has no single correct way to follow.</li>
</ul>

<h2>How to design it so it can&rsquo;t do damage</h2>
<p>An agent with access to several systems can do more harm than one with access to a single system, so the design matters more than the model. OWASP&rsquo;s Top 10 for LLM applications (2026 edition) lists &ldquo;excessive agency&rdquo; as the third most critical risk, and traces it to three causes: too many functions, too many permissions and too much autonomy. Its recommended controls map directly onto a multi-system agent:</p>
<ol>
<li><strong>Narrow actions, not open access.</strong> Give the agent specific actions such as &ldquo;check stock for a product&rdquo; or &ldquo;create a draft quotation&rdquo;, each with strict inputs. Don&rsquo;t give it a general database or API connection.</li>
<li><strong>Minimum permissions in each system.</strong> Give the agent its own account in each system, with read-only access wherever it only needs to look things up. A booking agent needs to read prices; it doesn&rsquo;t need to edit them.</li>
<li><strong>Rules in code, not in the prompt.</strong> Discount limits, credit checks and who may approve what should be enforced by the system the agent calls, not by asking the AI to behave. A prompt is guidance; code is a rule.</li>
<li><strong>A person approves anything that commits the business.</strong> In the agents above, the agent drafts and a person commits: a quotation waits for approval, and a credit analyst makes every lending decision. Low-risk, reversible steps such as answering a stock question can run on their own.</li>
<li><strong>A clear handover.</strong> Decide in advance which topics go to a person, such as negotiation, complaints or anything the agent can&rsquo;t match confidently, and pass the full conversation along so the customer doesn&rsquo;t repeat themselves.</li>
<li><strong>Log every action.</strong> Record what the agent read and wrote in each system, so you can trace any mistake and improve the agent.</li>
</ol>
<p>One more rule for WhatsApp: Meta&rsquo;s policies and pricing decide what the agent may send and when. Read our <a href="{{/blog/whatsapp-ai-chatbot-rules-and-costs-2026/}}">guide to WhatsApp chatbot rules and costs</a> before designing around that channel.</p>

<h2>What you need before you start</h2>
<ul>
<li>A list of every system the process touches, and who owns each one.</li>
<li>API access, or an export or import route, for each system. Where a system can only take a file, an end-of-day import can still work for the parts that don&rsquo;t need to happen in real time.</li>
<li>One agreed version of the process, including who approves what.</li>
<li>One source of truth for prices, stock and customers.</li>
</ul>
<p>Our <a href="{{/services/ai-automation/}}">Custom AI Agent</a> starts with a paid discovery week that works through exactly this list, then a fixed quote for the build. Prices are on our <a href="{{/pricing/}}">pricing page</a>, and our guide to <a href="{{/blog/ai-automation-cost-kenya/}}">AI automation costs</a> explains the running costs.</p>
<p class="meta">Sources: OWASP Top 10 for LLM Applications 2026, &ldquo;LLM03:2026 Excessive Agency&rdquo; (genai.owasp.org, checked 21 December 2026); Cloud Security Alliance, &ldquo;The OWASP Top 10 for LLM Applications (2026): What Changed&rdquo; (21 October 2026). HubSpot connector and Odoo API details as sourced in our linked guides. Case details are from projects built by our team.</p>
</article></div></section>
"""

SALES_AGENTS_BODY = """<section class="band"><div class="wrap"><article class="prose">
""" + BYLINE.format(date="21 December 2026", mins=7) + """
<div class="callout"><p><strong>Short answer:</strong> we run our own sales on two AI agents. One researches and scores prospects, drafts a first email and files the lead in Odoo; a person approves every email before it goes. The other, Nia, answers visitors on our website and files real enquiries into Odoo for James. The biggest lesson so far: fully automatic sending made our emails land in recipients&rsquo; Promotions tab, so sending stays manual. The AI does the research and the drafting; a person owns every first contact.</p></div>

<p>Sahara Nova is founder-led, which means every hour spent researching prospects or screening enquiries is an hour taken from client work. So we built agents for our own sales, on the same principles we use for clients. This is how they work, what went wrong and what we deliberately kept human.</p>

<h2>Agent one: the prospecting agent</h2>
<p>The prospecting agent finds small and mid-sized businesses in Kenya that might need AI automation, and does the slow part of outreach:</p>
<ol>
<li><strong>Research.</strong> It looks up each company and gathers what it does and how it sells.</li>
<li><strong>Scoring with fixed rules.</strong> It scores how well each company fits using rules we wrote, not the AI&rsquo;s own judgement. Fixed rules give the same answer every time and we can see why a company scored the way it did. The AI collects the facts; the rules decide.</li>
<li><strong>A first draft.</strong> It drafts a first email for each good fit.</li>
<li><strong>Odoo.</strong> It files the lead in our Odoo CRM, so nothing lives only in a spreadsheet or someone&rsquo;s head.</li>
</ol>
<p>Then a person reads every draft, edits or rejects it, and approves what goes out. We&rsquo;re on the tenth version of this agent, and most of the changes have been to the research and scoring, not to the writing.</p>

<h2>What went wrong: automatic sending</h2>
<p>Our first design sent approved emails automatically. They landed in recipients&rsquo; Promotions tab, where a first contact is easy to miss. So we switched automatic sending off. Approved emails now go out by hand from a normal mailbox, and the lead is tagged &ldquo;Outreach sent&rdquo; in Odoo.</p>
<p>That costs a few minutes a day, but it is the right trade for a small volume of carefully chosen first contacts. If you plan to send at volume, know the rules first. Gmail requires every sender to authenticate their email with SPF or DKIM, and marketing messages must offer one-click unsubscribe with a visible unsubscribe link. Bulk senders, from 5,000 messages a day to personal Gmail accounts, face stricter checks. An agent that sends a lot of near-identical email is exactly what those filters look for.</p>

<h2>Agent two: Nia, on our website</h2>
<p>The chat in the corner of our site is Nia. She works like this:</p>
<ol>
<li><strong>Spam screening first.</strong> Each chat is checked for spam and vendor pitches before the AI model sees it, so junk never reaches the model or costs anything to answer.</li>
<li><strong>Answers from our own information.</strong> Nia answers questions about our services, published prices and work.</li>
<li><strong>Real enquiries go to a person.</strong> A genuine enquiry becomes a lead in Odoo, with a to-do for James and an email alert.</li>
</ol>
<p>Nia doesn&rsquo;t negotiate, promise delivery dates or quote beyond our published prices. Those conversations belong to James.</p>

<h2>What we kept human, and why</h2>
<ul>
<li><strong>Every first email.</strong> A wrong or careless first contact costs more than the minutes saved by sending automatically.</li>
<li><strong>Every real enquiry.</strong> The agent qualifies and files; a person replies and sells.</li>
<li><strong>The rules.</strong> Who counts as a good fit is our decision, written down, not something the model works out each time.</li>
</ul>
<p>This is the same pattern we use in client work: the agent does the reading, looking-up and drafting, and a person makes the decisions that commit the business. Our guide to <a href="{{/blog/one-ai-agent-across-crm-erp-whatsapp/}}">one agent across your CRM, ERP and WhatsApp</a> covers that design in more detail.</p>

<h2>Results so far</h2>
<p>It&rsquo;s early, and we won&rsquo;t publish numbers until there are enough to mean something. What we can say: approved outreach emails have already turned into sales calls, and every lead, from outreach or the website, now sits in one CRM with a clear next step.</p>

<h2>If you&rsquo;re in Kenya: the data protection rules</h2>
<p>Outreach and lead capture use personal data, such as a named contact&rsquo;s email address, so Kenya&rsquo;s Data Protection Act 2019 applies. Section 37 restricts using personal data for commercial purposes without the person&rsquo;s express consent or another legal basis under written law. The Data Protection (General) Regulations 2021 add duties for direct marketing, including a simple way to opt out (regulations 14 to 18). In practice that means:</p>
<ul>
<li>Say who you are in every message.</li>
<li>Give an easy way to opt out, and honour it.</li>
<li>Keep a do-not-contact list so an agent never re-adds someone who said no.</li>
<li>Collect only what you need about each prospect.</li>
</ul>
<p>How these rules apply to business-to-business outreach depends on your situation. Confirm your obligations with your own legal or compliance adviser before an agent contacts anyone on your behalf.</p>

<h2>Want agents like these for your sales?</h2>
<p>We build prospecting, lead-intake and CRM agents that work in the systems you already use, with a person approving every message that matters. See our <a href="{{/services/ai-automation/}}">AI and automation services</a>, our <a href="{{/work/#our-own-sales-agents}}">own sales setup as a case study</a>, or <a href="{{/contact/}}">tell us how your sales work today</a>.</p>
<p class="meta">Sources: Google, &ldquo;Email sender guidelines&rdquo; and &ldquo;Email sender guidelines FAQ&rdquo; (support.google.com, checked 21 December 2026); Data Protection Act 2019, section 37 (Kenya Law); Data Protection (General) Regulations 2021, Part III; Oraro &amp; Company, &ldquo;Beyond the Text of the Law: Adopting Best Practices for Direct Marketing in Kenya&rdquo;. Details of our agents are from our own setup.</p>
</article></div></section>
"""

PAGES = [
 dict(path="", updated="2026-12-14", title="Sahara Nova | AI Strategy & AI Agents in Kenya & East Africa",
         description="AI strategy and AI agents for businesses in Kenya, East Africa and beyond: find where AI pays off, then agents inside your ERP, CRM and WhatsApp.",
      h1="AI that works inside your business, from strategy to agents in production", hero=HOME_HERO, body=HOME_BODY, faq=HOME_FAQ,
      faq_title="Questions about working with us"),
 dict(path="services/", updated="2026-12-14", title="AI, Software, Web & SEO Services for Businesses | Sahara Nova",
      description="AI strategy and AI agents first, plus custom software, web design and SEO for businesses in Kenya, East Africa and worldwide, from one team in Nairobi.",
      eyebrow="Services", h1="AI strategy and agents, with the software, web and SEO around them",
      lede="We're AI specialists first. One founder-led team in Nairobi, which also builds the software, websites and search visibility your AI work depends on.",
      crumbs=[("/services/", "Services")], body=SERVICES_BODY),
 WEB, SOFT, SEO, AI,
 dict(path="why-kenya/", updated="2026-12-14", title="Hire Developers in Kenya: Costs, Time Zones and Vetting",
      description="Why teams hire developers in Kenya: 6–8 hours of overlap with Europe, English-first communication, lower rates, and a checklist for vetting an agency.",
      eyebrow="Why Kenya", h1="Why hire a development team in Kenya?",
      lede="Time zone overlap with Europe, English as a working language, and rates well below onshore agencies. Here is what working with developers in Nairobi looks like in practice.",
      crumbs=[("/why-kenya/", "Why Kenya")], body=WHY_KENYA_BODY,
      faq=[("Is it safe to outsource development to Kenya?", "Yes, if you choose your partner carefully. Kenya's legal system is based on English common law, its Data Protection Act 2019 follows GDPR principles, and contracts can assign full IP ownership to you."),
           ("What time zone is Kenya in?", "Kenya uses East Africa Time (EAT), UTC+3, all year round with no daylight saving. That is 2–3 hours ahead of the UK and 1–2 hours ahead of central Europe."),
           ("How much do Kenyan developers cost?", "Agency rates in Kenya typically range from under $25 to $99 per hour, depending on seniority and agency size.")]),
 dict(path="work/", updated="2026-12-14", title="AI Agent Case Studies: Odoo, HubSpot & Lending | Sahara Nova",
      description="AI agents we've built: loan top-up intake, email-to-Odoo orders, a HubSpot CRM agent, support agents, and the agents that run our own sales.",
      eyebrow="Our work", h1="AI agents we've built",
      lede="Real agents running inside real businesses: taking in loan applications, processing orders in an ERP, working a CRM pipeline and talking to customers. The client agents were built by our founder, James, in a previous role, with client names withheld. The last case is our own sales setup.",
      crumbs=[("/work/", "Work")], body=WORK_BODY, cases=True),
 dict(path="east-africa/", updated="2026-12-14", title="Web Design & Software Company in Nairobi, Kenya | Sahara Nova",
      description="Nairobi team for AI agents, web design, software and SEO across Kenya and East Africa: mobile money integration, WhatsApp agents, fast mobile sites.",
      eyebrow="Kenya &amp; East Africa", h1="AI, web design and software for businesses in Kenya and East Africa",
      lede="A Nairobi team working across Kenya, Uganda, Tanzania and Rwanda: AI agents on the channels your customers use, mobile-money-ready apps, fast websites and local SEO.",
      crumbs=[("/east-africa/", "Kenya & East Africa")], body=EAST_AFRICA_BODY, faq=EAST_AFRICA_FAQ,
      area=["Kenya", "Uganda", "Tanzania", "Rwanda"]),
 dict(path="pricing/", updated="2026-12-14", title="AI Automation, Website & Software Pricing | Sahara Nova",
      description="Three AI offers: AI Kickstart, Custom AI Agent and AI Care Plan, plus software, website and SEO prices. Projects from $1,200, with a fixed quote after a call.",
      eyebrow="Pricing", h1="Simple pricing: assess, build, run",
      lede="Three offers that follow how AI work actually happens. See what each one includes, then open the starting price when you're ready.",
      crumbs=[("/pricing/", "Pricing")], body=PRICING_BODY, faq=PRICING_FAQ),
 dict(path="about/", updated="2026-12-14", title="About Sahara Nova | AI Adoption Partner in Nairobi, Kenya",
      description="Sahara Nova is a founder-led AI adoption partner in Nairobi, Kenya, for businesses across East Africa and beyond: AI strategy, agents, software, web and SEO.",
      eyebrow="About", h1="Founder-led, from AI strategy to agents in production",
      lede="Founder-led. James leads every project and specialists join for design, engineering and SEO. We work with businesses across East Africa and beyond.",
      crumbs=[("/about/", "About")], body=ABOUT_BODY),
 dict(path="contact/", updated="2026-12-05", title="Contact Sahara Nova | Book an AI Automation Call, Nairobi",
      description="Tell us about your website, software, SEO or automation project. We reply the same working day and send a fixed quote within two working days of our call.",
      eyebrow="Contact", h1="Tell us about your project",
      lede="A few details are enough to start. We reply the same working day, or the next one if you write after 16:00 EAT or at the weekend.",
      crumbs=[("/contact/", "Contact")], body=CONTACT_INTRO + CONTACT_BODY, no_cta=True),
 dict(path="blog/", title="Web, SEO & AI Guides for Small Businesses | Sahara Nova",
      description="Practical guides on websites, SEO, software and AI automation for small business owners, from the Sahara Nova team in Nairobi.",
      eyebrow="Blog", h1="Guides for small business owners",
      lede="Practical, jargon-free advice on websites, SEO, software and automation.",
      crumbs=[("/blog/", "Blog")], body=BLOG_BODY),
 dict(path="blog/outsourcing-web-development-to-kenya/",
      title="Cost of Outsourcing Web Development to Kenya (2026 Guide)",
      description="What it costs to outsource web development to Kenya in 2026: hourly rates by region, time zone overlap, how Kenya compares and how to vet an agency.",
      eyebrow="Guide", h1="What it costs to outsource web development to Kenya in 2026, and how to do it well",
      lede="Rates, time zone overlap, how Kenya compares with other outsourcing regions, and a vetting checklist.",
      crumbs=[("/blog/", "Blog"), ("/blog/outsourcing-web-development-to-kenya/", "Outsourcing to Kenya")],
      article={"date": "2026-09-23", "modified": "2026-10-28"}, body=ARTICLE_BODY),
 dict(path="blog/whatsapp-ai-chatbot-rules-and-costs-2026/",
      title="WhatsApp Chatbot Cost in Kenya (2026): Meta Rates and Rules",
      description="What a WhatsApp chatbot costs in Kenya and East Africa in 2026: Meta's rates in USD and KES, worked monthly examples, and the rules your bot must follow.",
      eyebrow="Guide", h1="WhatsApp chatbot costs in Kenya and East Africa (2026): rates, examples and rules",
      lede="What a WhatsApp chatbot costs your business in Kenya and East Africa since Meta's October 2026 pricing change, in dollars and shillings, and the rules it has to follow.",
      crumbs=[("/blog/", "Blog"), ("/blog/whatsapp-ai-chatbot-rules-and-costs-2026/", "WhatsApp AI chatbots 2026")],
      article={"date": "2026-11-03", "modified": "2026-12-14"}, body=WHATSAPP_BOTS_BODY,
      faq=[("Are AI chatbots banned on WhatsApp?", "General-purpose AI assistants, where the AI itself is the product, have been barred from the WhatsApp Business Platform since 15 January 2026. Business chatbots that support your own products and customers, such as order, booking, support and lead-qualification bots, are still allowed."),
           ("How much does a WhatsApp chatbot cost in Kenya?", "In Meta fees, each number gets 1,000 free service replies a month. After that, each reply costs $0.0040 (about KES 0.52) for customers in Kenya, Uganda, Tanzania, Rwanda or Ethiopia, and each marketing message costs $0.0225 (about KES 2.93). A support bot sending 3,000 replies and 500 order updates a month pays about KES 1,300 a month to Meta. Add your provider's fees and the AI model's usage cost. Building the bot is a separate, one-off cost."),
           ("What affects how much a WhatsApp chatbot costs?", "Four things: your customers' country, because Meta prices by the recipient's country code; the message category, with marketing templates the most expensive; your volume, since each number gets 1,000 free service replies a month and utility rates fall at higher volume tiers; and costs outside Meta, namely your provider's fees and the AI model that writes the replies."),
           ("Do AI replies, images or videos cost more on WhatsApp?", "Not in Meta's fees. Meta's rate card prices each delivered message by category and country, whether it's text, an image or a document, and it doesn't charge differently for AI-written replies. The AI model itself is a separate cost from your AI provider, billed by usage."),
           ("How much does a custom WhatsApp sales bot cost to build?", "With us, a custom AI agent that acts in your CRM, ERP or booking system, with the WhatsApp assistant included, starts from $3,500. Running costs (Meta's message fees, the AI model and any automation plan) are passed through at cost, and our AI Care Plan, from $250 a month, covers monitoring and updates. See our <a href=\"{{/pricing/}}\">pricing</a>."),
           ("Can I use the free WhatsApp Business app for an AI chatbot?", "No. The Business app is for manual replies with simple automations. An AI chatbot needs the WhatsApp Business Platform (API), through Meta's Cloud API or a Business Solution Provider.")]),
 dict(path="blog/automate-email-orders-into-odoo-with-ai/",
      title="Automate Email Orders in Odoo With AI: A Practical Guide",
      description="Turn emailed orders, PDFs and spreadsheets into Odoo quotations automatically, with stock checks, human approval and no re-keying. The setup that works.",
      eyebrow="Guide", h1="How to automate email orders into Odoo with AI",
      lede="What Odoo handles on its own, the flow we use for an order agent, and the design decisions that keep bad orders out of your system.",
      crumbs=[("/blog/", "Blog"), ("/blog/automate-email-orders-into-odoo-with-ai/", "Email orders into Odoo")],
      article={"date": "2026-10-30", "modified": "2026-12-05"}, body=ODOO_ORDERS_BODY,
      faq=[("Can Odoo create sales orders from emails automatically?", "An email alias can turn an incoming email into a record, but it won't read the order lines and build a quotation. For that you need a third-party app or a custom AI agent connected to Odoo's API."),
           ("Should an AI agent confirm orders in Odoo on its own?", "Not at first. Have the agent create quotations and a person approve them. Confirming starts your delivery and invoicing workflow, so widen the agent's autonomy only when approvers rarely need to edit its quotations."),
           ("Which Odoo plan do I need to connect an AI agent?", "On Odoo Online, external API access requires the Custom plan; it isn't available on One App Free or Standard. Odoo.sh and on-premise installations can use the API. New integrations should use the JSON-2 API.")]),
 dict(path="blog/one-ai-agent-across-crm-erp-whatsapp/",
      title="One AI Agent Across Your CRM, ERP and WhatsApp: When It Pays",
      description="When one AI agent working across your CRM, ERP and WhatsApp beats each platform's own AI, when it doesn't, and how to design it safely with approvals.",
      eyebrow="Guide", h1="One AI agent across your CRM, ERP and WhatsApp: when it's worth it",
      lede="Most work falls between systems, not inside them. When one agent that joins them up is the right build, when it isn't, and the design rules that keep it safe.",
      crumbs=[("/blog/", "Blog"), ("/blog/one-ai-agent-across-crm-erp-whatsapp/", "One agent across systems")],
      article={"date": "2026-12-21", "modified": "2026-12-21"}, body=ONE_AGENT_BODY,
      faq=[("Can one AI agent work across my CRM, ERP and WhatsApp?", "Yes, if each system offers an API or an import route. The agent talks to customers on one channel, such as WhatsApp, and looks things up or creates records in the CRM and ERP through narrow, specific actions, with a person approving anything that commits money or stock."),
           ("Is a custom agent better than my CRM's built-in AI?", "Only when the work needs systems the built-in AI can't reach. If everything the agent needs lives in one platform, that platform's own AI is usually cheaper and simpler. A custom agent earns its cost when one conversation or order needs data from several systems."),
           ("How do you stop an AI agent doing damage in business systems?", "Give it only the actions it needs, its own account with minimum permissions in each system, rules enforced in code rather than in the prompt, a person approving high-impact steps, and a log of every action. These follow OWASP's guidance on excessive agency.")]),
 dict(path="blog/how-we-built-our-ai-sales-agents/",
      title="How We Built Our Own AI Sales Agents, and What We Kept Human",
      description="Our prospecting agent and website agent Nia: research, fixed-rule scoring, Odoo CRM, a person approving every email, and the automatic-sending mistake we fixed.",
      eyebrow="Guide", h1="How we built our own AI sales agents, and what we kept human",
      lede="Two agents run our own sales: one finds and researches prospects, the other answers website visitors. Here's how they work, what went wrong and what stays with a person.",
      crumbs=[("/blog/", "Blog"), ("/blog/how-we-built-our-ai-sales-agents/", "Our AI sales agents")],
      article={"date": "2026-12-21", "modified": "2026-12-21"}, body=SALES_AGENTS_BODY,
      faq=[("Should an AI agent send sales emails automatically?", "For first contacts, we don't. Our automatically sent emails landed in recipients' Promotions tab, so a person now approves and sends each one. The agent does the research and drafting, which is where most of the time goes."),
           ("How does an AI prospecting agent decide which leads are a good fit?", "Ours scores fit with fixed rules we wrote, using facts the AI gathers. Fixed rules give consistent, explainable scores, rather than leaving the judgement to the model each time."),
           ("Does Kenya's Data Protection Act apply to AI sales outreach?", "It can. Section 37 of the Data Protection Act 2019 restricts commercial use of personal data without express consent or another basis in written law, and the 2021 General Regulations require a simple opt-out for direct marketing. Confirm how this applies to your outreach with your own legal adviser.")]),
 dict(path="blog/ai-automation-cost-kenya/",
      title="AI Automation for Businesses in Kenya: Costs & How to Choose",
      description="What AI automation costs for Kenyan businesses in 2026: build prices, running costs and maintenance, plus seven questions to ask before choosing a provider.",
      eyebrow="Guide", h1="AI automation for businesses in Kenya: what it costs and how to choose",
      lede="The three layers of cost, what moves each one up, the Kenya-specific checks, and the questions that separate a serious provider from a demo.",
      crumbs=[("/blog/", "Blog"), ("/blog/ai-automation-cost-kenya/", "AI automation cost in Kenya")],
      article={"date": "2026-11-16", "modified": "2026-12-14"}, body=AI_COST_KENYA_BODY,
      faq=[("How much does AI automation cost in Kenya?", "As a benchmark from Sahara Nova&rsquo;s published prices: an AI Kickstart from $1,200 (audit, roadmap and one or two workflows automated), and a custom AI agent that acts in your ERP, CRM or WhatsApp from $3,500, which starts with an $800 discovery week credited to the build. Running costs such as AI model usage and WhatsApp fees are billed at cost, and maintenance starts at $250 a month. Other agencies price differently."),
           ("Can I pay for AI automation in Kenyan shillings?", "Our prices are set in USD, and Kenyan businesses can pay the equivalent in KES by bank transfer."),
           ("Do I need AI, or is normal automation enough?", "If the inputs are structured, such as form fields or payment statuses, a rule-based workflow in Make, Zapier or n8n is usually cheaper and more predictable. Use AI where a person currently has to read free text, such as emails, documents or chat messages, or where multi-step work spans several systems."),
           ("What results have AI agents produced for Kenyan businesses?", "Two confirmed results from our own projects: a loan top-up agent for a digital lender took in KES 5.4M in applications in its first week, and a CRM sales agent cut average reply time to new leads from about five days to instant.")]),
 dict(path="blog/hubspot-agent-builder/",
      title="HubSpot Agent Builder: Steps, Credit Costs and Limits (2026)",
      description="How to build an agent in HubSpot Agent Builder, which editions include it, what it costs in credits, and when a custom AI agent is the better build.",
      eyebrow="Guide", h1="HubSpot Agent Builder: how it works, what it costs and its limits",
      lede="The honest limits of building agents inside HubSpot: what the connectors cover, what agents cost to run, and the point where a custom agent makes more sense.",
      crumbs=[("/blog/", "Blog"), ("/blog/hubspot-agent-builder/", "HubSpot Agent Builder")],
      article={"date": "2026-11-16", "modified": "2026-11-29"}, body=AGENT_BUILDER_BODY,
      faq=[("Is HubSpot Agent Builder free to use?", "It's included with Starter, Professional and Enterprise editions of the main Hubs rather than sold separately, but agents consume HubSpot Credits when they run, priced at $10 per 1,000. Each edition includes a monthly allowance: 500 credits on Starter, 3,000 on Professional and 5,000 on Enterprise. HubSpot says testing an agent doesn't use credits. Checked 29 November 2026."),
           ("How do I create an agent in HubSpot Agent Builder?", "Go to Agents, then Agent Hub, and choose Create, then Agents (or ask Breeze Assistant to draft one). Write the instructions, add actions and knowledge, define inputs, test without using credits, then publish and run it from a workflow, an automation or a CRM record card. You need Super Admin or Agent Builder permission."),
           ("Can an Agent Builder agent connect to my ERP or database?", "Only through HubSpot&rsquo;s supported connectors, such as Gmail, Google Calendar, Slack, Notion, Asana, Gong and Xero, or through Zapier. Most ERPs, including Odoo, credit systems and in-house databases are not on the list and need a Zapier workaround or a custom integration."),
           ("Is Agent Builder the same as Breeze?", "No. Breeze is HubSpot&rsquo;s umbrella brand for its AI. Agent Hub is where pre-built and custom agents are managed, and Agent Builder is the no-code tool inside it for creating your own agents."),
           ("When should I build a custom AI agent instead of using Agent Builder?", "When the process depends on systems outside HubSpot&rsquo;s connector list, needs strictly enforced steps and approvals, or must span several business systems in one conversation. A custom agent can still write its results back into HubSpot, so the two work together.")]),
 dict(path="blog/hubspot-breeze-vs-custom-ai-agent/",
      title="HubSpot Breeze vs Custom AI Agent: Costs and Fit (2026)",
      description="HubSpot's customer agent costs $0.50 per resolved chat. See when Breeze agents are enough, when a custom AI agent pays off, and how to compare costs.",
      eyebrow="Guide", h1="HubSpot's AI agents vs a custom AI agent: which do you need?",
      lede="An honest comparison of what HubSpot's built-in agents do and cost today, and the specific cases where a custom agent is worth building.",
      crumbs=[("/blog/", "Blog"), ("/blog/hubspot-breeze-vs-custom-ai-agent/", "HubSpot vs custom agent")],
      article={"date": "2026-10-28", "modified": "2026-12-05"}, body=BREEZE_VS_CUSTOM_BODY,
      faq=[("How much does HubSpot's customer agent cost?", "It runs on HubSpot Credits: 50 credits ($0.50) per resolved text conversation and 50 credits per minute of voice (beta), on top of a Professional or Enterprise subscription. Each edition includes a monthly credit allowance. Prices checked 28 October 2026."),
           ("Can HubSpot's AI agents connect to other systems?", "Yes, through a list of supported connectors such as Gmail, Slack, Notion, Asana, Gong and Xero, and through Zapier. Systems outside that list, such as many ERPs or in-house databases, usually need Zapier or a custom integration."),
           ("When should I build a custom AI agent instead of using HubSpot's?", "When the process depends on systems HubSpot can't reach directly, needs strictly enforced steps and approvals, or spans several business systems in one conversation. Compare build and running costs with your credit spend at real volumes.")]),
 dict(path="blog/which-processes-to-automate-with-ai/",
      title="Which Processes to Automate With AI: A 5-Step Audit",
      description="Find the processes worth automating: map the work, score each task, then pick a rule, an AI step or an agent. Includes AI process discovery tools.",
      eyebrow="Guide", h1="Which processes should you automate with AI? A practical audit",
      lede="Most AI projects that disappoint started with the tool instead of the process. Here's how to choose what to automate, and how, before you spend anything.",
      crumbs=[("/blog/", "Blog"), ("/blog/which-processes-to-automate-with-ai/", "What to automate with AI")],
      article={"date": "2026-10-27", "modified": "2026-12-14"}, body=AI_AUDIT_BODY,
      faq=[("Which business processes are best to automate with AI?", "Frequent, digital processes with stable steps, connectable systems and mistakes that are easy to catch. Use AI specifically where a person currently has to read free text, such as emails, documents or chat messages."),
           ("Do I need AI, or is normal automation enough?", "If the inputs are already structured, such as form fields or payment statuses, a rule-based workflow in Make, Zapier, n8n or your CRM is usually cheaper and more predictable. Add AI only for unstructured inputs or conversations."),
           ("When should a business not automate a process?", "When the process isn't agreed or keeps changing, happens rarely, has costly mistakes no one reviews, runs on tools without an API, or has no measurable benefit.")]),
 dict(path="blog/ai-agents-for-lenders-kenya/",
      title="AI Agents for Lenders & SACCOs in Kenya: KES 5.4M Case",
      description="A WhatsApp AI agent took in KES 5.4M in loan top-up applications in its first week. The flow, where analysts decide, and Kenya's compliance rules.",
      eyebrow="Guide", h1="AI agents for digital lenders and SACCOs in Kenya",
      lede="How a top-up agent finds good borrowers, qualifies them on WhatsApp and hands complete applications to your credit team.",
      crumbs=[("/blog/", "Blog"), ("/blog/ai-agents-for-lenders-kenya/", "AI agents for lenders")],
      article={"date": "2026-10-27", "modified": "2026-11-29"}, body=LENDER_AGENTS_BODY,
      faq=[("Can an AI agent approve loans?", "It shouldn't. In the agents we build, the AI finds eligible customers, makes the offer and collects a complete application, and a credit analyst makes every lending decision."),
           ("Can lenders use WhatsApp for loan applications?", "Check first. Meta's WhatsApp Business Policy prohibits promoting payday loans, paycheck advances, peer-to-peer lending and debt collection on WhatsApp, regardless of licences. If your product could fall into those categories, use your app, USSD or a web form for the conversation instead."),
           ("Can a repayment reminder include an M-Pesa prompt?", "It's not practical. An STK Push prompt only stays open briefly, from about 30 seconds to three minutes, so a prompt sent with a reminder usually times out unseen. Send the reminder with Paybill details, and trigger the prompt only when the customer asks to pay.")]),
 dict(path="blog/website-cost-in-kenya/",
      title="How Much Does a Website Cost in Kenya? (2026 Prices in KES)",
      description="Website prices in Kenya for 2026: DIY, freelancer template sites, custom business sites, online shops and web apps in KES, plus the yearly costs after launch.",
      eyebrow="Guide", h1="How much does a website cost in Kenya in 2026?",
      lede="What you get at each price level, what you'll pay every year after launch, and how to choose.",
      crumbs=[("/blog/", "Blog"), ("/blog/website-cost-in-kenya/", "Website cost in Kenya")],
      article={"date": "2026-10-22", "modified": "2026-10-28"}, body=WEBSITE_COST_KENYA_BODY,
      faq=[("How much does a basic website cost in Kenya?", "A five-page site from a freelance web designer typically costs KES 15,000–80,000, plus around KES 2,100 a year for a .co.ke domain and basic hosting."),
           ("How much does a custom business website cost in Kenya?", "Prices vary widely between agencies. Sahara Nova's Website Launch package, a custom-designed site with SEO built in, starts at $1,500 (about KES 195,000), payable in KES."),
           ("How much is a .co.ke domain per year?", "Around KES 1,200 a year from most Kenyan registrars. Make sure it is registered in your business's name.")]),
 dict(path="blog/mpesa-stk-push-integration-guide/",
      title="M-Pesa STK Push Integration Guide: Node.js and Python Code",
      description="Add M-Pesa STK Push with the Daraja API: full Node.js and Python code, callback handling, status queries, every result code explained and go-live steps.",
      eyebrow="Guide", h1="M-Pesa STK Push integration: a step-by-step guide",
      lede="How Lipa na M-Pesa Online works through the Daraja API, what you need first, and how to avoid the mistakes behind most failed integrations.",
      crumbs=[("/blog/", "Blog"), ("/blog/mpesa-stk-push-integration-guide/", "M-Pesa STK Push guide")],
      article={"date": "2026-10-22", "modified": "2026-12-05"}, body=MPESA_GUIDE_BODY,
      faq=[("What is M-Pesa STK Push?", "STK Push, also called Lipa na M-Pesa Online or M-Pesa Express, sends a payment prompt straight to the customer's phone. They enter their M-Pesa PIN to pay, with no need to type a Paybill or account number."),
           ("Do I need a Paybill or Till number for STK Push?", "You can build and test in the Daraja sandbox without one, but you need a Paybill or Till registered to your business to go live."),
           ("How long does an M-Pesa STK Push prompt last?", "Not long. Reports range from about 30 seconds to three minutes, depending on the phone and network. Only send the prompt when the customer is at checkout and ready to pay, and give them a button to resend it if it times out."),
           ("What does M-Pesa ResultCode 1037 mean?", "1037 means \"DS timeout, user cannot be reached\": the prompt was sent but the phone didn't respond in time. It doesn't always mean the payment failed, because some payments complete minutes later. Keep the order pending and confirm with the STK Push query before telling the customer anything."),
           ("Why is my Daraja callback URL not working?", "Check that it's a public HTTPS URL (not localhost), that the path matches exactly, and that it doesn't contain words Safaricom's documentation says to avoid, such as M-PESA, Safaricom, exec, cmd, SQL or query.")]),
 dict(path="privacy/", title="Privacy Policy | Sahara Nova",
      description="How Sahara Nova collects, uses and protects personal data submitted through this website.",
      eyebrow="Legal", h1="Privacy policy", lede="Short, plain English, and no advertising cookies.",
      crumbs=[("/privacy/", "Privacy")], body=PRIVACY_BODY),
 dict(path="thanks/", title="Thank you | Sahara Nova", description="Thanks for your enquiry. Sahara Nova replies the same working day.",
      eyebrow="Message received", h1="Thanks, your brief is in", noindex=True, no_cta=True,
      lede="We reply the same working day to book a 30-minute call (the next working day if you wrote after 16:00 EAT or at the weekend). In the meantime, you might like our guide to outsourcing to Kenya.",
      body='<section class="band"><div class="wrap"><div class="btn-row" style="margin:0"><a class="btn" href="{{/blog/outsourcing-web-development-to-kenya/}}">Read the guide</a><a class="btn ghost" href="{{/}}">Back to the homepage</a></div></div></section>'),
 dict(path="404.html", title="Page not found | Sahara Nova", description="This page could not be found. Browse Sahara Nova's web, software, SEO and automation services.",
      eyebrow="404", h1="This page drifted off into the dunes",
      lede="The page you're looking for doesn't exist or has moved.", noindex=True,
      body='<section class="band"><div class="wrap"><div class="btn-row" style="margin:0"><a class="btn" href="{{/}}">Go to the homepage</a><a class="btn ghost" href="{{/services/}}">Browse services</a></div></div></section>'),
]
