"""Cedarwharf Construction application entrypoint."""

import reflex as rx

from cedarwharf.page import index
from cedarwharf.state import SiteState

app = rx.App(
    stylesheets=["/styles.css"],
    html_lang="en",
    head_components=[
        rx.el.link(rel="icon", href="/favicon.svg", type="image/svg+xml"),
        rx.el.meta(name="theme-color", content="#111111"),
        rx.el.meta(name="robots", content="noindex"),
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
    on_load=SiteState.arm_gallery,
)
