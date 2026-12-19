#!/usr/bin/env python3
"""Build a local Xiaolai WOFF2 subset for site UI and article accents."""

from __future__ import annotations

import argparse
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
POSTS_DIR = ROOT / "posts"
OUTPUT = ROOT / "assets" / "fonts" / "xiaolai-site.woff2"


class ArticleTextParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.in_h1 = False
        self.in_h2 = False
        self.in_figcaption = False
        self.in_blockquote = False
        self.button_depth = 0
        self.current: list[str] = []
        self.texts: list[str] = []
        self.post_content_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        attr_map = dict(attrs)
        classes = (attr_map.get("class") or "").split()
        if tag == "div" and (self.post_content_depth or "post-content" in classes):
            self.post_content_depth += 1
        self.texts.extend(value for name, value in attrs
                          if name in {"placeholder", "title", "aria-label"} and value)

        if tag == "button":
            self.button_depth += 1
            return

        if tag == "h1" and "post-title" in classes and not self.in_h1:
            self.in_h1 = True
            self.current = []
        elif tag == "h2" and attr_map.get("id") != "post-toc-title" and not self.in_h2:
            self.in_h2 = True
            self.current = []
        elif tag == "figcaption" and not self.in_figcaption:
            self.in_figcaption = True
            self.current = []
        elif tag == "blockquote" and not self.in_blockquote:
            self.in_blockquote = True
            self.current = []

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag == "div" and self.post_content_depth:
            self.post_content_depth -= 1
        if tag == "button":
            if self.button_depth > 0:
                self.button_depth -= 1
            return

        if tag == "h1" and self.in_h1:
            self.texts.append("".join(self.current))
            self.current = []
            self.in_h1 = False
        elif tag == "h2" and self.in_h2:
            self.texts.append("".join(self.current))
            self.current = []
            self.in_h2 = False
        elif tag == "figcaption" and self.in_figcaption:
            self.texts.append("".join(self.current))
            self.current = []
            self.in_figcaption = False
        elif tag == "blockquote" and self.in_blockquote:
            self.texts.append("".join(self.current))
            self.current = []
            self.in_blockquote = False

    def handle_data(self, data: str) -> None:
        if self.in_h1 or self.in_h2 or self.in_figcaption or self.in_blockquote:
            self.current.append(data)
        elif not self.post_content_depth or self.button_depth > 0:
            self.texts.append(data)


def compress_unicode_range(codepoints: list[int]) -> str:
    ranges: list[tuple[int, int]] = []
    for codepoint in codepoints:
        if ranges and codepoint == ranges[-1][1] + 1:
            ranges[-1] = (ranges[-1][0], codepoint)
        else:
            ranges.append((codepoint, codepoint))
    return ", ".join(
        f"U+{start:04X}" if start == end else f"U+{start:04X}-{end:04X}"
        for start, end in ranges
    )


def load_fonttools():
    try:
        import brotli  # noqa: F401
        from fontTools import subset
        from fontTools.ttLib import TTFont
    except ImportError as error:
        raise SystemExit(
            "Font building requires the optional development packages fonttools and brotli. "
            "Install them in a temporary virtual environment; see assets/fonts/README.md."
        ) from error
    return subset, TTFont


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source", required=True, type=Path,
        help="path to Xiaolai-Regular.ttf (not included in this project)",
    )
    args = parser.parse_args(argv)
    source = args.source.expanduser()
    if not source.is_file():
        parser.error("--source must name an existing Regular TTF file")

    subset, TTFont = load_fonttools()
    source_font = TTFont(source)
    source_weight = source_font["OS/2"].usWeightClass
    if source_weight != 400:
        parser.error(f"expected Regular weight 400, got {source_weight}")

    post_files = sorted(POSTS_DIR.glob("*.html"))
    if not post_files:
        raise SystemExit(f"No HTML files found in {POSTS_DIR}")

    collected: list[str] = []
    for post_file in [*sorted(ROOT.glob("*.html")), *post_files]:
        html = ArticleTextParser()
        html.feed(post_file.read_text(encoding="utf-8"))
        collected.extend(html.texts)
    site_data = subprocess.check_output(
        ["node", "--input-type=module", "-e",
         "import { articles, works, messages } from './content.js'; "
         "console.log(JSON.stringify([articles.map(({ title, excerpt, categoryName }) => "
         "[title, excerpt, categoryName]), works, messages]));"],
        cwd=ROOT, encoding="utf-8",
    )
    collected.append(site_data)
    for script in sorted(ROOT.glob("*.js")):
        if script.name != "content.js":
            collected.extend(re.findall(r"[\u2000-\u206f\u3000-\u303f\u3400-\u9fff\uff00-\uffef]+",
                                        script.read_text(encoding="utf-8")))

    requested = set("".join(collected))
    for ignored in ("\ufeff", "\r", "\n", "\t"):
        requested.discard(ignored)

    codepoints = sorted(ord(char) for char in requested)
    source_cmap = set().union(
        *(table.cmap.keys() for table in source_font["cmap"].tables if table.isUnicode())
    )
    missing = sorted(set(codepoints) - source_cmap)
    if missing:
        print(f"Fallback for unsupported characters: {compress_unicode_range(missing)}")
    codepoints = sorted(set(codepoints) & source_cmap)

    options = subset.Options()
    options.flavor = "woff2"
    options.layout_features = ["*"]
    options.name_IDs = ["*"]
    options.name_legacy = True
    options.name_languages = ["*"]
    options.notdef_glyph = True
    options.notdef_outline = True
    options.recommended_glyphs = True
    options.glyph_names = True
    subsetter = subset.Subsetter(options=options)
    subsetter.populate(unicodes=codepoints)
    subsetter.subset(source_font)
    source_font.flavor = "woff2"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    source_font.save(OUTPUT)

    built_font = TTFont(OUTPUT)
    output_cmap = set().union(
        *(table.cmap.keys() for table in built_font["cmap"].tables if table.isUnicode())
    )
    if set(codepoints) - output_cmap:
        raise SystemExit("Generated WOFF2 is missing one or more requested codepoints")
    data = OUTPUT.read_bytes()
    if data[:4] != b"wOF2":
        raise SystemExit("Generated font does not have a valid WOFF2 signature")

    print(f"Output: {OUTPUT.relative_to(ROOT)}")
    print(f"Bytes: {len(data):,}")
    print(f"Static weight: {built_font['OS/2'].usWeightClass}")
    print(f"Coverage: {len(codepoints)} codepoints")
    return 0


if __name__ == "__main__":
    sys.exit(main())
