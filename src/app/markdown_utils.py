"""Render user notes as sanitized Markdown.

Notes are stored as raw Markdown in the ``notes`` TextField of every media
model and the Episode model. Rendering happens only in the template layer,
so the stored value stays plain text and the API keeps returning Markdown
source.
"""

import bleach
import markdown

# GitHub-flavored-ish subset: tables, fenced code, footnotes, sane lists.
MARKDOWN_EXTENSIONS = [
    "extra",  # tables, fenced_code, footnotes, attributes, abbr, etc.
    "sane_lists",
    "nl2br",  # single newlines become <br>, like the old linebreaksbr
]

ALLOWED_TAGS = [
    "a",
    "abbr",
    "blockquote",
    "br",
    "code",
    "del",
    "div",
    "em",
    "h1",
    "h2",
    "h3",
    "h4",
    "h5",
    "h6",
    "hr",
    "img",
    "kbd",
    "li",
    "ol",
    "p",
    "pre",
    "q",
    "s",
    "small",
    "span",
    "strong",
    "sub",
    "sup",
    "table",
    "tbody",
    "td",
    "tfoot",
    "th",
    "thead",
    "tr",
    "ul",
]

ALLOWED_ATTRS = {
    "a": ["href", "title"],
    "abbr": ["title"],
    "blockquote": ["cite"],
    "code": ["class"],  # e.g. language-* from fenced code blocks
    "img": ["alt", "src", "title"],
    "q": ["cite"],
    "span": ["class"],
    "table": ["class"],
    "td": ["colspan", "rowspan"],
    "th": ["colspan", "rowspan", "scope"],
}

# Only http(s) links and images, no javascript: / data: tricks.
ALLOWED_PROTOCOLS = ["http", "https"]


def render_markdown(text):
    """Convert Markdown ``text`` to sanitized HTML.

    Returns an empty string for falsy input. The HTML is safe to mark as
    safe in templates: bleach strips anything outside the allowlists above
    and escapes the rest.
    """
    if not text:
        return ""

    raw_html = markdown.markdown(
        text,
        extensions=MARKDOWN_EXTENSIONS,
        output_format="html5",
    )
    return bleach.clean(
        raw_html,
        tags=ALLOWED_TAGS,
        attributes=ALLOWED_ATTRS,
        protocols=ALLOWED_PROTOCOLS,
        strip=True,
    )
