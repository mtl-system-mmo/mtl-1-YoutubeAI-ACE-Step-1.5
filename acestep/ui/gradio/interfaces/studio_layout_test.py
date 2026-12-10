"""Tests for the studio layout selection and arrangement helpers."""

import unittest

import gradio as gr

from acestep.ui.gradio.interfaces.studio_layout import (
    LAYOUT_CLASSIC,
    LAYOUT_STUDIO,
    TAB_CREATE,
    TAB_SETTINGS,
    UI_LAYOUT_ENV,
    build_studio_layout,
    initial_tab_id,
    resolve_ui_layout,
)


class ResolveUiLayoutTest(unittest.TestCase):
    """``resolve_ui_layout`` reads the env flag."""

    def test_defaults_to_studio(self):
        self.assertEqual(resolve_ui_layout({}), LAYOUT_STUDIO)

    def test_classic_is_case_and_space_insensitive(self):
        self.assertEqual(resolve_ui_layout({UI_LAYOUT_ENV: "  Classic "}), LAYOUT_CLASSIC)

    def test_unknown_value_falls_back_to_studio(self):
        self.assertEqual(resolve_ui_layout({UI_LAYOUT_ENV: "fancy"}), LAYOUT_STUDIO)


class InitialTabTest(unittest.TestCase):
    """Settings opens first only when models still need loading."""

    def test_settings_first_when_not_initialized(self):
        self.assertEqual(initial_tab_id(False), TAB_SETTINGS)

    def test_create_first_when_initialized(self):
        self.assertEqual(initial_tab_id(True), TAB_CREATE)


class BuildStudioLayoutTest(unittest.TestCase):
    """``build_studio_layout`` calls every builder and keeps their components."""

    def _builders(self):
        def settings():
            with gr.Accordion("Settings", open=False) as accordion:
                gr.Textbox()
            return {"advanced_settings_accordion": accordion}

        return {
            "settings": settings,
            "generation": lambda: {"generate_btn": gr.Button("Create")},
            "results": lambda: {"status_output": gr.Textbox()},
            "training": lambda: {"train_btn": gr.Button("Train")},
        }

    def test_returns_all_sections_and_results_wrapper(self):
        with gr.Blocks():
            sections = build_studio_layout(self._builders(), True, False)
        self.assertEqual(
            set(sections), {"settings", "generation", "results", "training"}
        )
        self.assertIn("generate_btn", sections["generation"])
        self.assertIsInstance(sections["generation"]["results_wrapper"], gr.Column)

    def test_settings_accordion_forced_open(self):
        with gr.Blocks():
            sections = build_studio_layout(self._builders(), True, False)
        self.assertTrue(sections["settings"]["advanced_settings_accordion"].open)


if __name__ == "__main__":
    unittest.main()
