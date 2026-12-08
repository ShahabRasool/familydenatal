"""The home page."""

from layout import *

SERVICES = [
    {
        "icon": "shield",
        "photo": "banner4-1.jpg",
        "title": "Preventive care",
        "text": "Exams, cleanings, and everyday care to keep your teeth and gums healthy.",
        "path": "procedures/cleanings-prevention",
        "card": "border-line bg-mist",
        "badge": "bg-sky text-brand",
    },
    {
        "icon": "sparkles",
        "photo": "banner5-1.jpg",
        "title": "Cosmetic dentistry",
        "text": "Explore whitening, veneers, and other options for a smile that feels like you.",
        "path": "procedures/cosmetic-dentistry",
        "card": "border-copper/40 bg-blush",
        "badge": "bg-cream text-[#92551e]",
    },
    {
        "icon": "tooth",
        "photo": "banner6-1.jpg",
        "title": "Restorative care",
        "text": "Repair damaged teeth or replace missing ones with personalized treatment.",
        "path": "procedures/restorations",
        "card": "border-[#d6e0d9] bg-sage",
        "badge": "bg-[#dfeae3] text-[#416656]",
    },
]

RESOURCES = [
    ("Patient forms", "patient-forms"),
    ("Insurance and payment", "payment-options"),
    ("Frequently asked questions", "faqs"),
    ("Emergency dentistry", "emergency-dentistry"),
]


def hero(page):
    return f"""
    <section class="on-dark relative isolate mx-inset flex flex-col overflow-hidden rounded-2xl bg-linear-145 from-lagoon
                    to-deep to-70% text-white sm:block sm:rounded-[22px]"
             aria-labelledby="hero-title">
      <!-- Photo: zooms out slowly -->
      <div class="overflow-hidden max-sm:order-2 max-sm:h-[clamp(190px,47vw,285px)] max-sm:border-t-2
                  max-sm:border-copper sm:absolute sm:inset-0 sm:left-[44%]">
        <img class="size-full origin-[75%_40%] animate-zoom-slow object-cover object-[right_40%]"
             src="{page.image("cover3.jpg")}" alt="A family smiling together" width="2000" height="1002"
             fetchpriority="high">
      </div>

      <!-- Curved dark panel with drifting rings -->
      <div class="absolute inset-y-0 left-0 w-[61%] overflow-hidden rounded-[0_24%_13%_0/0_78%_22%_0] border-r-[3px]
                  border-copper bg-radial-[ellipse_at_20%_0%] from-lagoon to-deep to-78% max-sm:hidden md:w-[57%]"
           aria-hidden="true">
        <div class="absolute top-[45%] -left-[35%] aspect-square w-[90%] animate-drift rounded-full border
                    border-white/15 shadow-[0_0_0_28px_rgb(255_255_255/0.03),0_0_0_58px_rgb(255_255_255/0.025)]"></div>
      </div>

      <div class="relative flex items-center px-edge sm:min-h-[clamp(460px,35vw,580px)]">
        <div class="py-8 sm:w-[53%] sm:pt-[clamp(3.3rem,4.1vw,4.75rem)] sm:pb-[clamp(4.3rem,5.6vw,6rem)] md:w-[51%]">
          <div class="animate-slide-right">{eyebrow(icon("pin", "size-4") + " Buckeye, Arizona", "text-sand")}</div>
          <h1 class="mt-4 mb-4.5 animate-blur-in text-hero leading-[0.96] tracking-[-0.04em] [--delay:150ms]" id="hero-title">
            Healthy smiles,<br>
            <i class="text-sand">closer to home.</i>
          </h1>
          <p class="max-w-[28rem] animate-fade-up text-[clamp(1.05rem,1.25vw,1.2rem)] text-foam [--delay:350ms]">
            From your child’s first checkup to restoring your smile, find dental care for the whole family in Buckeye.
          </p>
          <div class="mt-6 flex animate-fade-up flex-wrap gap-3 [--delay:500ms]">
            {button("Book an appointment", page.link("appointment-request"), "sand", "calendar")}
            {button("Explore services", "#services", "outline-light")}
          </div>
        </div>
      </div>
    </section>"""


def visit_item(symbol, label, value, url, index):
    border = "sm:border-l sm:border-line" if index else ""
    return f"""
    <a class="group flex items-center gap-3.5 py-2 shown:animate-zoom-in {delay(index)} {border}
              sm:px-[clamp(0.9rem,2.6vw,2.8rem)] sm:first:pl-0 sm:last:pr-0"
       href="{url}" {new_tab(url)} data-reveal>
      <span class="grid size-10 flex-none place-items-center rounded-full bg-sky text-brand transition-colors
                   group-hover:bg-brand group-hover:text-white">
        {icon(symbol, "size-[1.2em] group-hover:animate-wiggle")}
      </span>
      <span class="leading-snug">
        <small class="block text-[0.82rem] text-muted">{label}</small>
        <strong class="block text-[clamp(0.92rem,1.13vw,1.1rem)] font-semibold group-hover:underline">{value}</strong>
      </span>
    </a>"""


def visit_strip(page):
    return f"""
    <section class="relative mx-edge -mt-4 grid rounded-2xl border border-line bg-white px-[clamp(1.1rem,2.3vw,2rem)]
                    py-3 shadow-lift sm:-mt-6 sm:grid-cols-[0.85fr_1.1fr_1.2fr]"
             aria-label="Contact and hours">
      {visit_item("phone", "Call our office", PHONE, PHONE_LINK, 0)}
      {visit_item("pin", "Visit us", "1300 S Watson Rd, Suite A-100", MAP_URL, 1)}
      {visit_item("clock", "Office hours", "Mon–Fri · Saturdays by appointment", page.link("contact"), 2)}
    </section>"""


def service_card(page, service, index):
    return f"""
    <a class="group overflow-hidden rounded-2xl border transition duration-300 hover:-translate-y-1.5 hover:shadow-lift
              shown:animate-flip-up {delay(index, 150)} {service["card"]}"
       href="{page.link(service["path"])}" data-reveal>
      <div class="aspect-3/1 overflow-hidden">
        <img class="size-full object-cover transition-transform duration-500 group-hover:scale-110
                    group-focus-visible:scale-110"
             src="{page.image(service["photo"])}" alt="" width="1900" height="350" loading="lazy">
      </div>
      <div class="relative px-[clamp(1.25rem,2vw,2rem)] py-7">
        <span class="absolute -top-7 right-5 grid size-12 place-items-center rounded-full border-3 border-white
                     transition-transform duration-500 group-hover:scale-110 group-hover:rotate-12 {service["badge"]}">
          {icon(service["icon"], "size-6 *:group-data-[reveal=shown]:animate-draw")}
        </span>
        <h3 class="text-card tracking-tight decoration-1 underline-offset-4 group-hover:underline">{service["title"]}</h3>
        <p class="mt-3 text-muted">{service["text"]}</p>
      </div>
    </a>"""


def services_section(page):
    cards = "".join(service_card(page, service, index) for index, service in enumerate(SERVICES))
    return f"""
    <section class="px-edge py-section" id="services">
      <div class="mb-7 flex flex-col items-start justify-between gap-4 shown:animate-blur-in sm:flex-row sm:items-end" data-reveal>
        <div>
          {section_eyebrow("Our services")}
          <h2 class="{HEADING}">Care for every smile.</h2>
        </div>
        {button("View all services", page.link("procedures"), "outline")}
      </div>
      <div class="grid gap-5 sm:grid-cols-3">{cards}</div>
    </section>"""


def practice_section(page):
    doctor = DOCTORS[0]
    name = escape(doctor["name"])
    return f"""
    <section class="{TWO_COLUMNS} items-center bg-mist px-edge py-section max-sm:gap-6">
      <figure class="group relative max-w-[460px] overflow-hidden rounded-xl rounded-tr-[75px] shown:animate-wipe" data-reveal>
        <img class="aspect-[1.4] w-full object-cover object-[center_28%] transition-transform duration-700 group-hover:scale-105"
             src="{page.image(doctor["photo"])}" alt="{name}" width="448" height="448" loading="lazy">
        <figcaption class="absolute bottom-4 left-4 rounded-md bg-white px-3.5 py-2 font-semibold">{name}, DDS</figcaption>
      </figure>
      <div class="shown:animate-slide-left" data-reveal>
        {section_eyebrow("Our practice")}
        <h2 class="{HEADING}">Get to know your dental team.</h2>
        <p class="mt-3 mb-6 text-muted">
          We take time to listen, explain your options, and help you feel comfortable with your care.
        </p>
        {button("Meet the doctors", page.link("meet-the-doctors"))}
      </div>
    </section>"""


def resources_section(page):
    links = "".join(
        f'<div class="shown:animate-fade-up {delay(index)}" data-reveal>{row_link(label, page.link(path))}</div>'
        for index, (label, path) in enumerate(RESOURCES)
    )
    return f"""
    <section class="{TWO_COLUMNS} px-edge py-section">
      <div class="shown:animate-slide-right" data-reveal>
        {section_eyebrow("Patient resources")}
        <h2 class="{HEADING}">Plan your visit.</h2>
        <p class="mt-3 text-muted">
          Find forms, payment information, and answers to common questions before your appointment.
        </p>
      </div>
      <div>{links}</div>
    </section>"""


def build_home_page():
    page = Page("")
    write_page(
        page,
        title=f"Dentist in Buckeye, AZ | {SITE_NAME}",
        description=f"{SITE_NAME} is dedicated to family dentistry such as exams, teeth whitening, veneers, "
        "makeovers and more in Buckeye, Arizona.",
        main=hero(page)
        + visit_strip(page)
        + services_section(page)
        + practice_section(page)
        + resources_section(page),
    )
