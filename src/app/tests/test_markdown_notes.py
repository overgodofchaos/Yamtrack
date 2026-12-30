"""Tests for the Markdown notes rendering."""

from django.test import SimpleTestCase

from app.markdown_utils import render_markdown
from app.templatetags import app_tags


class RenderMarkdownTests(SimpleTestCase):
    """Cover the markdown_notes filter and render_markdown helper."""

    def test_empty_input(self):
        """Empty and None input render as empty strings."""
        self.assertEqual(render_markdown(""), "")
        self.assertEqual(render_markdown(None), "")

    def test_basic_markdown(self):
        """Headings, emphasis and lists render as HTML."""
        html = render_markdown("# Title\n\n- **bold**\n- *italic*")
        self.assertIn("<h1>Title</h1>", html)
        self.assertIn("<strong>bold</strong>", html)
        self.assertIn("<em>italic</em>", html)
        self.assertIn("<ul>", html)

    def test_script_is_stripped(self):
        """Raw HTML such as script tags is stripped by bleach."""
        html = render_markdown("<script>alert(1)</script>hello")
        self.assertNotIn("<script>", html)
        self.assertIn("alert(1)", html)

    def test_javascript_links_are_dropped(self):
        """Non http(s) link protocols are dropped."""
        html = render_markdown("[link](javascript:evil)")
        self.assertNotIn("javascript:", html)

    def test_template_filter(self):
        """The markdown_notes template filter returns safe HTML."""
        self.assertIn(
            "<strong>bold</strong>",
            app_tags.markdown_notes("**bold**"),
        )
