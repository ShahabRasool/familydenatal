"""The main content of each page."""
import re
from html import escape, unescape

import site_data as site
from components import (
    CARD_HEADING, EYEBROW, HEADING, PROSE, SECTION_HEADING, THREE_COLUMNS, TWO_COLUMNS, WIDE,
    button, caption, delay, eyebrow, form, hours_table, icon, message_field, new_tab, row_link,
    select_field, text_field,
)
from layout import image_exists

# Rounded dark panel behind the heading at the top of every page.
DARK_PANEL = "on-dark relative isolate mx-inset overflow-hidden rounded-2xl text-white sm:rounded-[22px]"
ZOOM_ON_HOVER = "transition duration-500 ease-soft group-hover:scale-105 group-focus-visible:scale-105"


# --- Home page -------------------------------------------------------------

SERVICES = [
    {
        "icon": "shield", "photo": "banner4-1.jpg", "title": "Preventive care",
        "text": "Exams, cleanings, and everyday care to keep your teeth and gums healthy.",
        "path": "procedures/cleanings-prevention",
        "card": "border-line bg-[#f5f9fa]", "badge": "bg-[#dcebf1] text-brand",
    },
    {
        "icon": "sparkles", "photo": "banner5-1.jpg", "title": "Cosmetic dentistry",
        "text": "Explore whitening, veneers, and other options for a smile that feels like you.",
        "path": "procedures/cosmetic-dentistry",
        "card": "border-[#e6d9cb] bg-blush", "badge": "bg-[#f3e4d1] text-[#92551e]",
    },
    {
        "icon": "tooth", "photo": "banner6-1.jpg", "title": "Restorative care",
        "text": "Repair damaged teeth or replace missing ones with personalized treatment.",
        "path": "procedures/restorations",
        "card": "border-[#d6e0d9] bg-sage", "badge": "bg-[#dfeae3] text-[#416656]",
    },
]

RESOURCES = [
    ("Patient forms", "patient-forms"),
    ("Insurance and payment", "payment-options"),
    ("Frequently asked questions", "faqs"),
    ("Emergency dentistry", "emergency-dentistry"),
]


def home_page(page):
    return f'''
    <!-- Hero -->
    {home_hero(page)}

    <!-- Phone, address and hours -->
    {visit_strip(page)}

    <!-- Services -->
    <section class="px-edge py-section" id="services">
        <div class="mb-7 flex flex-col items-start justify-between gap-4 sm:flex-row sm:items-end">
            <div class="shown:animate-slide-right" data-reveal>
                {eyebrow("Our services")}
                <h2 class="{HEADING}">Care for every smile.</h2>
            </div>
            {button("View all services", page.link("procedures"), "outline")}
        </div>
        <div class="{THREE_COLUMNS}">
            {"".join(service_card(page, service, i) for i, service in enumerate(SERVICES))}
        </div>
    </section>

    <!-- Our practice -->
    {practice_section(page)}

    <!-- Patient resources -->
    <section class="{TWO_COLUMNS} px-edge py-section">
        <div class="shown:animate-blur-in" data-reveal>
            {eyebrow("Patient resources")}
            <h2 class="{HEADING}">Plan your visit.</h2>
            <p class="mt-3 text-muted">
                Find forms, payment information, and answers to common questions before your appointment.
            </p>
        </div>
        <div class="*:data-[reveal=shown]:animate-slide-left" data-reveal-children>
            {"".join(row_link(name, page.link(path)) for name, path in RESOURCES)}
        </div>
    </section>'''


def home_hero(page):
    return f'''
    <section class="{DARK_PANEL} flex flex-col bg-linear-145 from-lagoon to-deep sm:block" aria-labelledby="hero-title">
        <div class="order-2 h-[clamp(190px,47vw,285px)] overflow-hidden border-t-2 border-copper
            sm:absolute sm:inset-y-0 sm:right-0 sm:left-[44%] sm:h-auto sm:border-0">
            <img class="size-full animate-zoom-slow object-cover object-[right_32%] sm:object-[right_40%]"
                src="{page.image("cover3.jpg")}" alt="A family smiling together" width="2000" height="1002"
                fetchpriority="high">
        </div>

        <!-- Curved panel with slowly drifting rings -->
        <div class="absolute inset-y-0 right-[39%] left-0 hidden overflow-hidden rounded-[0_24%_13%_0/0_78%_22%_0]
            border-r-3 border-copper bg-linear-145 from-lagoon to-deep sm:block md:right-[43%]" aria-hidden="true">
            <div class="absolute -bottom-[110%] -left-[35%] aspect-square w-[90%] animate-drift rounded-full border
                border-white/15 ring-28 ring-white/5 outline-1 outline-offset-60 outline-white/10"></div>
        </div>

        <div class="relative flex items-center px-edge sm:min-h-[clamp(460px,35vw,580px)]">
            <div class="pt-8 pb-7 sm:w-[53%] sm:py-16 md:w-[51%]">
                <p class="{EYEBROW} animate-slide-right tracking-[.15em] text-[#fbdbb7]">
                    {icon("pin", "size-4")} Buckeye, Arizona
                </p>
                <h1 class="mt-4 mb-4.5 animate-blur-in text-hero leading-[.96] tracking-[-.04em] [--delay:120ms]"
                    id="hero-title">
                    Healthy smiles,<br>
                    <i class="text-sand">closer to home.</i>
                </h1>
                <p class="max-w-lg animate-fade-up text-[clamp(1.05rem,1.25vw,1.2rem)] text-foam [--delay:240ms]
                    sm:max-w-md">
                    From your child’s first checkup to restoring your smile, find dental care for the whole family in
                    Buckeye.
                </p>
                <div class="mt-6 flex animate-fade-up flex-wrap gap-3 [--delay:360ms]">
                    {button("Book an appointment", page.link("appointment-request"), "sand", icon_name="calendar")}
                    {button("Explore services", "#services", "outline-light")}
                </div>
            </div>
        </div>
    </section>'''


def visit_strip(page):
    items = [
        ("phone", "Call our office", site.PHONE, site.PHONE_LINK, False),
        ("pin", "Visit us", "1300 S Watson Rd, Suite A-100", site.MAP_URL, True),
        ("clock", "Office hours", "Mon–Fri · Saturdays by appointment", page.link("contact"), False),
    ]
    links = "".join(
        f'''
        <a class="group flex items-center gap-3.5 py-2 sm:border-l sm:border-line sm:px-[clamp(.9rem,2.4vw,2.6rem)]
            sm:first:border-0 sm:first:pl-0 sm:last:pr-0" href="{href}" {new_tab(external)}>
            <span class="grid size-9 flex-none place-items-center rounded-full bg-sky text-brand transition
                group-hover:animate-wiggle group-hover:bg-brand group-hover:text-white md:size-[42px]">
                {icon(icon_name)}
            </span>
            <span>
                <small class="block text-[.82rem] text-muted">{label}</small>
                <strong class="block text-[clamp(.92rem,1.13vw,1.1rem)] font-semibold group-hover:underline">
                    {text}
                </strong>
            </span>
        </a>'''
        for icon_name, label, text, href, external in items
    )
    return f'''
    <div class="relative mx-edge -mt-3.5 grid animate-fade-up rounded-2xl border border-line bg-white px-4 py-2
        shadow-lift [--delay:480ms] sm:-mt-6 sm:grid-cols-[.85fr_1.1fr_1.2fr] sm:px-[clamp(1.1rem,2.3vw,2rem)] sm:py-4">
        {links}
    </div>'''


def service_card(page, service, position):
    # The icon's lines draw themselves once the card is on screen.
    badge_icon = icon(service["icon"], "size-6 group-data-[reveal=shown]:*:animate-draw")
    return f'''
    <a class="group overflow-hidden rounded-2xl border {service["card"]} transition duration-300 hover:-translate-y-1.5
        hover:shadow-lift shown:animate-flip-up {delay(position)}" href="{page.link(service["path"])}" data-reveal>
        <div class="aspect-3/1 overflow-hidden">
            <img class="size-full object-cover {ZOOM_ON_HOVER}" src="{page.image(service["photo"])}" alt="" width="1900"
                height="350" loading="lazy">
        </div>
        <div class="relative px-[clamp(1.25rem,2vw,2rem)] pt-7 pb-6">
            <span class="absolute -top-7 right-5 grid size-12 place-items-center rounded-full border-3 border-white
                {service["badge"]} transition duration-300 group-hover:scale-110 group-hover:-rotate-6">
                {badge_icon}
            </span>
            <h3 class="{CARD_HEADING} group-hover:underline">{service["title"]}</h3>
            <p class="mt-3 text-muted">{service["text"]}</p>
        </div>
    </a>'''


def practice_section(page):
    doctor = site.DOCTORS[0]
    return f'''
    <section class="{TWO_COLUMNS} items-center bg-mist px-edge py-section">
        <figure class="relative max-w-[460px] overflow-hidden rounded-xl rounded-tr-[75px] shown:animate-wipe"
            data-reveal>
            <img class="aspect-[1.4] w-full object-cover object-[center_28%]" src="{page.image(doctor["photo"])}"
                alt="{doctor["name"]}" width="448" height="448" loading="lazy">
            <figcaption class="absolute bottom-4 left-4 rounded-md bg-white px-3.5 py-2 font-semibold">
                {doctor["name"]}, DDS
            </figcaption>
        </figure>
        <div class="shown:animate-slide-left" data-reveal>
            {eyebrow("Our practice")}
            <h2 class="{HEADING}">Get to know your dental team.</h2>
            <p class="mt-3 mb-6 text-muted">
                We take time to listen, explain your options, and help you feel comfortable with your care.
            </p>
            {button("Meet the doctors", page.link("meet-the-doctors"))}
        </div>
    </section>'''


# --- Inner pages -----------------------------------------------------------

def inner_page(page, data, all_pages):
    path = page.path
    if path == "reviews":
        body = reviews_section()
    else:
        build = SPECIAL_PAGES.get(path)
        if not build:
            if path in site.GALLERY_TAGS:
                build = gallery_page
            elif path.startswith("meet-the-doctors/"):
                build = doctor_page
            elif path.startswith("procedures/"):
                build = procedure_page
            else:
                build = text_page
        body = f'<div class="px-edge py-section">{build(page, data)}</div>'

    return f'''
    <!-- Page heading -->
    {page_hero(page, data, all_pages)}

    {body}'''


def page_hero(page, data, all_pages):
    title = escape(data["title"])
    title = re.sub(r" in Buckeye, AZ$", ' <i class="text-sand">in Buckeye, AZ</i>', title)

    banner = data.get("banner")
    photo, columns = "", ""
    if banner and image_exists(banner):
        columns = "sm:grid-cols-[1.15fr_1fr]"
        photo = f'''
        <div class="animate-wipe overflow-hidden rounded-xl rounded-tl-[28px] border border-[#edc99d] [--delay:200ms]
            sm:rounded-tl-[64px]">
            <img class="h-[clamp(155px,18vw,255px)] w-full animate-zoom-slow object-cover" src="{page.image(banner)}"
                alt="" fetchpriority="high">
        </div>'''

    return f'''
    <section class="{DARK_PANEL} bg-linear-145 from-lagoon to-deep to-65%" aria-labelledby="page-title">
        <!-- Slowly drifting rings -->
        <div class="absolute right-[4%] -bottom-[105%] -z-10 aspect-square w-[min(65vw,570px)] animate-drift rounded-full
            border border-copper/30 ring-28 ring-copper/10" aria-hidden="true"></div>

        <div class="grid min-h-[clamp(230px,23vw,360px)] items-center gap-[clamp(1rem,4vw,4rem)] px-edge
            py-[clamp(2rem,4.2vw,4rem)] {columns}">
            <div class="min-w-0">
                {breadcrumb(page, data, all_pages)}
                <h1 class="max-w-[23ch] animate-blur-in text-title tracking-heading wrap-anywhere [--delay:100ms]"
                    id="page-title">{title}</h1>
                {hero_button(page)}
            </div>
            {photo}
        </div>
    </section>'''


def breadcrumb(page, data, all_pages):
    def short(title):
        return escape(title.replace(" in Buckeye, AZ", ""))

    segments = page.path.split("/")
    parents = ["/".join(segments[:depth]) for depth in range(1, len(segments))]
    links = [("Home", "")] + [(short(all_pages[parent]["title"]), parent) for parent in parents]
    items = "".join(
        f'''
        <li class="after:ml-3 after:text-copper after:content-['/']">
            <a class="underline hover:text-sand" href="{page.link(path)}">{label}</a>
        </li>'''
        for label, path in links
    )
    return f'''
    <nav class="mb-4.5 animate-slide-right text-[.9rem] text-foam" aria-label="Breadcrumb">
        <ol class="flex flex-wrap gap-x-3 gap-y-1">
            {items}
            <li class="text-sand" aria-current="page">{short(data["title"])}</li>
        </ol>
    </nav>'''


def hero_button(page):
    section = page.path.split("/")[0]
    if page.path == "appointment-request":
        link = button("Open online scheduler", site.SCHEDULER_URL, "sand", True, "calendar")
    elif page.path == "contact":
        link = button("Get directions", site.MAP_URL, "sand", True, "pin")
    elif page.path == "emergency-dentistry":
        link = button(f"Call {site.PHONE}", site.PHONE_LINK, "sand", icon_name="phone")
    elif section in ("procedures", "meet-the-doctors"):
        link = button("Book an appointment", page.link("appointment-request"), "sand", icon_name="calendar")
    else:
        return ""
    return f'<div class="mt-5 animate-fade-up [--delay:250ms]">{link}</div>'


# --- Text pages ------------------------------------------------------------

def prose(content):
    return f'<div class="{PROSE}" data-reveal-children>{content}</div>'


def with_sidebar(title, links, content):
    """Article text beside a box of links. On phones the box moves below the text."""
    return f'''
    <div class="grid gap-columns sm:grid-cols-[minmax(190px,.72fr)_minmax(0,2fr)]">
        <aside class="order-2 self-start rounded-xl bg-mist p-5.5 shown:animate-slide-right sm:order-none" data-reveal>
            {caption(title, "mb-2 text-brand")}
            {links}
        </aside>
        {prose(content)}
    </div>'''


def with_help_sidebar(page, content):
    links = row_link(site.PHONE, site.PHONE_LINK, "Call")
    links += row_link("Book an appointment", page.link("appointment-request"))
    return with_sidebar("Need help?", links, content)


def text_page(page, data):
    content = page.article(data.get("body", ""))
    return with_help_sidebar(page, content) if content else ""


def faq_page(page, data):
    content = page.article(data["body"]).replace("Click on a question below to see the answer.", "")
    return with_help_sidebar(page, content)


def procedure_page(page, data):
    content = page.article(data["body"])
    content = re.sub(r"<h[34]>\s*Related Pages:?\s*</h[34]>.*$", "", content)
    group = next(group for group in site.PROCEDURE_GROUPS if page.path.startswith(group["path"]))
    links = "".join(row_link(name, page.link(path), current=path == page.path) for name, path in group["pages"])
    return with_sidebar(group["title"], links, content)


def procedures_page(page, data):
    content = re.sub(r"<h4>.*$", "", page.article(data["body"]))
    groups = "".join(
        f'''
        <div class="shown:animate-{"slide-left" if i % 2 else "slide-right"}" data-reveal>
            <h2 class="{SECTION_HEADING} hover:text-brand">
                <a href="{page.link(group["path"])}">{escape(group["title"])}</a>
            </h2>
            {"".join(row_link(name, page.link(path)) for name, path in group["pages"])}
        </div>'''
        for i, group in enumerate(site.PROCEDURE_GROUPS)
    )
    return with_help_sidebar(page, content) + f'<div class="{TWO_COLUMNS} mt-8">{groups}</div>'


# --- Doctors ---------------------------------------------------------------

def doctor_photo(page, doctor):
    shape = "aspect-4/5 w-full rounded-xl"
    if image_exists(doctor["photo"]):
        return f'''<img class="{shape} object-cover object-[center_20%] {ZOOM_ON_HOVER}"
            src="{page.image(doctor["photo"])}" alt="{doctor["name"]}" loading="lazy">'''
    # No photo yet: show the doctor's initials.
    initials = "".join(word[0] for word in doctor["name"].split()[1:])
    return f'''<div class="{shape} grid place-items-center bg-sky font-serif text-[4.5rem]" role="img"
        aria-label="{doctor["name"]}">{initials}</div>'''


def doctors_page(page, data):
    cards = "".join(
        f'''
        <a class="group max-w-[400px] shown:animate-zoom-in {delay(i)}" href="{page.link(doctor["path"])}" data-reveal>
            <div class="overflow-hidden rounded-xl transition group-hover:shadow-lift">{doctor_photo(page, doctor)}</div>
            <h3 class="{CARD_HEADING} mt-2.5 group-hover:underline">{doctor["name"]}</h3>
            <small class="mt-2.5 block">{doctor["degree"]}</small>
            <p class="mt-3 text-muted">{doctor["summary"]}</p>
        </a>'''
        for i, doctor in enumerate(site.DOCTORS)
    )
    return f'<div class="{THREE_COLUMNS}">{cards}</div>'


def doctor_page(page, data):
    doctor = next(doctor for doctor in site.DOCTORS if doctor["path"] == page.path)
    content = re.sub(r"<img[^>]*>", "", page.article(data["body"]))
    content = re.sub(r"</ul>\s*<ul>", "", content)
    content += button("Book an appointment", page.link("appointment-request"))
    return f'''
    <div class="grid gap-columns sm:grid-cols-[minmax(190px,.72fr)_minmax(0,2fr)]">
        <div class="max-w-[400px] self-start overflow-hidden rounded-xl shown:animate-wipe" data-reveal>
            {doctor_photo(page, doctor)}
        </div>
        {prose(content)}
    </div>'''


# --- Smile gallery ---------------------------------------------------------

def gallery_page(page, data):
    filters = "".join(
        f'''
        <a class="rounded-full border border-line px-4 py-2 transition hover:border-brand hover:bg-sky
            aria-[current=page]:bg-navy aria-[current=page]:text-white" href="{page.link(path)}"
            {'aria-current="page"' if path == page.path else ""}>{label}</a>'''
        for label, path in site.GALLERY_FILTERS
    )
    tags = site.GALLERY_TAGS[page.path]
    cases = [case for case in site.CASES if not tags or set(tags) & set(case["tags"])]
    return f'''
    <nav class="mb-8 flex flex-wrap gap-2.5" aria-label="Gallery filters">{filters}</nav>
    {"".join(gallery_case(page, case) for case in cases)}
    <p class="text-[.85rem] text-muted">
        Patients depicted in photos have provided their consent to display their pictures online. Results may vary.
    </p>'''


def gallery_case(page, case):
    photos = "".join(
        case_photo(page, case, before, "Before", "shown:animate-slide-right")
        + case_photo(page, case, after, "After", "shown:animate-slide-left")
        for before, after in case["photos"]
    )
    return f'''
    <article class="grid gap-8 border-t border-line py-8 sm:grid-cols-2">
        <div class="grid grid-cols-2 items-start gap-x-2 gap-y-4">{photos}</div>
        <div class="space-y-4 shown:animate-fade-up" data-reveal>
            <h3 class="{CARD_HEADING}">{case["title"]}</h3>
            <p><b>Before.</b> {case["before"]}</p>
            <p><b>After.</b> {case["after"]}</p>
        </div>
    </article>'''


def case_photo(page, case, filename, label, animation):
    return f'''
    <figure class="{animation}" data-reveal>
        <img class="w-full rounded-lg" src="{page.image(filename)}" alt="{label}: {case["title"]}" loading="lazy">
        <figcaption class="text-[.9rem] text-muted">{label}</figcaption>
    </figure>'''


# --- Videos, reviews, contact ----------------------------------------------

def videos_page(page, data):
    intro = (
        "<p>Because we are committed to improving the oral healthcare knowledge of our patients, we are providing the "
        "following selection of dental videos which we hope you will find interesting and informative.</p>"
    )
    sections = "".join(
        f'''
        <h2 class="{SECTION_HEADING} mt-8 shown:animate-slide-right" data-reveal>{escape(category)}</h2>
        <div class="mt-4 grid grid-cols-[repeat(auto-fill,minmax(min(200px,100%),1fr))] gap-6">
            {"".join(video_card(page, video, i) for i, video in enumerate(videos))}
        </div>'''
        for category, videos in data["videos"]
    )
    return with_help_sidebar(page, intro) + sections


def video_card(page, video, position):
    name, url, picture = video
    return f'''
    <a class="group shown:animate-zoom-in {delay(position % 5, 70)}" href="{escape(url)}" {new_tab(True)} data-reveal>
        <div class="mb-2 overflow-hidden rounded-xl transition group-hover:shadow-lift">
            <img class="aspect-video w-full object-cover {ZOOM_ON_HOVER}" src="{page.image(picture)}" alt=""
                loading="lazy">
        </div>
        <span class="group-hover:underline">{escape(name)}</span>
    </a>'''


def reviews_section():
    quotes = "".join(
        f'''
        <figure class="mb-4">
            <blockquote>“{escape(review["text"])}”</blockquote>
            <figcaption>{escape(review["name"])} <span>{escape(review.get("source", ""))}</span></figcaption>
        </figure>'''
        for review in site.REVIEWS
    )
    return f'''
    <section class="on-dark {TWO_COLUMNS} mt-[clamp(1rem,3vw,2.5rem)] bg-navy px-edge py-section text-white" id="reviews">
        <div class="shown:animate-blur-in" data-reveal>
            {caption("Reviews", "mb-3 text-[#eec399]")}
            <h2 class="{HEADING}">What our patients <i>are saying</i></h2>
        </div>
        <div class="shown:animate-slide-left" data-reveal>
            {quotes}
            {row_link("Google reviews", site.GOOGLE_READ_REVIEWS_URL, "Read", external=True, on_dark=True)}
            {row_link("Yelp", site.YELP_URL, "Read", external=True, on_dark=True)}
            {row_link("Facebook", site.FACEBOOK_URL, "Visit", external=True, on_dark=True)}
            {button("Review us on Google", site.GOOGLE_WRITE_REVIEW_URL, "sky", True, classes="mt-4")}
        </div>
    </section>'''


def contact_page(page, data):
    welcome = (
        "<h2>Experience unmatched dental excellence</h2>"
        "<p>Whether you need a routine check-up, emergency care, or are considering cosmetic dentistry, our dedicated "
        "team is here to support your oral health journey. Contact us today or book your appointment online. We’re "
        "excited to make a positive impact on your dental health and be a part of the Buckeye community!</p>"
    )
    large = "font-serif text-[clamp(1.85rem,3vw,3rem)] leading-[1.04]"
    return f'''
    <div class="{TWO_COLUMNS} wrap-anywhere">
        <div class="space-y-4 shown:animate-slide-right" data-reveal>
            {caption("Address")}
            <p class="{large}">{site.STREET}<br>{site.CITY}</p>
            <p class="{large}"><a class="underline" href="{site.PHONE_LINK}">{site.PHONE}</a></p>
            <p>
                <a class="underline" href="mailto:{site.EMAIL}">{site.EMAIL}</a><br>
                Fax: {site.FAX}
            </p>
            {button("Get directions", site.MAP_URL, external=True)}
        </div>
        <div class="space-y-4 shown:animate-slide-left" data-reveal>
            {caption("Hours")}
            {hours_table()}
        </div>
    </div>
    <iframe class="my-8 h-[330px] w-full rounded-xl shown:animate-zoom-in" src="{escape(site.MAP_EMBED_URL)}"
        title="Map to {site.SITE_NAME}" loading="lazy" data-reveal></iframe>
    {prose(welcome)}'''


# --- Pages with a form -----------------------------------------------------

def appointment_page(page, data):
    fields = select_field("Preferred day", "day", ["No preference"] + [day for day, _ in site.HOURS])
    fields += select_field("Patient type", "patient", ["New patient", "Existing patient"])
    fields += message_field()
    return with_help_sidebar(page, f'''
        <h2>Book online now</h2>
        <p>Choose a time that suits you in our online scheduler.</p>
        <p>{button("Open online scheduler", site.SCHEDULER_URL, external=True)}</p>
        <p>Prefer to talk? Call <a href="{site.PHONE_LINK}">{site.PHONE}</a>.</p>
        <h2>Request an appointment</h2>
        <p>
            Send your preferred day and we’ll contact you to confirm. Your appointment is not booked until we do.
        </p>
        {form(page, "appointment", fields, "Request appointment")}''')


def referral_page(page, data):
    fields = text_field("Friend’s name", "friend_name") + text_field("Friend’s phone", "friend_phone", "tel", 30)
    content = page.article(data["body"]) + "<h2>Send a referral</h2>" + form(page, "referral", fields, "Send referral")
    return with_help_sidebar(page, content)


def careers_page(page, data):
    positions = ["Dental Assistant", "Dentist", "Hygienist", "Office Manager", "Treatment Coordinator/Receptionist"]
    fields = select_field("Position", "position", positions, WIDE) + message_field()
    content = page.article(data["body"]) + form(page, "careers", fields, "Apply")
    content += f'''
        <p class="text-[.85rem] text-muted">
            Email your resume to <a href="mailto:{site.EMAIL}">{site.EMAIL}</a>.
        </p>'''
    return with_help_sidebar(page, content)


# Pages whose content is not just an article from content.json.
SPECIAL_PAGES = {
    "appointment-request": appointment_page,
    "contact": contact_page,
    "dental-videos": videos_page,
    "faqs": faq_page,
    "join-our-team": careers_page,
    "meet-the-doctors": doctors_page,
    "procedures": procedures_page,
    "refer-a-friend": referral_page,
}


def summary_of(content):
    """The first paragraph, shortened for search results."""
    paragraph = re.search(r"<p>(.*?)</p>", content)
    if not paragraph:
        return ""
    text = unescape(re.sub("<.*?>", "", paragraph[1])).strip()
    return text if len(text) < 158 else text[:155].rsplit(" ", 1)[0] + "…"
