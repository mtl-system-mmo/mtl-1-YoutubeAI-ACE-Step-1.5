"""Dark "studio" theme for the Gradio UI, in the style of Apple's dark mode.

Holds only presentation: a Gradio theme object, extra CSS, and a small head
script that forces dark mode. No components or event wiring live here.

Design rules (macOS / iOS dark mode):
  * one black canvas, cards in two grey steps, hairline separators;
  * the system font stack, 15px body text, high-contrast labels;
  * a single blue accent for anything you can press;
  * one radius scale: cards 16px, fields and buttons 10px, pills fully round.
"""

import gradio as gr

# Apple system colours (dark appearance).
STUDIO_ACCENT = "#0a84ff"  # systemBlue
STUDIO_ACCENT_HOVER = "#409cff"
BG_CANVAS = "#000000"  # systemBackground
BG_CARD = "#1c1c1e"  # secondarySystemBackground
BG_FIELD = "#2c2c2e"  # tertiarySystemBackground
BG_FIELD_HOVER = "#3a3a3c"
SEPARATOR = "#38383a"
TEXT_PRIMARY = "#f5f5f7"
TEXT_SECONDARY = "#a1a1a6"

FONT_STACK = [
    "-apple-system",
    "BlinkMacSystemFont",
    "SF Pro Text",
    "Segoe UI Variable Text",
    "Segoe UI",
    "Inter",
    "Helvetica Neue",
    "Arial",
    "sans-serif",
]

RADIUS_CARD = "16px"
RADIUS_CONTROL = "10px"


def build_studio_theme() -> gr.themes.Base:
    """Return an Apple-style dark theme with a single blue accent."""
    theme = gr.themes.Base(
        primary_hue=gr.themes.colors.blue,
        secondary_hue=gr.themes.colors.blue,
        neutral_hue=gr.themes.colors.zinc,
        font=FONT_STACK,
    )
    # Same values for light and dark so the page looks identical either way.
    palette = {
        "body_background_fill": BG_CANVAS,
        "background_fill_primary": BG_CARD,
        "background_fill_secondary": BG_FIELD,
        "block_background_fill": BG_CARD,
        "block_border_color": SEPARATOR,
        "border_color_primary": SEPARATOR,
        "border_color_accent": STUDIO_ACCENT,
        "input_background_fill": BG_FIELD,
        "input_background_fill_focus": BG_FIELD,
        "input_border_color": "transparent",
        "input_border_color_focus": STUDIO_ACCENT,
        "body_text_color": TEXT_PRIMARY,
        "body_text_color_subdued": TEXT_SECONDARY,
        "block_label_text_color": TEXT_SECONDARY,
        "block_title_text_color": TEXT_PRIMARY,
        "block_info_text_color": TEXT_SECONDARY,
        "block_title_background_fill": "transparent",
        "block_label_background_fill": "transparent",
        "button_primary_background_fill": STUDIO_ACCENT,
        "button_primary_background_fill_hover": STUDIO_ACCENT_HOVER,
        "button_primary_text_color": "#ffffff",
        "button_primary_border_color": "transparent",
        "button_secondary_background_fill": BG_FIELD,
        "button_secondary_background_fill_hover": BG_FIELD_HOVER,
        "button_secondary_text_color": TEXT_PRIMARY,
        "button_secondary_border_color": "transparent",
        "slider_color": STUDIO_ACCENT,
        "checkbox_background_color": BG_FIELD,
        "checkbox_background_color_selected": STUDIO_ACCENT,
        "checkbox_border_color": "#545458",
        "checkbox_border_color_selected": STUDIO_ACCENT,
        "checkbox_label_background_fill": "transparent",
        "checkbox_label_background_fill_hover": "transparent",
        "checkbox_label_background_fill_selected": "transparent",
        "color_accent": STUDIO_ACCENT,
        "color_accent_soft": "rgba(10, 132, 255, 0.18)",
        "link_text_color": STUDIO_ACCENT,
    }
    settings = {}
    for key, value in palette.items():
        settings[key] = value
        if hasattr(theme, f"{key}_dark"):
            settings[f"{key}_dark"] = value
    return theme.set(
        block_radius=RADIUS_CARD,
        container_radius=RADIUS_CARD,
        input_radius=RADIUS_CONTROL,
        button_large_radius="12px",
        button_small_radius=RADIUS_CONTROL,
        checkbox_border_radius="6px",
        block_title_padding="0",
        block_label_padding="0",
        block_shadow="none",
        block_border_width="0px",
        input_shadow="none",
        input_shadow_focus="0 0 0 3px rgba(10, 132, 255, 0.35)",
        button_primary_shadow="none",
        button_secondary_shadow="none",
        layout_gap="12px",
        **settings,
    )


# Forces Gradio's dark class so built-in components (audio player, dropdown
# menus) pick their dark variants and match the theme above.
STUDIO_HEAD = """
<script>
(function () {
  function forceDark() {
    document.documentElement.classList.add('dark');
    if (document.body) document.body.classList.add('dark');
  }
  forceDark();
  document.addEventListener('DOMContentLoaded', forceDark);
})();
</script>
"""

STUDIO_CSS = """
.gradio-container {
  max-width: 1600px !important; margin: 0 auto !important;
  font-size: 15px; -webkit-font-smoothing: antialiased; letter-spacing: -0.005em;
}

/* ---- Title bar ---- */
.studio-topbar { display: flex; align-items: baseline; gap: 12px; padding: 10px 4px 4px; }
.studio-topbar h1 { font-size: 1.75rem; font-weight: 700; margin: 0; letter-spacing: -0.02em; color: #f5f5f7; }
.studio-topbar span { color: #a1a1a6; font-size: 0.95rem; }

/* ---- Top tabs: one segmented control ---- */
.studio-tabs > .tab-wrapper { border: none !important; margin-bottom: 8px; }
.studio-tabs .tab-container {
  display: inline-flex !important; gap: 2px; padding: 3px; border: none !important;
  background: #1c1c1e; border-radius: 12px; width: auto !important;
}
.studio-tabs button[role="tab"] {
  border-radius: 9px !important; padding: 7px 18px !important; border: none !important;
  color: #a1a1a6 !important; font-weight: 500 !important; font-size: 0.95rem !important;
  background: transparent !important;
}
.studio-tabs button[role="tab"]:hover { color: #f5f5f7 !important; }
.studio-tabs button[role="tab"].selected, .studio-tabs button[role="tab"][aria-selected="true"] {
  background: #3a3a3c !important; color: #ffffff !important;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.4);
}
.studio-tabs button[role="tab"]::after { display: none !important; }

/* ---- Two cards: Create (left) and Your tracks (right) ---- */
.studio-create-panel, .studio-library-panel {
  background: #1c1c1e !important; border: none !important;
  border-radius: 20px !important; padding: 18px !important; gap: 12px !important;
}
.studio-create-panel { align-self: flex-start; }
.studio-panel-title { font-size: 1.3rem; font-weight: 700; letter-spacing: -0.015em; margin: 0 2px 2px; color: #f5f5f7; }
.studio-panel-hint {
  color: #a1a1a6; font-size: 0.9rem; margin: 0 2px 4px; padding: 10px 12px;
  background: rgba(10, 132, 255, 0.12); border-radius: 10px;
}

/* Grouped controls read as one inset card with hairline separators */
.studio-create-panel .gr-group, .studio-library-panel .gr-group,
.studio-create-panel .styler, .studio-library-panel .styler {
  border-radius: 14px !important; overflow: hidden; border: none !important;
}
/* Every block inside a card: no frame, no fill of its own */
.studio-create-panel .block, .studio-library-panel .block,
.studio-create-panel .form, .studio-library-panel .form {
  border: none !important; box-shadow: none !important; background: transparent !important;
}
/* Sections (accordions) and grouped rows sit on one raised inset card */
.studio-create-panel .block:has(> button.label-wrap),
.studio-library-panel .block:has(> button.label-wrap) {
  background: #242426 !important; border-radius: 14px !important; padding: 2px 14px 10px !important;
}
.studio-create-panel .gr-group > .styler, .studio-library-panel .gr-group > .styler {
  background: #38383a !important; gap: 1px !important;
}
.studio-create-panel .gr-group .block, .studio-library-panel .gr-group .block,
.studio-create-panel .gr-group .form, .studio-library-panel .gr-group .form {
  background: #242426 !important;
}
.studio-create-panel .gr-group .row, .studio-create-panel .gr-group .column,
.studio-library-panel .gr-group .row, .studio-library-panel .gr-group .column {
  background: #242426 !important;
}
.gradio-container .help-inline-container { background: transparent !important; }

/* ---- Field labels: quiet, legible, sentence-style ---- */
.gradio-container span[data-testid="block-info"], .gradio-container .block-title {
  background: none !important; color: #a1a1a6 !important; font-weight: 600 !important;
  font-size: 0.82rem !important; padding: 0 !important; letter-spacing: 0.01em;
}
.gradio-container .block-info, .gradio-container [data-testid="block-info"] + div { font-size: 0.85rem; }

/* ---- Inputs ---- */
.gradio-container textarea, .gradio-container input[type="text"],
.gradio-container input[type="number"], .gradio-container .wrap-inner {
  border-radius: 10px !important; font-size: 0.95rem !important; line-height: 1.45 !important;
}
.gradio-container textarea::placeholder, .gradio-container input::placeholder { color: #6e6e73 !important; }

/* ---- Radio groups as segmented controls (e.g. Generation Mode) ---- */
.gradio-container fieldset .wrap:has(> label > input[type="radio"]) {
  display: inline-flex !important; flex-wrap: wrap; gap: 2px !important; padding: 3px;
  background: #2c2c2e; border-radius: 10px;
}
.gradio-container fieldset label:has(> input[type="radio"]) {
  background: transparent !important; border: none !important; border-radius: 8px !important;
  padding: 6px 14px !important; color: #d1d1d6 !important; font-weight: 500 !important;
  box-shadow: none !important; min-height: 0 !important;
}
.gradio-container fieldset label:has(> input[type="radio"]) > input { display: none !important; }
.gradio-container fieldset label.selected:has(> input[type="radio"]) {
  background: #636366 !important; color: #ffffff !important; box-shadow: 0 1px 3px rgba(0, 0, 0, 0.35) !important;
}

/* ---- Buttons ---- */
.gradio-container button { font-weight: 600 !important; transition: background-color .15s ease, opacity .15s ease; }
.gradio-container button.sm { border-radius: 10px !important; min-height: 34px; }
.gradio-container button.lg, .gradio-container button.md { border-radius: 12px !important; }
.gradio-container button:disabled, .gradio-container button[disabled] { opacity: 0.35 !important; }
/* The Create button: the only filled, full-width call to action */
.studio-create-panel button.primary.lg {
  min-height: 50px; font-size: 1.05rem !important; border-radius: 14px !important;
}
/* Secondary actions (tracks list, side buttons like "random example"): tinted, not filled */
.studio-library-panel button.primary, .gradio-container .icon-btn-wrap button.primary {
  background: rgba(10, 132, 255, 0.16) !important; color: #4da3ff !important;
}
.studio-library-panel button.primary:hover, .gradio-container .icon-btn-wrap button.primary:hover { background: rgba(10, 132, 255, 0.26) !important; }

/* ---- Accordions as section headers ---- */
.gradio-container .label-wrap { padding: 10px 4px !important; }
.gradio-container .label-wrap span { font-weight: 600; font-size: 0.98rem; color: #f5f5f7; }
.gradio-container .label-wrap .icon { color: #a1a1a6 !important; }

/* ---- Help "?" buttons: small, round, quiet ---- */
.gradio-container .help-inline-btn {
  width: 20px; height: 20px; line-height: 18px; font-size: 11px; border: none;
  background: #3a3a3c; color: #d1d1d6;
}
.gradio-container .help-inline-btn:hover { background: #0a84ff; color: #fff; transform: none; }

/* ---- Upload areas and audio ---- */
.gradio-container .audio-container, .gradio-container button.boundedheight {
  border-radius: 12px !important;
}
.gradio-container button.boundedheight { border: 1.5px dashed #48484a !important; background: #232325 !important; }

/* ---- Scrollbars ---- */
.gradio-container ::-webkit-scrollbar { width: 10px; height: 10px; }
.gradio-container ::-webkit-scrollbar-thumb { background: #3a3a3c; border-radius: 999px; border: 2px solid #1c1c1e; }
.gradio-container ::-webkit-scrollbar-track { background: transparent; }
"""
