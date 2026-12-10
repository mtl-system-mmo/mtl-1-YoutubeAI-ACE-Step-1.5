"""Studio layout: a two-panel "Create" page modelled on acemusic.ai/create.

Builds the same component sections as the classic layout (so every event
handler keeps working) but arranges them as:

  ┌ ACE Studio ───────────────────────────────────────────┐
  │ [ Create ] [ Settings & Models ] [ Training ]          │
  │ ┌ Create panel ───────┐ ┌ Your tracks ───────────────┐ │
  │ │ mode, prompt,       │ │ generated songs, batch     │ │
  │ │ lyrics, Create btn  │ │ navigation, details        │ │
  │ └─────────────────────┘ └────────────────────────────┘ │
  └────────────────────────────────────────────────────────┘
"""

import os
from typing import Any, Callable

import gradio as gr

from acestep.ui.gradio.i18n import t

UI_LAYOUT_ENV = "ACESTEP_UI_LAYOUT"
LAYOUT_STUDIO = "studio"
LAYOUT_CLASSIC = "classic"

TAB_CREATE = "studio-create"
TAB_SETTINGS = "studio-settings"
TAB_TRAINING = "studio-training"


def resolve_ui_layout(environ: dict[str, str] | None = None) -> str:
    """Return the UI layout name from ``ACESTEP_UI_LAYOUT``.

    Args:
        environ: Mapping to read from; defaults to ``os.environ``.

    Returns:
        ``"classic"`` when explicitly requested, otherwise ``"studio"``.
    """
    env = os.environ if environ is None else environ
    value = (env.get(UI_LAYOUT_ENV) or "").strip().lower()
    return LAYOUT_CLASSIC if value == LAYOUT_CLASSIC else LAYOUT_STUDIO


def initial_tab_id(service_pre_initialized: bool) -> str:
    """Open Settings first when the models still need loading, else Create."""
    return TAB_CREATE if service_pre_initialized else TAB_SETTINGS


def _build_topbar() -> None:
    """Render the compact title bar."""
    gr.HTML(
        f"""
        <div class="studio-topbar">
            <h1>{t("studio.title")}</h1>
            <span>{t("studio.subtitle")}</span>
        </div>
        """
    )


def build_studio_layout(
    builders: dict[str, Callable[[], dict[str, Any]]],
    service_pre_initialized: bool,
    service_mode: bool,
) -> dict[str, dict[str, Any]]:
    """Arrange the UI sections into the studio layout.

    Args:
        builders: Zero-arg callables keyed ``settings``, ``generation``,
            ``results`` and ``training``; each creates its section in the
            current Gradio context and returns the component map.
        service_pre_initialized: Whether models were loaded at startup.
        service_mode: Whether the server runs in locked service mode.

    Returns:
        Component maps keyed like ``builders``, plus the results wrapper
        stored under ``generation["results_wrapper"]``.
    """
    _build_topbar()
    sections: dict[str, dict[str, Any]] = {}
    with gr.Tabs(
        selected=initial_tab_id(service_pre_initialized), elem_classes=["studio-tabs"]
    ):
        with gr.Tab(t("studio.tab_create"), id=TAB_CREATE):
            with gr.Row(equal_height=False):
                with gr.Column(scale=5, min_width=360, elem_classes=["studio-create-panel"]):
                    gr.HTML(f'<div class="studio-panel-title">{t("studio.create_title")}</div>')
                    if not service_pre_initialized:
                        gr.HTML(f'<div class="studio-panel-hint">{t("studio.load_hint")}</div>')
                    sections["generation"] = builders["generation"]()
                with gr.Column(scale=7, min_width=420, elem_classes=["studio-library-panel"]):
                    gr.HTML(f'<div class="studio-panel-title">{t("studio.tracks_title")}</div>')
                    with gr.Column(visible=True) as results_wrapper:
                        sections["results"] = builders["results"]()
                    sections["generation"]["results_wrapper"] = results_wrapper
        with gr.Tab(t("studio.tab_settings"), id=TAB_SETTINGS):
            sections["settings"] = builders["settings"]()
            # The Settings tab is the accordion's only content, so keep it expanded.
            accordion = sections["settings"].get("advanced_settings_accordion")
            if accordion is not None:
                accordion.open = True
        with gr.Tab(t("training.tab_title"), id=TAB_TRAINING, visible=not service_mode):
            sections["training"] = builders["training"]()
    return sections
