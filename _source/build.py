#!/usr/bin/env python3
"""Build every page of the website.

Run `npm run build` from the project folder. It runs this script, tidies the HTML and rebuilds the CSS.

    content.json    page text
    reviews.json    patient reviews
    site_data.py    phone, hours, menus, doctors, gallery cases
    components.py   buttons, icons, forms
    layout.py       header and footer
    pages.py        content of each page
    styles.css      colors, fonts and animations (Tailwind)
"""
import json

import pages
import site_data as site
from layout import ROOT, Page

SOURCE = ROOT / "_source"


def load_json(name):
    return json.loads((SOURCE / name).read_text(encoding="utf-8"))


def load_pages():
    all_pages = load_json("content.json")
    all_pages["appointment-request"] = {
        "title": "Book an Appointment",
        "seo": "Book an Appointment | Family Dentistry of Buckeye",
        "banner": "banner1.jpg",
    }
    all_pages["reviews"] = {
        "title": "Reviews",
        "seo": "Patient Reviews | Family Dentistry of Buckeye",
    }
    return all_pages


def build_home():
    page = Page("")
    page.write(
        title="Dentist in Buckeye, AZ | Family Dentistry of Buckeye",
        description=(
            "Family Dentistry of Buckeye is dedicated to family dentistry such as exams, teeth whitening, "
            "veneers, makeovers and more in Buckeye, Arizona."
        ),
        main=pages.home_page(page),
    )


def build_inner(path, data, all_pages):
    page = Page(path, known_paths=all_pages.keys())
    title = data["title"]
    page.write(
        title=data.get("seo") or f"{title} | {site.SITE_NAME}",
        description=(
            data.get("desc")
            or pages.summary_of(data.get("body", ""))
            or f"{title} at Family Dentistry of Buckeye, Arizona."
        ),
        main=pages.inner_page(page, data, all_pages),
    )


def build_sitemap(paths):
    urls = "".join(f"  <url><loc>{site.SITE_URL}{path + '/' if path else ''}</loc></url>\n" for path in paths)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n',
        encoding="utf-8",
    )


def main():
    site.REVIEWS = load_json("reviews.json")
    all_pages = load_pages()

    build_home()
    for path, data in all_pages.items():
        build_inner(path, data, all_pages)
    build_sitemap(["", *all_pages])

    print(f"{len(all_pages) + 1} pages built")


if __name__ == "__main__":
    main()
