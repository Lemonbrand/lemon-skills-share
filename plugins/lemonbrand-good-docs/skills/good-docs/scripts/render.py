#!/usr/bin/env python3
"""Render an HTML document to PDF and to images you can look at, then run the layout check.

    pip install playwright pymupdf && python3 -m playwright install chromium
    python3 render.py page.html out/            # out/page.pdf, out/page-p01.png..., out/page-phone.png
    python3 render.py page.html out/ --size a4

Fixed pages: every element with class "page" becomes one sheet (Letter 816x1056 px, A4 794x1123 px).
Keep any phone layout rule below 760 px wide: a Letter sheet is 816 px, so a wider phone rule fires during printing.
No .page elements: the document flows onto sheets with 0.5 in margins.
Exit 1 when the layout check finds problems or the sheet count does not match the pages.
Then LOOK at every PNG it wrote. The check catches broken layout, not wrong words or numbers.
"""
import argparse
import json
import pathlib
import sys

from playwright.sync_api import sync_playwright

SIZES = {"letter": (816, 1056, "Letter"), "a4": (794, 1123, "A4")}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("out")
    ap.add_argument("--size", default="letter", choices=SIZES)
    a = ap.parse_args()
    src = pathlib.Path(a.html).resolve()
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    stem = src.stem
    w, h, fmt = SIZES[a.size]
    check = (pathlib.Path(__file__).parent / "check_layout.js").read_text()
    problems = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=2)
        pg.goto(src.as_uri(), wait_until="networkidle")
        pg.evaluate("document.fonts.ready")
        pg.screenshot(path=str(out / f"{stem}-desktop.png"), full_page=True)
        problems += [f"desktop: {x}" for x in pg.evaluate(check)]
        pages = pg.locator(".page").count()
        pdf = out / f"{stem}.pdf"
        pg.emulate_media(media="print")
        if pages:
            pg.add_style_tag(content=f"@page{{size:{w}px {h}px;margin:0}}html,body{{margin:0!important;padding:0!important;background:none}}"
                                     f".page{{width:{w}px!important;height:{h}px!important;break-after:page;margin:0!important;box-shadow:none!important}}"
                                     ".page:last-of-type{break-after:auto}")
            pg.set_viewport_size({"width": w, "height": h})
            pg.wait_for_timeout(300)
            problems += [f"print: {x}" for x in pg.evaluate(check)]
            pg.pdf(path=str(pdf), width=f"{w}px", height=f"{h}px", print_background=True, prefer_css_page_size=True)
        else:
            pg.pdf(path=str(pdf), format=fmt, print_background=True, margin={k: "0.5in" for k in ("top", "bottom", "left", "right")})
        phone = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=3)
        phone.goto(src.as_uri(), wait_until="networkidle")
        problems += [f"phone: {x}" for x in phone.evaluate(check) if "past the page edge" not in x]
        phone.screenshot(path=str(out / f"{stem}-phone.png"), full_page=True)
        b.close()
    import pymupdf as fitz
    doc = fitz.open(pdf)
    for i, page in enumerate(doc, 1):
        page.get_pixmap(dpi=144).save(out / f"{stem}-p{i:02d}.png")
    if pages and len(doc) != pages:
        problems.append(f"PDF has {len(doc)} sheets for {pages} pages: something overflows a page")
    fonts = [f for pg_ in doc for f in pg_.get_fonts()]
    unembedded = sorted({f[3] or f[4] for f in fonts if f[1] == "n/a" and f[2] != "Type3"})
    if unembedded:
        problems.append(f"fonts not embedded: {unembedded}")
    print(json.dumps({"pdf": str(pdf), "sheets": len(doc), "pages_in_html": pages, "fonts_used": len(fonts), "problems": problems}, indent=1))
    print("Now open and look at every PNG in", out)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
