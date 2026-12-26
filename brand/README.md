# AshCapps Media brand folder

Start with **[guidelines/ashcapps-brand-guidelines.pdf](guidelines/ashcapps-brand-guidelines.pdf)**. It has 31 pages covering words, logo, color, type, graphics and examples.

The PDF is version 1.2: Newsreader headlines, and the firm is described as "boutique," never "small." The files in `source` still use the older Fraunces headline font, so running `make_guidelines.py` would replace the PDF with an older look.

| Folder | What is in it |
|---|---|
| `guidelines` | The brand guidelines book |
| `logo` | Horizontal, stacked, words only, mark, AC initials and AC seal, in every color version. SVG, PNG, CMYK PDF and CMYK EPS |
| `app-icons` | App icons, browser tab icons and the Android maskable icon |
| `color` | Swatch files for design apps (RGB and CMYK), CSS variables, and a list you can open in Google Sheets |
| `type` | Fraunces and Inter Tight, with their licenses |
| `icons` | 54 icons as SVG and PNG, plus one sprite file for the website |
| `patterns` | Four patterns in three colors, and the ring by itself |
| `illustration` | Six drawings, SVG and PNG |
| `photography` | Crops of the current portrait, and a speaker card |
| `data-viz` | Sample charts in the chart colors |
| `templates` | Slides, social posts, stories, letterhead, proposal, report, press release, meeting notes and email signature. Open them in Google Slides and Google Docs |
| `sales` | Services deck, one-pager, six sales sheets and a tri-fold brochure |
| `social` | Profile pictures, covers, posts, stories and highlight covers |
| `ads` | Three ad sets in eight sizes |
| `web` | Link preview images for 11 pages, and website backgrounds |
| `environment` | Folder, packet cover, round seal, banner, signs, car magnet and clothing |
| `source` | The files that make everything else |

Files ending in `-screen` are for email and the web. Files ending in `-print-cmyk` are for a printer.

Business cards, letterhead and envelopes with real contact details are not stored here, because this repository is public.

## Rebuilding

Needs Python 3, Node with Playwright, Ghostscript, Poppler and LibreOffice.

```bash
pip install fonttools brotli pikepdf python-pptx python-docx pillow numpy segno
```

Copy `source/contact.example.json` to `source/contact.json` and fill it in for stationery. Git ignores that file. Colors live in `source/tokens.json`. From `source`, run:

```bash
mkdir -p .build && python3 make_logos.py && python3 make_logo_pngs.py && python3 make_graphics.py && python3 make_digital.py && python3 make_misc.py && python3 make_print.py && python3 make_templates.py && python3 make_docs.py && python3 make_guidelines.py
```
