"""Cedarwharf Construction application entrypoint."""

import reflex as rx

from cedarwharf.mode import STATIC
from cedarwharf.page import index


def _asset_css() -> str:
    photo = rx.asset("background.webp")
    regular = rx.asset("fonts/barlow-400.woff2")
    semibold = rx.asset("fonts/barlow-600.woff2")
    condensed = rx.asset("fonts/barlow-condensed-600.woff2")
    condensed_bold = rx.asset("fonts/barlow-condensed-700.woff2")
    return f"""
:root {{
  --site-photo: url("{photo}");
}}
@font-face {{
  font-family: "Barlow";
  font-style: normal;
  font-weight: 400;
  font-display: swap;
  src: url("{regular}") format("woff2");
}}
@font-face {{
  font-family: "Barlow";
  font-style: normal;
  font-weight: 600;
  font-display: swap;
  src: url("{semibold}") format("woff2");
}}
@font-face {{
  font-family: "Barlow Condensed";
  font-style: normal;
  font-weight: 600;
  font-display: swap;
  src: url("{condensed}") format("woff2");
}}
@font-face {{
  font-family: "Barlow Condensed";
  font-style: normal;
  font-weight: 700;
  font-display: swap;
  src: url("{condensed_bold}") format("woff2");
}}
"""


_icon = rx.asset("favicon.svg")

app = rx.App(
    stylesheets=["/styles.css"],
    html_lang="en",
    enable_state=not STATIC,
    head_components=[
        rx.el.link(rel="icon", href=_icon, type="image/svg+xml"),
        rx.el.meta(name="theme-color", content="#111111"),
        rx.el.meta(name="robots", content="noindex"),
        rx.el.style(_asset_css()),
    ],
)

app.add_page(
    index,
    route="/",
    title="Cedarwharf Construction — Seattle general contractor",
    description=(
        "Preview site for Cedarwharf Construction, a fictional Seattle general "
        "contractor. Remodels, additions, decks, and small commercial work."
    ),
)
