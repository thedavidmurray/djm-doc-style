# djm-doc-style

A compact house style for briefs, requirements documents, Letter PDFs, and transit-map (“subway”) process diagrams. The skill instructions, CSS, SVG generator, PDF helper, and synthetic examples are in this repository.

![Synthetic order-pipeline transit diagram](examples/flow.svg)

[Open the SVG](examples/flow.svg) · [PNG preview](examples/flow.png) · [Download source ZIP](https://github.com/thedavidmurray/djm-doc-style/archive/refs/heads/main.zip)

## Install

Requires Git and Python 3 (standard library only for SVG generation). PDF rendering optionally requires **Google Chrome for macOS** at `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`; `pdfinfo` is optional. The shell helper currently uses this macOS Chrome path, so on other systems use your installed Chromium/Chrome `--headless --print-to-pdf` command or adapt the helper. Fonts download on first document render if connected.

```sh
mkdir -p ~/.claude/skills
git clone https://github.com/thedavidmurray/djm-doc-style.git ~/.claude/skills/djm-doc-style
```

If that directory already exists, **do not overwrite it**. Back it up or clone into a different directory first, then compare its contents. Installed as shown, `SKILL.md` becomes a user-level Claude skill, available across projects on that machine. To update an installed Git clone: `git -C ~/.claude/skills/djm-doc-style pull --ff-only` (only if you have no local edits).

## Generate the subway diagram

Run from the repo directory (or use absolute paths):

```sh
python3 transit.py examples/flow.json examples/flow.svg
```

This writes a 1000 × 700 SVG with seven main stations and two lower branches. The example is **synthetic**, not an actual order-processing design. Edit `examples/flow.json` with a title, `stations` (x/kind/name/optional desc/model/tag/side), optional `branches`, `captions`, `legend_extra`, and `note`. See `transit.py` docstring and `SKILL.md` for station kinds and layout guidance. The SVG embeds a Google Fonts stylesheet import, but also declares system fallbacks. Preview with a browser or convert with `rsvg-convert examples/flow.svg -o examples/flow.png -w 1400 -h 980` if librsvg is installed.

## Build a document

`examples/doc-skeleton.html` links `../style.css` and demonstrates the cover, section, table, tags, and `.flowpage`. Copy the HTML into your document project and fix the relative stylesheet path if you move it. Set `--footer` in the HTML, then edit its placeholder content. For a PDF on macOS with Google Chrome installed:

```sh
./render.sh examples/doc-skeleton.html example.pdf
```

`style.css` defines print page sizes, the ink/teal/orange palette, typography, tables, callouts, columns, and landscape diagram pages. HTML documents load **Instrument Sans** and **IBM Plex Mono** from Google Fonts; when unavailable, CSS falls back to Helvetica Neue/Arial/sans-serif for body text and Menlo/monospace for code. The SVG uses the same font names and fallbacks. No font files or third-party assets are bundled. If you inline the SVG into a document already loading those fonts, remove its duplicate `<style>@import …</style>`.

| File | Purpose |
| --- | --- |
| `SKILL.md` | Writing, typography, diagram, and document-production rules |
| `style.css` | CSS tokens and Letter/landscape print styles |
| `transit.py` | Python standard-library JSON → SVG generator |
| `render.sh` | macOS Chrome headless HTML → PDF helper |
| `examples/flow.json`, `flow.svg`, `flow.png` | Synthetic editable spec and generated previews |
| `examples/doc-skeleton.html` | Synthetic starter document |

## Publication scope

This is a sanitized export of a local skill. Client/project provenance and personal filesystem paths were removed; example model names were generalized. A pre-existing example PDF was **not** included because it embeds third-party font subsets and metadata; generate your own PDF locally instead. No LICENSE file is included: public visibility alone does not grant reuse, redistribution, or modification rights. The owner should choose a license after confirming rights in the original work. Google Fonts are referenced, not redistributed.
