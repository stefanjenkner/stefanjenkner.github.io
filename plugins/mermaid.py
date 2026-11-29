"""Render fenced Mermaid blocks as client-side Mermaid diagrams."""

from __future__ import annotations

import html
import re

from markdown.extensions import Extension
from markdown.preprocessors import Preprocessor
from pelican import signals

FENCE_RE = re.compile(r"^(?P<indent> {0,3})(?P<fence>`{3,}|~{3,})mermaid[ \t]*$")


class MermaidPreprocessor(Preprocessor):
    """Turn ```mermaid fences into <pre class="mermaid"> blocks."""

    def run(self, lines):
        output = []
        index = 0
        while index < len(lines):
            match = FENCE_RE.match(lines[index])
            if match is None:
                output.append(lines[index])
                index += 1
                continue

            fence = match.group("fence")
            indent = match.group("indent")
            closing = re.compile(
                rf"^ {{0,3}}{re.escape(fence[0])}{{{len(fence)},}}[ \t]*$"
            )

            index += 1
            block = []
            while index < len(lines) and closing.match(lines[index]) is None:
                block.append(lines[index])
                index += 1
            if index < len(lines):
                index += 1

            output.append(f'{indent}<pre class="mermaid">')
            output.extend(html.escape(line, quote=False) for line in block)
            output.append(f"{indent}</pre>")
        return output


class MermaidExtension(Extension):
    def extendMarkdown(self, md):
        md.preprocessors.register(MermaidPreprocessor(md), "mermaid", 30)


def add_mermaid_extension(pelican):
    extensions = pelican.settings.setdefault("MARKDOWN", {}).setdefault("extensions", [])
    if not any(isinstance(extension, MermaidExtension) for extension in extensions):
        extensions.append(MermaidExtension())


def register():
    signals.initialized.connect(add_mermaid_extension)
