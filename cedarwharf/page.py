"""Single scrolling page for the Cedarwharf preview."""

import reflex as rx

from cedarwharf.copy import (
    BUDGETS,
    BUSINESS,
    FACTS,
    FORM_NOTE,
    FOOTER_NOTE,
    GALLERY,
    HERO,
    NEIGHBORHOODS,
    PROJECT_TYPES,
    PROJECTS,
    REASONS,
    REVIEWS,
    SERVICES,
    TIMELINES,
)
from cedarwharf.state import SiteState


def _jump(href: str):
    """Scroll to an on-page target, then close the mobile menu.

    The menu state update re-renders the link, which can cancel the browser's
    own hash navigation. Scrolling in the click handler runs first.
    """
    target = href[1:] if href.startswith("#") else ""
    events = []
    if target:
        events.append(
            rx.call_script(
                "(() => {"
                f"const id = {target!r};"
                "if (id === 'top') { window.scrollTo({top: 0, behavior: 'smooth'}); return; }"
                "const el = document.getElementById(id);"
                "if (el) el.scrollIntoView({behavior: 'smooth', block: 'start'});"
                "})()"
            )
        )
    events.append(SiteState.close_menu)
    return events


def _nav_link(label: str, href: str) -> rx.Component:
    return rx.el.a(
        label,
        href=href,
        class_name="nav-link",
        on_click=_jump(href),
    )


def _chevron(points_left: bool) -> rx.Component:
    path = "M14 6 L8 12 L14 18" if points_left else "M10 6 L16 12 L10 18"
    return rx.el.svg(
        rx.el.path(
            d=path,
            fill="none",
            stroke="currentColor",
            stroke_width="2.2",
            stroke_linecap="square",
        ),
        view_box="0 0 24 24",
        width="22",
        height="22",
        aria_hidden="true",
        class_name="chevron",
    )


def _btn(label: str, href: str, kind: str = "primary") -> rx.Component:
    return rx.el.a(
        label,
        href=href,
        class_name=f"btn btn-{kind}",
        on_click=_jump(href),
    )


def _field(label: str, name: str, **props) -> rx.Component:
    return rx.el.label(
        rx.el.span(
            label,
            rx.el.span(" *", class_name="req"),
            class_name="field-name",
        ),
        rx.el.input(name=name, class_name="field", required=True, **props),
        class_name="field-label",
    )


def _select(label: str, name: str, placeholder: str, options: list[str]) -> rx.Component:
    return rx.el.label(
        rx.el.span(
            label,
            rx.el.span(" *", class_name="req"),
            class_name="field-name",
        ),
        rx.el.select(
            rx.el.option(placeholder, value=""),
            *[rx.el.option(option, value=option) for option in options],
            name=name,
            class_name="field field-select",
            required=True,
            default_value="",
        ),
        class_name="field-label",
    )


def header() -> rx.Component:
    return rx.el.header(
        rx.el.div(
            rx.el.a(
                BUSINESS["phone_display"],
                href=f"tel:{BUSINESS['phone_tel']}",
                class_name="util-link",
            ),
            rx.el.span(BUSINESS["hours"], class_name="util-hours"),
            rx.el.span(BUSINESS["region"]),
            class_name="util",
        ),
        rx.el.div(
            rx.el.a(
                rx.el.span(BUSINESS["mark"], class_name="logo-mark", aria_hidden="true"),
                rx.el.span(
                    rx.el.span(BUSINESS["short"], class_name="logo-name"),
                    rx.el.span(BUSINESS["trade"], class_name="logo-trade"),
                    class_name="logo-words",
                ),
                href="#top",
                class_name="logo",
                on_click=_jump("#top"),
            ),
            rx.el.nav(
                _nav_link("Services", "#services"),
                _nav_link("Work", "#work"),
                _nav_link("Previous work", "#gallery"),
                _nav_link("Reviews", "#reviews"),
                _nav_link("Area", "#area"),
                class_name=rx.cond(
                    SiteState.menu_open,
                    "nav-links is-open",
                    "nav-links",
                ),
                aria_label="Page sections",
            ),
            rx.el.div(
                _btn("Quote", "#quote", "primary btn-small"),
                rx.el.button(
                    rx.el.span(class_name="burger-line"),
                    rx.el.span(class_name="burger-line"),
                    rx.el.span(class_name="burger-line"),
                    type="button",
                    class_name="nav-toggle",
                    aria_label="Open menu",
                    aria_expanded=SiteState.menu_open,
                    on_click=SiteState.toggle_menu,
                ),
                class_name="nav-actions",
            ),
            class_name="nav",
        ),
        class_name="site-header",
        id="top",
    )


def hero() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(HERO["eyebrow"], class_name="eyebrow"),
                rx.el.h1(
                    rx.el.span(HERO["title_lead"], class_name="h1-line"),
                    rx.el.span(HERO["title_accent"], class_name="h1-line h1-accent"),
                ),
                rx.el.p(HERO["sub"], class_name="hero-sub"),
                rx.el.div(
                    _btn("Request a quote", "#quote", "primary"),
                    _btn(f"Call {BUSINESS['phone_display']}", f"tel:{BUSINESS['phone_tel']}", "ghost"),
                    class_name="hero-actions",
                ),
                class_name="panel hero-copy",
            ),
            rx.el.ul(
                *[
                    rx.el.li(
                        rx.el.span(number, class_name="fact-num"),
                        rx.el.span(
                            rx.el.span(title, class_name="fact-title"),
                            rx.el.span(body, class_name="fact-body"),
                        ),
                    )
                    for number, title, body in FACTS
                ],
                class_name="hero-facts",
            ),
            class_name="hero-grid",
        ),
        class_name="hero",
        aria_label="Introduction",
    )


def _section_heading(number: str, kicker: str, title: str, lede: str) -> rx.Component:
    return rx.el.div(
        rx.el.p(
            rx.el.span(number, class_name="section-num"),
            kicker,
            class_name="section-kicker",
        ),
        rx.el.h2(title, class_name="section-title"),
        rx.el.p(lede, class_name="lede"),
    )


def services() -> rx.Component:
    return rx.el.section(
        _section_heading(
            "01",
            "Services",
            "What we build",
            "Most of the work is houses. Some of it is a tenant space or a shop office. If it needs a permit and a crew, ask.",
        ),
        rx.el.div(
            *[
                rx.el.article(
                    rx.el.span(f"{index:02d}", class_name="service-num"),
                    rx.el.h3(item["title"]),
                    rx.el.p(item["body"]),
                    class_name="service-card",
                )
                for index, item in enumerate(SERVICES, start=1)
            ],
            class_name="service-grid",
        ),
        id="services",
        class_name="panel",
    )


def work() -> rx.Component:
    return rx.el.section(
        _section_heading(
            "02",
            "Featured work",
            "Jobs in this tone",
            "Sample projects for this preview, so you can see how a finished job would read. Swap in your own.",
        ),
        rx.el.div(
            rx.el.div(
                *[
                    rx.el.article(
                        rx.el.p(item["where"], class_name="project-where"),
                        rx.el.h3(item["title"]),
                        rx.el.p(item["body"]),
                        class_name="project-card",
                    )
                    for item in PROJECTS
                ],
                class_name="project-list",
            ),
            rx.el.aside(
                rx.el.h3("Why crews hire a lead like this", class_name="aside-title"),
                *[
                    rx.el.div(
                        rx.el.span(class_name="reason-mark", aria_hidden="true"),
                        rx.el.div(
                            rx.el.h4(item["title"]),
                            rx.el.p(item["body"]),
                        ),
                        class_name="reason",
                    )
                    for item in REASONS
                ],
                rx.el.p(
                    "Put your Washington contractor registration and insurance carrier here.",
                    class_name="fine",
                ),
                class_name="why-card",
            ),
            class_name="work-layout",
        ),
        id="work",
        class_name="panel",
    )


def gallery() -> rx.Component:
    return rx.el.section(
        _section_heading(
            "03",
            "Gallery",
            "Previous work",
            "Sample photos for this preview, standing in for finished jobs. Swap the files and captions in one list when the real pictures are ready.",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    *[
                        rx.el.img(
                            src=photo["src"],
                            alt=photo["alt"],
                            class_name="gal-slide",
                        )
                        for photo in GALLERY
                    ],
                    class_name="gal-track",
                    style={"transform": SiteState.gallery_offset},
                ),
                rx.el.button(
                    type="button",
                    class_name="gal-open",
                    id="gallery-stage",
                    aria_label="Open larger photo",
                    on_click=SiteState.open_lightbox,
                ),
                class_name="gal-viewport",
            ),
            rx.el.button(
                _chevron(True),
                type="button",
                id="gallery-prev",
                class_name="gal-arrow gal-prev",
                aria_label="Previous photo",
                on_click=SiteState.gallery_prev,
            ),
            rx.el.button(
                _chevron(False),
                type="button",
                id="gallery-next",
                class_name="gal-arrow gal-next",
                aria_label="Next photo",
                on_click=SiteState.gallery_next,
            ),
            class_name="gal-frame",
        ),
        rx.el.div(
            rx.el.p(SiteState.gallery_caption, class_name="gal-caption"),
            rx.el.p(SiteState.gallery_count, class_name="gal-count"),
            class_name="gal-meta",
        ),
        rx.el.div(
            *[
                rx.el.button(
                    rx.el.img(src=photo["src"], alt="", class_name="gal-thumb-img"),
                    type="button",
                    class_name=rx.cond(
                        SiteState.gallery_index == index,
                        "gal-thumb is-on",
                        "gal-thumb",
                    ),
                    aria_label=photo["caption"],
                    on_click=SiteState.show_photo(index),
                )
                for index, photo in enumerate(GALLERY)
            ],
            class_name="gal-thumbs",
            role="tablist",
            aria_label="Choose a photo",
        ),
        id="gallery",
        class_name="panel",
    )


def reviews() -> rx.Component:
    return rx.el.section(
        _section_heading(
            "04",
            "Reviews",
            "How the work gets described",
            "Sample comments for this preview. They are not quotes from real customers.",
        ),
        rx.el.div(
            *[
                rx.el.figure(
                    rx.el.blockquote(rx.el.p(item["quote"])),
                    rx.el.figcaption(
                        rx.el.span(item["name"], class_name="review-name"),
                        rx.el.span(item["where"], class_name="review-where"),
                    ),
                    class_name="review",
                )
                for item in REVIEWS
            ],
            class_name="review-grid",
        ),
        id="reviews",
        class_name="panel",
    )


def area() -> rx.Component:
    return rx.el.section(
        _section_heading(
            "05",
            "Service area",
            "Seattle and close-in",
            "The shop in this preview sits in SODO. The crew works Seattle and neighborhoods a short drive away. Farther out, ask.",
        ),
        rx.el.ul(
            *[rx.el.li(name, class_name="chip") for name in NEIGHBORHOODS],
            class_name="chips",
        ),
        id="area",
        class_name="panel",
    )


def _quote_form() -> rx.Component:
    return rx.el.form(
        rx.cond(
            SiteState.error != "",
            rx.el.p(SiteState.error, class_name="form-error", role="alert"),
        ),
        rx.el.div(
            _field("Name", "name", type="text", auto_complete="name", max_length=80),
            _field("Phone", "phone", type="tel", auto_complete="tel", max_length=30),
            _field(
                "Email",
                "email",
                type="email",
                auto_complete="email",
                max_length=120,
            ),
            _select("Project type", "project_type", "Select a project type", PROJECT_TYPES),
            _field(
                "Address or neighborhood",
                "neighborhood",
                type="text",
                auto_complete="street-address",
                max_length=120,
            ),
            _select("Budget range", "budget", "Select a budget", BUDGETS),
            rx.el.div(
                _select("Timeline", "timeline", "Select a timeline", TIMELINES),
                class_name="span-2",
            ),
            rx.el.label(
                rx.el.span(
                    "Project description",
                    rx.el.span(" *", class_name="req"),
                    class_name="field-name",
                ),
                rx.el.textarea(
                    name="description",
                    class_name="field field-area",
                    required=True,
                    rows="5",
                    min_length=8,
                    max_length=2000,
                    placeholder="What needs to happen, and what is already decided?",
                ),
                class_name="field-label span-2",
            ),
            class_name="form-grid",
        ),
        rx.el.p(FORM_NOTE, class_name="form-note"),
        rx.el.button(
            "Request a quote",
            type="submit",
            class_name="btn btn-primary btn-block",
        ),
        class_name="quote-form",
        no_validate=True,
        on_submit=SiteState.submit_quote,
    )


def _confirmation() -> rx.Component:
    return rx.el.div(
        rx.el.p("Request received", class_name="eyebrow"),
        rx.el.p(SiteState.thanks, class_name="confirm-copy", role="status"),
        rx.el.button(
            "Write another note",
            type="button",
            class_name="btn btn-ghost",
            on_click=SiteState.reset_quote,
        ),
        class_name="confirm",
    )


def quote() -> rx.Component:
    return rx.el.section(
        _section_heading(
            "06",
            "Request a quote",
            "Tell us the job",
            "Share the neighborhood, the rough budget, and what you want done. A real site would put this in front of the estimator. This one stops on the page.",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Call if the job is already moving. The form is for everything else.",
                    class_name="lede lede-tight",
                ),
                rx.el.a(
                    BUSINESS["phone_display"],
                    href=f"tel:{BUSINESS['phone_tel']}",
                    class_name="contact-phone",
                ),
                rx.el.a(
                    BUSINESS["email"],
                    href=f"mailto:{BUSINESS['email']}",
                    class_name="contact-email",
                ),
                rx.el.p(
                    f"{BUSINESS['street']}",
                    rx.el.br(),
                    BUSINESS["city_line"],
                    class_name="contact-address",
                ),
                class_name="quote-aside",
            ),
            rx.cond(SiteState.submitted, _confirmation(), _quote_form()),
            class_name="quote-layout",
        ),
        id="quote",
        class_name="panel",
    )


def footer() -> rx.Component:
    return rx.el.footer(
        rx.el.div(
            rx.el.div(
                rx.el.p(BUSINESS["name"], class_name="footer-name"),
                rx.el.p(
                    "General contracting for Seattle houses and small commercial jobs.",
                    class_name="fine",
                ),
            ),
            rx.el.div(
                rx.el.p("Contact", class_name="footer-label"),
                rx.el.a(
                    BUSINESS["phone_display"],
                    href=f"tel:{BUSINESS['phone_tel']}",
                ),
                rx.el.a(
                    BUSINESS["email"],
                    href=f"mailto:{BUSINESS['email']}",
                ),
                rx.el.p(
                    f"{BUSINESS['street']}, {BUSINESS['city_line']}",
                    class_name="fine",
                ),
                rx.el.p(BUSINESS["hours"], class_name="fine"),
            ),
            rx.el.div(
                rx.el.p("On this page", class_name="footer-label"),
                _nav_link("Services", "#services"),
                _nav_link("Work", "#work"),
                _nav_link("Previous work", "#gallery"),
                _nav_link("Reviews", "#reviews"),
                _nav_link("Service area", "#area"),
                _nav_link("Request a quote", "#quote"),
            ),
            class_name="footer-grid",
        ),
        rx.el.p(FOOTER_NOTE, class_name="footer-note"),
        class_name="site-footer",
    )


def index() -> rx.Component:
    return rx.el.div(
        rx.el.a("Skip to content", href="#main", class_name="skip"),
        rx.el.div(
            rx.el.div(class_name="site-bg-photo"),
            rx.el.div(class_name="site-bg-shade"),
            class_name="site-bg",
            aria_hidden="true",
        ),
        rx.el.div(
            header(),
            rx.el.main(
                hero(),
                services(),
                work(),
                gallery(),
                reviews(),
                area(),
                quote(),
                id="main",
                class_name="stack",
            ),
            footer(),
            _lightbox(),
            class_name="page",
        ),
        class_name="shell",
    )


def _lightbox() -> rx.Component:
    return rx.cond(
        SiteState.lightbox_open,
        rx.el.div(
            rx.el.button(
                type="button",
                class_name="lb-backdrop",
                aria_label="Close photo",
                on_click=SiteState.close_lightbox,
            ),
            rx.el.div(
                rx.el.button(
                    _chevron(True),
                    type="button",
                    id="lightbox-prev",
                    class_name="gal-arrow lb-prev",
                    aria_label="Previous photo",
                    on_click=SiteState.gallery_prev,
                ),
                rx.el.figure(
                    rx.el.img(
                        src=SiteState.gallery_src,
                        alt=SiteState.gallery_alt,
                        id="lightbox-stage",
                        class_name="lb-img",
                    ),
                    rx.el.figcaption(
                        rx.el.span(SiteState.gallery_caption),
                        rx.el.span(SiteState.gallery_count, class_name="gal-count"),
                        class_name="lb-cap",
                    ),
                    class_name="lb-figure",
                ),
                rx.el.button(
                    _chevron(False),
                    type="button",
                    id="lightbox-next",
                    class_name="gal-arrow lb-next",
                    aria_label="Next photo",
                    on_click=SiteState.gallery_next,
                ),
                rx.el.button(
                    "Close",
                    type="button",
                    id="lightbox-close",
                    class_name="lb-x",
                    aria_label="Close",
                    on_click=SiteState.close_lightbox,
                ),
                class_name="lb-ui",
                role="dialog",
                aria_modal="true",
                aria_label="Photo",
            ),
            class_name="lightbox",
        ),
    )
