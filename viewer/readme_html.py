"""Small Markdown renderer for the problem READMEs. No third-party deps."""

from __future__ import annotations

import html
import re

_LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)]+)\)")
_CODE = re.compile(r"`([^`]+)`")
_BOLD = re.compile(r"\*\*([^*]+)\*\*")
_AUTO = re.compile(r"(https://[^\s<]+)")


def _inline(text: str) -> str:
    placeholders: list[str] = []

    def stash(value: str) -> str:
        placeholders.append(value)
        return f"\x00{len(placeholders) - 1}\x00"

    escaped = html.escape(text)

    def code_sub(match: re.Match[str]) -> str:
        return stash(f"<code>{match.group(1)}</code>")

    def link_sub(match: re.Match[str]) -> str:
        label = match.group(1)
        href = html.unescape(match.group(2))
        href = html.escape(href, quote=True)
        return stash(
            f'<a href="{href}" target="_blank" rel="noopener noreferrer">{label}</a>'
        )

    escaped = _CODE.sub(code_sub, escaped)
    escaped = _LINK.sub(link_sub, escaped)
    escaped = _BOLD.sub(r"<strong>\1</strong>", escaped)

    def auto_sub(match: re.Match[str]) -> str:
        href = match.group(1).rstrip(").,;")
        return f'<a href="{html.escape(href, quote=True)}" target="_blank" rel="noopener noreferrer">{html.escape(href)}</a>'

    escaped = _AUTO.sub(auto_sub, escaped)
    for index, value in enumerate(placeholders):
        escaped = escaped.replace(f"\x00{index}\x00", value)
    return escaped


def markdown_to_html(source: str) -> str:
    lines = source.replace("\r\n", "\n").split("\n")
    out: list[str] = []
    list_type: str | None = None
    paragraph: list[str] = []

    def close_paragraph() -> None:
        if paragraph:
            out.append("<p>" + "<br />".join(_inline(part) for part in paragraph) + "</p>")
            paragraph.clear()

    def close_list() -> None:
        nonlocal list_type
        if list_type:
            out.append(f"</{list_type}>")
            list_type = None

    def open_list(tag: str) -> None:
        nonlocal list_type
        if list_type != tag:
            close_list()
            out.append(f"<{tag}>")
            list_type = tag

    for raw in lines:
        line = raw.rstrip()
        stripped = line.strip()

        if stripped == "":
            close_paragraph()
            close_list()
            continue

        if stripped.startswith("# "):
            close_paragraph()
            close_list()
            out.append(f"<h1>{_inline(stripped[2:])}</h1>")
            continue
        if stripped.startswith("## "):
            close_paragraph()
            close_list()
            out.append(f"<h2>{_inline(stripped[3:])}</h2>")
            continue
        if stripped.startswith("### "):
            close_paragraph()
            close_list()
            out.append(f"<h3>{_inline(stripped[4:])}</h3>")
            continue

        checkbox = re.match(r"^[-*] \[([ xX])\] (.*)$", stripped)
        if checkbox:
            close_paragraph()
            open_list("ul")
            checked = " checked" if checkbox.group(1).lower() == "x" else ""
            out.append(
                f'<li class="check"><input type="checkbox" disabled{checked} /> '
                f"{_inline(checkbox.group(2))}</li>"
            )
            continue

        if stripped.startswith("- ") or stripped.startswith("* "):
            close_paragraph()
            open_list("ul")
            out.append(f"<li>{_inline(stripped[2:])}</li>")
            continue

        close_list()
        paragraph.append(stripped)

    close_paragraph()
    close_list()
    return "\n".join(out)
