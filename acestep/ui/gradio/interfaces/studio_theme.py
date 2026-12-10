"""Dark "studio" theme for the Gradio UI, styled after the acemusic.ai create page.

Holds only presentation: a Gradio theme object, extra CSS, and a small head
script that forces dark mode. No components or event wiring live here.
"""

import gradio as gr

# Accent colour used for the Create button and active states.
STUDIO_ACCENT = "#ff4d8d"
STUDIO_ACCENT_HOVER = "#ff6fa3"


def build_studio_theme() -> gr.themes.Base:
    """Return a near-black theme with soft panels and a single pink accent."""
    theme = gr.themes.Base(
        primary_hue=gr.themes.colors.pink,
        secondary_hue=gr.themes.colors.violet,
        neutral_hue=gr.themes.colors.zinc,
        radius_size=gr.themes.sizes.radius_lg,
        font=[gr.themes.GoogleFont("Inter"), "ui-sans-serif", "system-ui", "sans-serif"],
    )
    # Same values for light and dark so the page looks identical either way.
    palette = {
        "body_background_fill": "#0b0b0d",
        "background_fill_primary": "#141417",
        "background_fill_secondary": "#1b1b1f",
        "block_background_fill": "#141417",
        "block_border_color": "#26262b",
        "border_color_primary": "#26262b",
        "input_background_fill": "#1d1d22",
        "input_border_color": "#2c2c33",
        "body_text_color": "#ececf1",
        "body_text_color_subdued": "#9a9aa5",
        "block_label_text_color": "#9a9aa5",
        "block_title_text_color": "#c9c9d2",
        "block_title_background_fill": "transparent",
        "block_label_background_fill": "transparent",
        "button_primary_background_fill": STUDIO_ACCENT,
        "button_primary_background_fill_hover": STUDIO_ACCENT_HOVER,
        "button_primary_text_color": "#ffffff",
        "button_secondary_background_fill": "#232329",
        "button_secondary_background_fill_hover": "#2d2d34",
        "button_secondary_text_color": "#ececf1",
        "slider_color": STUDIO_ACCENT,
        "checkbox_background_color_selected": STUDIO_ACCENT,
        "color_accent_soft": "#2a1720",
    }
    settings = {}
    for key, value in palette.items():
        settings[key] = value
        settings[f"{key}_dark"] = value
    return theme.set(block_title_padding="0", block_label_padding="0", **settings)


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
.gradio-container { max-width: 1600px !important; margin: 0 auto !important; }

/* Compact top bar instead of the big centred title */
.studio-topbar { display: flex; align-items: baseline; gap: 14px; padding: 6px 4px 2px; }
.studio-topbar h1 { font-size: 1.35rem; font-weight: 700; margin: 0; letter-spacing: -0.01em; }
.studio-topbar span { color: #9a9aa5; font-size: 0.9rem; }

/* Tabs look like a pill switcher */
.studio-tabs > .tab-wrapper, .studio-tabs .tab-container { border: none !important; gap: 6px; }
.studio-tabs button[role="tab"] {
  border-radius: 999px !important; padding: 6px 16px !important; border: none !important;
  color: #9a9aa5 !important;
}
.studio-tabs button[role="tab"].selected, .studio-tabs button[role="tab"][aria-selected="true"] {
  background: #232329 !important; color: #ffffff !important;
}
.studio-tabs button[role="tab"].selected::after { display: none !important; }

/* Two-panel Create page */
.studio-create-panel, .studio-library-panel {
  background: #111114; border: 1px solid #222227; border-radius: 18px; padding: 14px !important;
}
.studio-create-panel { align-self: flex-start; }
.studio-library-panel > .block, .studio-library-panel .gr-group { border-color: #26262b !important; }
.studio-panel-title { font-size: 1.05rem; font-weight: 600; margin: 2px 2px 10px; color: #ececf1; }
.studio-panel-hint { color: #9a9aa5; font-size: 0.85rem; margin: -4px 2px 12px; }

/* Plain, quiet field labels (replace the coloured badges) */
.gradio-container span[data-testid="block-info"] {
  background: none !important; color: #b4b4be !important; font-weight: 500 !important;
  font-size: 0.85rem !important; padding: 0 !important;
}
.gradio-container textarea, .gradio-container input[type="text"], .gradio-container input[type="number"] {
  border-radius: 12px !important;
}

/* Big rounded Create button */
.gradio-container button.primary.lg, .gradio-container button.lg.primary {
  border-radius: 999px !important; font-weight: 700 !important; min-height: 52px;
  box-shadow: 0 6px 24px rgba(255, 77, 141, 0.25);
}

/* Accordions read as soft section headers */
.gradio-container .label-wrap { padding: 6px 2px !important; }
.gradio-container .label-wrap span { font-weight: 600; }

"""
