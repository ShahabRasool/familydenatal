"""Every page except the home page."""

import json

from layout import *

SOURCE_FOLDER = SITE_FOLDER / "_source"
CONTENT = json.loads((SOURCE_FOLDER / "content.json").read_text(encoding="utf-8"))
REVIEWS = json.loads((SOURCE_FOLDER / "reviews.json").read_text(encoding="utf-8"))

# These two pages are written here, so they have no entry in content.json.
CONTENT["appointment-request"] = {
    "title": "Book an Appointment",
    "seo": f"Book an Appointment | {SITE_NAME}",
    "banner": "banner1.jpg",
}
CONTENT["reviews"] = {"title": "Reviews", "seo": f"Patient Reviews | {SITE_NAME}"}

JOB_POSITIONS = ["Dental Assistant", "Dentist", "Hygienist", "Office Manager", "Treatment Coordinator/Receptionist"]


# --- Banner at the top of the page -----------------------------------------


def breadcrumb(page, title):
    folders = page.path.split("/")
    parents = ["/".join(folders[:depth]) for depth in range(1, len(folders))]
    trail = [("Home", "")] + [(short_title(CONTENT[parent]["title"]), parent) for parent in parents]
    links = "".join(
        f"""
        <li class="flex gap-3 after:text-copper after:content-['/']">
          <a class="underline hover:text-sand" href="{page.link(path)}">{escape(label)}</a>
        </li>"""
        for label, path in trail
    )
    return f"""
    <nav aria-label="Breadcrumb">
      <ol class="mb-4.5 flex flex-wrap gap-x-3 gap-y-1 text-[0.9rem] text-foam">
        {links}
        <li class="text-sand" aria-current="page">{escape(short_title(title))}</li>
      </ol>
    </nav>"""


def short_title(title):
    return title.replace(" in Buckeye, AZ", "")


def banner_button(page):
    classes = "mt-5"
    if page.path == "appointment-request":
        return button("Open online scheduler", SCHEDULER_URL, "sand", "calendar", classes)
    if page.path == "contact":
        return button("Get directions", MAP_URL, "sand", "pin", classes)
    if page.path == "emergency-dentistry":
        return button(f"Call {PHONE}", PHONE_LINK, "sand", "phone", classes)
    if page.path.split("/")[0] in ("procedures", "meet-the-doctors"):
        return button("Book an appointment", page.link("appointment-request"), "sand", "calendar", classes)
    return ""


def banner(page, title, photo):
    heading = re.sub(r" in Buckeye, AZ$", ' <i class="text-sand">in Buckeye, AZ</i>', escape(title))
    columns = picture = ""
    if photo and image_exists(photo):
        columns = "sm:grid-cols-[minmax(0,1.15fr)_minmax(0,1fr)]"
        picture = f"""
        <div class="animate-wipe overflow-hidden rounded-xl rounded-tl-[28px] border border-copper shadow-lift
                    [--delay:200ms] sm:rounded-tl-[64px]">
          <img class="h-[clamp(155px,18vw,255px)] w-full animate-zoom-slow object-cover" src="{page.image(photo)}" alt=""
               fetchpriority="high">
        </div>"""

    return f"""
    <section class="on-dark relative isolate mx-inset overflow-hidden rounded-2xl bg-deep
                    bg-radial-[ellipse_at_12%_5%] from-lagoon to-deep to-65% text-white sm:rounded-[22px]"
             aria-labelledby="page-title">
      <!-- Drifting rings -->
      <div class="absolute right-[4%] -bottom-[105%] -z-10 aspect-square w-[min(65vw,570px)] animate-drift rounded-full
                  border border-copper/30 shadow-[0_0_0_26px_rgb(232_181_128/0.07),0_0_0_54px_rgb(232_181_128/0.05)]"
           aria-hidden="true"></div>

      <div class="grid min-h-[clamp(230px,23vw,360px)] items-center gap-[clamp(1rem,4vw,4rem)] px-edge
                  py-[clamp(2rem,4.2vw,4rem)] {columns}">
        <div class="animate-slide-right">
          {breadcrumb(page, title)}
          <h1 class="max-w-[23ch] text-title tracking-heading wrap-anywhere" id="page-title">{heading}</h1>
          {banner_button(page)}
        </div>
        {picture}
      </div>
    </section>"""


# --- Sections used by single pages -----------------------------------------


def doctors_section(page):
    cards = "".join(
        f"""
        <a class="group max-w-[400px] shown:animate-zoom-in {delay(index, 150)}" href="{page.link(doctor["path"])}" data-reveal>
          <div class="overflow-hidden rounded-xl transition-shadow group-hover:shadow-lift">
            {doctor_photo(page, doctor, "transition-transform duration-500 group-hover:scale-105")}
          </div>
          <h3 class="mt-3 text-card tracking-tight group-hover:underline">{doctor["name"]}</h3>
          <small class="mt-2 block">{doctor["degree"]}</small>
          <p class="mt-3 text-muted">{doctor["summary"]}</p>
        </a>"""
        for index, doctor in enumerate(DOCTORS)
    )
    return f'<div class="grid gap-5 sm:grid-cols-3">{cards}</div>'


def doctor_profile(page, content):
    doctor = next(doctor for doctor in DOCTORS if doctor["path"] == page.path)
    content = re.sub(r"<img[^>]*>", "", content)
    content = re.sub(r"</ul>\s*<ul>", "", content)
    return f"""
    <div class="{SIDEBAR_COLUMNS}">
      <div class="max-w-[400px] shown:animate-wipe" data-reveal>{doctor_photo(page, doctor)}</div>
      <div class="{PROSE}" data-reveal-children>
        {content}
        <div>{button("Book an appointment", page.link("appointment-request"))}</div>
      </div>
    </div>"""


def videos_section(page, categories):
    def video(name, url, picture, index):
        return f"""
        <a class="group shown:animate-zoom-in {delay(index % 5, 90)}" href="{url}" {new_tab(url)} data-reveal>
          <div class="mb-2 overflow-hidden rounded-xl transition-shadow group-hover:shadow-lift">
            <img class="aspect-video w-full object-cover transition-transform duration-500 group-hover:scale-110"
                 src="{page.image(picture)}" alt="" loading="lazy">
          </div>
          <span class="group-hover:underline">{escape(name)}</span>
        </a>"""

    sections = ""
    for category, videos in categories:
        cards = "".join(video(*details, index) for index, details in enumerate(videos))
        sections += f"""
        <h2 class="mt-8 text-section tracking-heading shown:animate-slide-right" data-reveal>{escape(category)}</h2>
        <div class="mt-4 grid grid-cols-[repeat(auto-fill,minmax(min(200px,100%),1fr))] gap-6">{cards}</div>"""
    return sections


def procedures_list(page):
    groups = ""
    for index, group in enumerate(PROCEDURE_GROUPS):
        links = "".join(row_link(escape(name), page.link(path)) for name, path in group["pages"])
        animation = "shown:animate-slide-left" if index % 2 else "shown:animate-slide-right"
        groups += f"""
        <div class="{animation}" data-reveal>
          <h2 class="text-section tracking-heading">
            <a class="transition-colors hover:text-brand" href="{page.link(group["path"])}">{escape(group["title"])}</a>
          </h2>
          {links}
        </div>"""
    return f'<div class="{TWO_COLUMNS} mt-8">{groups}</div>'


def contact_section():
    large = "font-serif text-[clamp(1.85rem,3vw,3rem)] leading-none"
    return f"""
    <div class="{TWO_COLUMNS} wrap-anywhere">
      <div class="space-y-4 shown:animate-slide-right" data-reveal>
        {eyebrow("Address")}
        <p class="{large}">{STREET}<br>{CITY}</p>
        <p class="{large}"><a class="underline hover:text-brand" href="{PHONE_LINK}">{PHONE}</a></p>
        <p>
          <a class="underline hover:text-brand" href="mailto:{EMAIL}">{EMAIL}</a><br>
          Fax: {FAX}
        </p>
        {button("Get directions", MAP_URL)}
      </div>
      <div class="space-y-4 shown:animate-slide-left" data-reveal>
        {eyebrow("Hours")}
        {hours_table()}
      </div>
    </div>
    <iframe class="my-8 h-[330px] w-full rounded-xl border-0 shown:animate-fade-up" src="{escape(MAP_EMBED_URL)}"
            title="Map to {SITE_NAME}" loading="lazy" data-reveal></iframe>
    <div class="{PROSE}" data-reveal-children>
      <h2>Experience unmatched dental excellence</h2>
      <p>
        Whether you need a routine check-up, emergency care, or are considering cosmetic dentistry, our dedicated team
        is here to support your oral health journey. Contact us today or book your appointment online. We’re excited to
        make a positive impact on your dental health and be a part of the Buckeye community!
      </p>
    </div>"""


def reviews_section():
    quotes = "".join(
        f"""
        <figure class="mb-4 shown:animate-fade-up" data-reveal>
          <blockquote>“{escape(review["text"])}”</blockquote>
          <figcaption>{escape(review["name"])} <span>{escape(review.get("source", ""))}</span></figcaption>
        </figure>"""
        for review in REVIEWS
    )
    return f"""
    <section class="on-dark {TWO_COLUMNS} mt-[clamp(1rem,3vw,2.5rem)] bg-navy px-edge py-section text-white" id="reviews">
      <div class="shown:animate-slide-right" data-reveal>
        {eyebrow("Reviews", "mb-3 text-copper")}
        <h2 class="{HEADING}">What our patients <i>are saying</i></h2>
      </div>
      <div class="shown:animate-slide-left" data-reveal>
        {quotes}
        {row_link("Google reviews", GOOGLE_READ_REVIEWS_URL, "Read")}
        {row_link("Yelp", YELP_URL, "Read")}
        {row_link("Facebook", FACEBOOK_URL, "Visit")}
        {button("Review us on Google", GOOGLE_WRITE_REVIEW_URL, "sky", classes="mt-4")}
      </div>
    </section>"""


# --- Extra text and forms --------------------------------------------------


def appointment_content(page):
    days = ["No preference"] + [day for day, _ in HOURS]
    fields = (
        select_field("Preferred day", "day", days)
        + select_field("Patient type", "patient", ["New patient", "Existing patient"])
        + message_field()
    )
    return f"""
    <h2>Book online now</h2>
    <p>Choose a time that suits you in our online scheduler.</p>
    <p>{button("Open online scheduler", SCHEDULER_URL)}</p>
    <p>Prefer to talk? Call <a href="{PHONE_LINK}">{PHONE}</a>.</p>
    <h2>Request an appointment</h2>
    <p>
      Send your preferred day and we’ll contact you to confirm. Your appointment is not booked until we do.
    </p>
    {form(page, "appointment", fields, "Request appointment")}"""


def referral_form(page):
    fields = text_field("Friend’s name", "friend_name") + text_field("Friend’s phone", "friend_phone", "tel", 30)
    return f"<h2>Send a referral</h2>{form(page, 'referral', fields, 'Send referral')}"


def careers_form(page):
    fields = select_field("Position", "position", JOB_POSITIONS, wide=True) + message_field()
    return f"""
    {form(page, "careers", fields, "Apply")}
    <p>Email your resume to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>"""


# --- Sidebar ---------------------------------------------------------------


def sidebar(page):
    """Links to sibling procedures, or contact options on every other page."""
    group = next((group for group in PROCEDURE_GROUPS if page.path.startswith(group["path"])), None)
    if group:
        title = escape(group["title"])
        links = "".join(
            row_link(escape(name), page.link(path), current=path == page.path) for name, path in group["pages"]
        )
    else:
        title = "Need help?"
        links = row_link(PHONE, PHONE_LINK, "Call")
        links += row_link("Book an appointment", page.link("appointment-request"))

    return f"""
    <aside class="self-start rounded-xl bg-mist p-5.5 shown:animate-slide-right max-sm:order-2" data-reveal>
      {eyebrow(title, "mb-2 text-brand")}
      {links}
    </aside>"""


# --- Putting a page together -----------------------------------------------


def page_content(page, details):
    """Return (text beside the sidebar, full-width section) for a page."""
    path = page.path
    text = clean_content(page, details.get("body", ""), CONTENT)

    if path == "meet-the-doctors":
        return "", doctors_section(page)
    if path.startswith("meet-the-doctors/"):
        return "", doctor_profile(page, text)
    if path in GALLERY_TAGS:
        return "", gallery(page)
    if path == "contact":
        return "", contact_section()
    if path == "reviews":
        return "", reviews_section()
    if path == "appointment-request":
        return appointment_content(page), ""
    if path == "refer-a-friend":
        return text + referral_form(page), ""
    if path == "join-our-team":
        return text + careers_form(page), ""
    if path == "faqs":
        return text.replace("Click on a question below to see the answer.", ""), ""
    if path == "dental-videos":
        intro = """
        <p>
          Because we are committed to improving the oral healthcare knowledge of our patients, we are providing the
          following selection of dental videos which we hope you will find interesting and informative.
        </p>"""
        return intro, videos_section(page, details["videos"])
    if path == "procedures":
        # The original text ends with a list of links that procedures_list() replaces.
        return re.sub(r"<h4>.*$", "", text), procedures_list(page)
    if path.startswith("procedures/"):
        return re.sub(r"<h[34]>\s*Related Pages:?\s*</h[34]>.*$", "", text), ""
    return text, ""


def description_from(content):
    """Use the first paragraph as the search description, shortened to about 155 characters."""
    paragraph = re.search(r"<p>(.*?)</p>", content)
    if not paragraph:
        return ""
    text = unescape(re.sub("<.*?>", "", paragraph[1])).strip()
    return text if len(text) < 158 else text[:155].rsplit(" ", 1)[0] + "…"


def build_inner_page(path, details):
    page = Page(path)
    title = details["title"]
    text, section = page_content(page, details)

    if text:
        text = f"""
        <div class="{SIDEBAR_COLUMNS}">
          {sidebar(page)}
          <div class="{PROSE}" data-reveal-children>{text}</div>
        </div>"""
    body = section if path == "reviews" else f'<div class="px-edge py-section">{text}{section}</div>'

    write_page(
        page,
        title=details.get("seo") or f"{title} | {SITE_NAME}",
        description=details.get("desc")
        or description_from(details.get("body", ""))
        or f"{title} at {SITE_NAME}, Arizona.",
        main=banner(page, title, details.get("banner")) + body,
    )


def build_inner_pages():
    for path, details in CONTENT.items():
        build_inner_page(path, details)
