"""Small reusable pieces of HTML: buttons, icons, forms, link rows.

Each function returns an HTML string styled with Tailwind utility classes.
"""
from html import escape

import site_data as site

# Class lists shared by several components.
EYEBROW = "flex items-center gap-2 text-[.8rem] font-semibold tracking-[.13em] uppercase"
HEADING = "text-heading tracking-heading"
SECTION_HEADING = "text-section tracking-heading"
CARD_HEADING = "text-card tracking-tight"
TWO_COLUMNS = "grid gap-columns sm:grid-cols-2"
THREE_COLUMNS = "grid gap-5 sm:grid-cols-3"

BUTTON_BASE = (
    "relative isolate inline-flex items-center justify-center gap-2.5 overflow-hidden rounded-lg border "
    "px-5 py-3.5 text-[.975rem] leading-tight font-semibold no-underline "
    # Lifts on hover, presses on click
    "transition duration-200 hover:-translate-y-0.5 hover:shadow-lift active:translate-y-0 "
    # A band of light sweeps across on hover
    "before:absolute before:inset-0 before:-z-10 before:-translate-x-full before:bg-linear-110 "
    "before:from-transparent before:via-white/40 before:to-transparent hover:before:animate-shine"
)
BUTTON_COLORS = {
    "brand": "border-brand bg-brand text-white hover:border-navy hover:bg-navy",
    "outline": "border-[#9ab1bc] text-navy hover:border-brand hover:bg-white",
    "sand": "border-sand bg-sand text-navy hover:border-cream hover:bg-cream",
    "outline-light": "border-[#93aaaf] text-white hover:border-white hover:bg-white/10",
    "sky": "border-sky bg-sky text-navy hover:border-sand hover:bg-sand",
}

# Styles for article text stored in content.json, which has no classes of its own.
PROSE = (
    "max-w-[70ch] space-y-4.5 text-[1.1rem] leading-relaxed wrap-anywhere "
    "[&_h2]:text-section [&_h2]:tracking-heading "
    "[&_h3]:text-[2rem] [&_h3]:tracking-tight [&_h4]:text-[2rem] [&_h4]:tracking-tight "
    "[&_ul]:list-disc [&_ul]:pl-6 [&_ol]:list-decimal [&_ol]:pl-6 "
    "[&_a:not([class])]:text-brand [&_a:not([class])]:underline "
    # Questions and answers: the answer slides open
    "[&_details]:mb-0 [&_details]:border-b [&_details]:border-line [&_details]:py-4 [&_details_p]:mt-3 "
    "[&_summary]:list-item [&_summary]:list-none [&_summary]:font-semibold [&_summary:hover]:text-brand "
    "[&_details::details-content]:h-0 [&_details::details-content]:overflow-clip "
    "[&_details::details-content]:transition-[height,content-visibility] "
    "[&_details::details-content]:transition-discrete [&_details::details-content]:duration-300 "
    "[&_details[open]::details-content]:h-auto "
    # Scroll animations: text rises, headings slide in, pictures zoom in
    "*:data-[reveal=shown]:animate-fade-up "
    "[&>:is(h2,h3,h4)]:data-[reveal=shown]:animate-slide-right "
    "[&>img]:data-[reveal=shown]:animate-zoom-in"
)


def delay(position, step=120):
    """Class that makes the nth item of a group animate slightly after the one before."""
    return f"[--delay:{position * step}ms]"


def new_tab(external):
    return 'target="_blank" rel="noopener"' if external else ""


def icon(name, classes="size-[1.2em]"):
    # pathLength="1" lets the "draw" animation trace any shape, whatever its size.
    shapes = site.ICONS[name]
    for tag in ("<path ", "<circle ", "<rect "):
        shapes = shapes.replace(tag, f'{tag}pathLength="1" ')
    return f'''
        <svg class="flex-none {classes}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"
            stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            {shapes}
        </svg>'''


def button(label, href, color="brand", external=False, icon_name="", classes=""):
    return f'''
        <a class="{BUTTON_BASE} {BUTTON_COLORS[color]} {classes}" href="{escape(href)}" {new_tab(external)}>
            {icon(icon_name) if icon_name else ""}
            <span>{label}</span>
        </a>'''


def eyebrow(text):
    """The small label above a section heading, with a gold dash."""
    return f'<p class="{EYEBROW} mb-3 text-brand before:h-0.5 before:w-7 before:bg-gold">{text}</p>'


def caption(text, classes="text-brand"):
    return f'<p class="{EYEBROW} {classes}">{escape(text)}</p>'


def row_link(label, href, action="", external=False, current=False, on_dark=False):
    """A full-width link with a gold underline that draws itself on hover."""
    hover = "hover:text-white" if on_dark else "hover:text-brand aria-[current=page]:text-brand"
    return f'''
        <a class="relative flex justify-between gap-4 border-b border-line py-4 font-medium {hover}
            transition-[padding] duration-300 hover:pl-2 aria-[current=page]:underline
            after:absolute after:inset-x-0 after:-bottom-px after:h-0.5 after:origin-left after:scale-x-0
            after:bg-gold after:transition after:duration-300 hover:after:scale-x-100 focus-visible:after:scale-x-100"
            href="{escape(href)}" {new_tab(external)} {'aria-current="page"' if current else ""}>
            <span>{escape(label)}</span>
            {f'<span class="text-[.9rem]">{action}</span>' if action else ""}
        </a>'''


def hours_table():
    rows = "".join(
        f'''
        <tr class="align-top">
            <th class="py-1 pr-4 text-left font-medium" scope="row">{day}</th>
            <td class="py-1">{time}</td>
        </tr>'''
        for day, time in site.HOURS
    )
    return f"<table><tbody>{rows}</tbody></table>"


# --- Forms -----------------------------------------------------------------

FIELD = (
    "w-full min-w-0 rounded-md border border-[#a9bdc5] bg-white px-3 py-2.5 text-base text-navy "
    "transition focus:border-brand focus:ring-3 focus:ring-[#83afc1]/40"
)
WIDE = "col-span-full"


def labeled(label, control, classes=""):
    return f'<label class="grid content-start gap-1 text-[.94rem] font-medium {classes}">{label} {control}</label>'


def text_field(label, name, kind="text", max_length=100, autocomplete="", classes=""):
    hint = f'autocomplete="{autocomplete}"' if autocomplete else ""
    control = f'<input class="{FIELD}" name="{name}" type="{kind}" required maxlength="{max_length}" {hint}>'
    return labeled(label, control, classes)


def select_field(label, name, options, classes=""):
    choices = "".join(f"<option>{option}</option>" for option in options)
    return labeled(label, f'<select class="{FIELD}" name="{name}">{choices}</select>', classes)


def message_field():
    control = f'<textarea class="{FIELD} resize-y" name="message" rows="3" maxlength="3000"></textarea>'
    return labeled("Message", control, WIDE)


def form(page, kind, extra_fields="", submit_label="Send message", on_dark=False):
    """A form handled by send.php. The hidden "website" field traps spam bots."""
    note_color = "text-foam" if on_dark else "text-muted"
    return f'''
        <form class="relative grid gap-4 xs:grid-cols-2 {"shown:animate-slide-left" if on_dark else ""}"
            method="post" action="{page.root}send.php" data-reveal>
            <input type="hidden" name="form" value="{kind}">
            <input class="absolute -left-[10000px] w-px" name="website" tabindex="-1" autocomplete="off"
                aria-hidden="true">
            {text_field("Name", "name", autocomplete="name")}
            {text_field("Phone", "phone", "tel", 30, "tel")}
            {text_field("Email", "email", "email", 150, "email", WIDE)}
            {extra_fields}
            <p class="{WIDE} text-[.85rem] {note_color}">
                Please do not submit any Protected Health Information (PHI).
            </p>
            <button class="{BUTTON_BASE} {BUTTON_COLORS["sky" if on_dark else "brand"]} {WIDE} justify-self-start"
                type="submit">
                <span>{submit_label}</span>
            </button>
        </form>'''
