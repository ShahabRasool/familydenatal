"""The parts every page shares: <head>, header, footer, and the Page that knows its own links."""
import html
import json
import re
from html import escape
from pathlib import Path
from urllib.parse import urlparse

import site_data as site
from components import TWO_COLUMNS, button, caption, form, hours_table, icon, message_field, new_tab

ROOT = Path(__file__).resolve().parent.parent

STRUCTURED_DATA = {
    "@context": "https://schema.org",
    "@type": "Dentist",
    "name": site.SITE_NAME,
    "url": site.SITE_URL,
    "telephone": "+1-623-386-3333",
    "email": site.EMAIL,
    "address": {
        "@type": "PostalAddress",
        "streetAddress": site.STREET,
        "addressLocality": "Buckeye",
        "addressRegion": "AZ",
        "postalCode": "85326",
        "addressCountry": "US",
    },
    "openingHoursSpecification": [
        {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday"],
            "opens": "08:00",
            "closes": "17:00",
        },
        {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Wednesday", "Thursday", "Friday"],
            "opens": "07:00",
            "closes": "16:00",
        },
    ],
}


class Page:
    """One page of the site. `path` is its folder, such as "procedures/restorations"."""

    def __init__(self, path, known_paths=()):
        self.path = path
        self.known_paths = known_paths
        self.root = "../" * len(path.split("/")) if path else ""

    def link(self, path):
        return f"{self.root}{path}/index.html" if path else f"{self.root}index.html"

    def asset(self, path):
        return f"{self.root}assets/{path}"

    def image(self, filename):
        return self.asset(f"img/{filename}")

    def article(self, content):
        """Prepare text from content.json: point old website links and pictures at this site."""
        content = re.sub(r'href="([^"]*)"', self._fix_link, content)
        # One source page links the first letter of "Porcelain" separately.
        content = re.sub(r"<a [^>]*>P</a>(<a [^>]*>)orcelain", r"\1Porcelain", content)
        content = re.sub(r'<img data-up="([^"]+)" alt="([^"]*)">', self._fix_image, content)
        return content.replace("smiles with quick and painless.", "smiles with quick and painless treatments.")

    def _fix_link(self, match):
        href = html.unescape(match[1]).replace("﻿", "")
        if "localmed.com" in href or "dentrixascend" in href:
            href = self.link("appointment-request")
        elif href.startswith("tel:"):
            href = site.PHONE_LINK

        url = urlparse(href)
        is_own_page = url.netloc.endswith("familydentistryofbuckeye.com") or href.startswith("/")
        if is_own_page and "/wp-" not in url.path:
            path = url.path.strip("/")
            href = self.link(path if path in self.known_paths else "")

        return f'href="{escape(href)}" {new_tab(href.startswith("http"))}'.strip()

    def _fix_image(self, match):
        filename, alt = match.groups()
        if not image_exists(filename):
            return ""
        return f'<img class="rounded-xl" src="{self.image(filename)}" alt="{alt}" loading="lazy">'

    def write(self, title, description, main):
        folder = ROOT / self.path
        folder.mkdir(parents=True, exist_ok=True)
        document = render_document(self, title, description, main)
        (folder / "index.html").write_text(document, encoding="utf-8")


def image_exists(filename):
    return (ROOT / "assets/img" / filename).exists()


def render_document(page, title, description, main):
    canonical = site.SITE_URL + (f"{page.path}/" if page.path else "")
    return f'''<!DOCTYPE html>
<html lang="en">
    <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>{escape(title)}</title>
        <meta name="description" content="{escape(description)}">
        <link rel="canonical" href="{canonical}">
        <link rel="icon" href="{page.image("logo.png")}">
        <link rel="stylesheet" href="{page.asset("fonts/fonts.css")}">
        <link rel="stylesheet" href="{page.asset("css/style.css")}">
        <script src="{page.asset("js/main.js")}" defer></script>
        <script type="application/ld+json">{json.dumps(STRUCTURED_DATA)}</script>
    </head>
    <body class="overflow-x-clip bg-white font-sans leading-[1.55] text-navy antialiased">
        <div class="scroll-progress fixed inset-x-0 top-0 z-30 h-1 origin-left bg-gold
            [transform:scaleX(0)]" aria-hidden="true"></div>
        <a class="absolute top-0 left-4 z-20 -translate-y-[120%] bg-white px-4 py-2.5 focus:translate-y-0" href="#main">
            Skip to content
        </a>

        <!-- Header -->
        {header(page)}

        <!-- Page content -->
        <main id="main">{main}</main>

        <!-- Footer -->
        {footer(page)}
    </body>
</html>
'''


# --- Header ----------------------------------------------------------------

NAV_LINK = "text-[.95rem] font-medium decoration-gold hover:text-brand hover:underline"


def header(page):
    services = [("All services", "procedures")]
    services += [(group["title"], group["path"]) for group in site.PROCEDURE_GROUPS]
    services += [("Emergency Dentistry", "emergency-dentistry")]

    return f'''
    <header class="relative z-10 bg-white">
        <div class="flex min-h-17 items-center justify-between gap-3 px-edge sm:min-h-19 sm:gap-5 md:min-h-[82px]">
            <a class="mr-auto flex-none md:mr-0" href="{page.link("")}">
                <img class="w-[78px] sm:w-[89px] md:w-[103px]" src="{page.image("logo.png")}"
                    alt="{site.SITE_NAME} home">
            </a>

            <details data-menu open>
                <summary class="flex list-none items-center gap-1.5 px-1 py-2.5 {NAV_LINK} md:hidden">
                    {icon("menu")} Menu
                </summary>
                <nav class="absolute inset-x-0 top-full max-h-[70vh] animate-drop-down overflow-auto border-b
                    border-line bg-white px-gutter pt-2 pb-5 shadow-lg shadow-navy/10
                    md:static md:flex md:max-h-none md:animate-none md:items-center md:gap-[clamp(1rem,2.2vw,2.5rem)]
                    md:overflow-visible md:border-0 md:p-0 md:shadow-none" aria-label="Main navigation">
                    {menu_group(page, "Our practice", site.PRACTICE_LINKS)}
                    {menu_group(page, "Services", services)}
                    {menu_group(page, "Patient resources", site.PATIENT_LINKS)}
                    <a class="block py-3 {NAV_LINK}" href="{page.link("contact")}">Contact</a>
                    <a class="block py-3 {NAV_LINK} md:hidden" href="{site.PAYMENT_URL}" {new_tab(True)}>Pay online</a>
                </nav>
            </details>

            <div class="flex items-center gap-[clamp(1rem,2.2vw,2.5rem)]">
                <a class="hidden {NAV_LINK} md:block" href="{site.PAYMENT_URL}" {new_tab(True)}>Pay online</a>
                {button("Book a visit", page.link("appointment-request"), icon_name="calendar")}
            </div>
        </div>
    </header>'''


def menu_group(page, label, links):
    items = "".join(
        f'''
        <a class="block rounded px-3 py-2 {NAV_LINK} transition hover:translate-x-1 hover:bg-sky
            aria-[current=page]:bg-sky" href="{page.link(path)}" {'aria-current="page"' if path == page.path else ""}>
            {escape(name)}
        </a>'''
        for name, path in links
    )
    return f'''
    <details class="group relative" data-menu-group>
        <summary class="flex list-none items-center justify-between gap-1.5 py-3 {NAV_LINK}">
            {label}
            {icon("chevron", "size-[.9em] transition duration-200 group-open:rotate-180")}
        </summary>
        <div class="animate-drop-down rounded-xl bg-mist p-2 md:absolute md:top-full md:-left-3.5 md:w-60 md:border
            md:border-line md:bg-white md:shadow-lift">
            {items}
        </div>
    </details>'''


# --- Footer ----------------------------------------------------------------

FOOTER_LINK = "block py-0.5 wrap-anywhere transition hover:translate-x-1 hover:text-sand"
FOOTER_CAPTION = "mb-3 text-[#eec399]"


def footer(page):
    procedures = [(group["title"], group["path"]) for group in site.PROCEDURE_GROUPS]
    procedures += [("Emergency Dentistry", "emergency-dentistry")]

    return f'''
    <footer class="on-dark bg-navy px-edge pt-15 pb-8 text-white">
        <div class="{TWO_COLUMNS} border-b border-white/20 pb-12">
            <div class="shown:animate-slide-right" data-reveal>
                {caption("Contact the office", FOOTER_CAPTION)}
                <h2 class="mb-6 text-section tracking-heading">Get in touch.</h2>
                <p class="max-w-[32ch] text-foam">
                    Have a question before your visit? Send our team a message or call
                    <a class="underline" href="{site.PHONE_LINK}">{site.PHONE}</a>.
                </p>
            </div>
            {form(page, "contact", message_field(), on_dark=True)}
        </div>

        <div class="my-11 grid grid-cols-2 gap-6 text-[.92rem] sm:grid-cols-3 lg:grid-cols-[repeat(3,1fr)_1.3fr_1.5fr]">
            {footer_column(page, "Procedures", procedures)}
            {footer_column(page, "Our office", site.OFFICE_LINKS)}
            {footer_column(page, "Patient info", site.PATIENT_LINKS)}
            <div class="shown:animate-fade-up" data-reveal>
                {caption("Visit us", FOOTER_CAPTION)}
                <a class="{FOOTER_LINK}" href="{site.MAP_URL}" {new_tab(True)}>{site.STREET}<br>{site.CITY}</a>
                <a class="{FOOTER_LINK}" href="{site.PHONE_LINK}">{site.PHONE}</a>
                <span class="block py-0.5">Fax: {site.FAX}</span>
                <a class="{FOOTER_LINK}" href="mailto:{site.EMAIL}">{site.EMAIL}</a>
            </div>
            <div class="col-span-full shown:animate-fade-up sm:col-span-1" data-reveal>
                {caption("Hours", FOOTER_CAPTION)}
                {hours_table()}
            </div>
        </div>

        <div class="flex flex-wrap justify-between gap-4 border-t border-white/20 pt-6 text-[.92rem]">
            <span>© 2022–2026 {site.SITE_NAME}. All rights reserved.</span>
            <span class="flex gap-3">
                <a class="underline hover:text-sand" href="{page.link("privacy-policy")}">Privacy Policy</a>
                <a class="underline hover:text-sand" href="{site.FACEBOOK_URL}" {new_tab(True)}>Facebook</a>
                <a class="underline hover:text-sand" href="{site.YELP_URL}" {new_tab(True)}>Yelp</a>
            </span>
        </div>
    </footer>'''


def footer_column(page, title, links):
    items = "".join(f'<a class="{FOOTER_LINK}" href="{page.link(path)}">{escape(name)}</a>\n' for name, path in links)
    return f'''
    <div class="shown:animate-fade-up" data-reveal>
        {caption(title, FOOTER_CAPTION)}
        {items}
    </div>'''
