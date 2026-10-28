---
name: djm-doc-style
description: A document house style for documents, briefs, PDFs and flow diagrams (Instrument Sans + IBM Plex Mono, ink/teal/orange tokens, Letter PDF via headless Chrome, transit-map "subway" flow diagrams). Use when producing any document, one-pager, requirements doc, or process/flow diagram or when asked for a "house style" or "subway diagram". Awareness only: apply it unless the project has its own design system.
---

# Document style

A reusable document and transit-diagram pipeline. Files here are usable tools, not merely a description.

## Typography and color (style.css)

- Body: **Instrument Sans** (Google Fonts), 9.5pt / 1.4 for print. Code and model names: **IBM Plex Mono**, 8.6pt.
- Tokens: `--ink #1d2433` (text), `--muted #5b6472`, `--line #d6d9de`, `--soft #f4f6f8` (table header), `--teal #0f7f7a` (+ `--teal-soft`), `--orange #e2711d` (+ `--orange-soft`). Teal = ours / fine; orange = attention, option, stand-in.
- Headings: h1 26pt tight; h2 16pt with a 1.2px ink rule under it; sections start on a new page (`.section`).
- Page: Letter, 0.7in top / 0.75in sides, footer = doc title + date left, "Page n" right (`--footer` variable). Cover page has no footer (`.cover`).
- Parts: `.lede` opening paragraph, `.callout` (teal bar) and `.callout.warn` (orange), `.box` and `.grid2` for side by side, `.tag` / `.tag.teal` inline pills, `.toc` two columns, `figure` + `figcaption` for images, `.flowpage` for a landscape diagram page.
- Tables: full width, thin bottom rules only, soft header, 8.8pt; rows never break across pages.

## Writing rules that go with it

- Plain words, short sentences, no dashes as punctuation (use commas, colons or a new sentence).
- Every plan or change row carries **who** and a testable **"done when"**.
- Decisions get a **recommendation** so the reader answers yes or no.
- Say what is done, settled, or a choice already made, so the reader only acts on what is open.
- Cover page = summary a busy reader can stop after: what we build, decisions made, what we need now.

## Subway diagrams (transit.py)

One horizontal main line of stations; branches loop below and rejoin. Station kinds: `start`/`end` (ring), `prompt` (teal dot: a model step), `code` (grey dot: no AI), `decision` (grey diamond), `option`/`standin` (teal dot + orange ring), `v2` (dashed ring). Each station shows name (bold), 1 to 3 short desc lines, and the model or "code" in mono. Captions are italic muted; the note at the bottom is orange bold; legend along the bottom.

```
python3 ~/.claude/skills/djm-doc-style/transit.py spec.json flow.svg
```
Spec format and a complete example: `examples/flow.json`. Canvas is 1000 x 700; keep 6 to 12 main stations, x from 50 to 950. Inline the SVG in a `.flowpage` div (strip its `<style>@import` when the page already loads the fonts).

## Building a document

1. Start from `examples/doc-skeleton.html` (links `style.css`; set `--footer`).
2. Write sections in HTML; keep each `.wrap.section` self-contained.
3. `./render.sh examples/doc-skeleton.html example.pdf` (headless Chrome, Letter). Fonts load from Google Fonts, so the first render needs network.
4. For a one-pager (meeting brief, memo) the same CSS applies; skip the cover and the TOC.

## Public example and provenance

This public export contains only generic examples; keep client-specific documents and assets in their own private workspace.
