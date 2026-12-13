#!/usr/bin/env python3
"""Phone-width audit of the reader-facing Markdown pages.

Renders every page at a phone viewport with a stylesheet that mirrors the rules
GitHub applies to Markdown (16 px body text, 16 px side padding, tables as
scrollable blocks, images capped at the column width) and measures what a
reader on a phone meets:

* tables that need sideways scrolling, and how many screens wide they are;
* tables whose rows become very tall because many columns share a narrow screen;
* pictures whose smallest text falls below a readable size once the picture is
  scaled to the column, and whether a phone variant is offered through
  ``<picture><source media="(max-width: 600px)">``;
* code blocks and unbroken strings that push the page wider than the screen.

Page height is reported as a phone reader first sees it, with every ``<details>`` block closed; the findings above
are measured with all ``<details>`` blocks opened, so nothing can hide inside a folded block.

This is a local approximation of GitHub's rendering, not GitHub itself: it is
good for comparing pages and for catching regressions, and the report says so.

Usage:  python3 tools/mobile_audit.py [--strict] [paths...]
Writes: guide/qa/mobile_audit.json, guide/qa/mobile_audit.md (full run only; with paths it only prints)
"""
from pathlib import Path
import json, re, sys, tempfile

ROOT = Path(__file__).resolve().parents[1]
VIEW_W, VIEW_H = 390, 844          # CSS px, a common phone viewport
MIN_TEXT_PX = 9.0                   # smallest text in a picture, as drawn on the phone
MAX_TABLE_SCREENS = 1.0             # table width in screens before it counts as scrolling
TALL_ROW_PX = 400                   # a single table row taller than this is hard to follow

CSS = """
html{-webkit-text-size-adjust:100%}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;
 font-size:16px;line-height:1.5;word-wrap:break-word}
.markdown-body{padding:16px;box-sizing:border-box;width:100%}
h1{font-size:2em}h2{font-size:1.5em}h3{font-size:1.25em}
h1,h2,h3,h4{margin:24px 0 16px;line-height:1.25}
p,ul,ol,table,pre,blockquote,details{margin:0 0 16px}
ul,ol{padding-left:2em}
table{display:block;width:max-content;max-width:100%;overflow:auto;border-collapse:collapse;border-spacing:0}
th,td{padding:6px 13px;border:1px solid #d0d7de}
img{max-width:100%;box-sizing:content-box}
pre{padding:16px;overflow:auto;font-size:85%;line-height:1.45}
code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:85%}
pre code{font-size:100%}
blockquote{padding:0 1em;margin-left:0;border-left:.25em solid #d0d7de}
"""

JS = """
() => {
  const vw = document.documentElement.clientWidth;
  const col = document.querySelector('.markdown-body');
  const tables = [...document.querySelectorAll('table')].map((t, i) => {
    const rows = [...t.querySelectorAll('tr')];
    const heights = rows.map(r => r.getBoundingClientRect().height);
    let head = '';
    let n = t.previousElementSibling;
    while (n && !/^H[1-6]$/.test(n.tagName)) n = n.previousElementSibling;
    if (n) head = n.textContent.trim().slice(0, 80);
    return {index: i + 1, under: head, columns: rows[0] ? rows[0].children.length : 0,
            rows: rows.length, client: t.clientWidth, scroll: t.scrollWidth,
            height: Math.round(t.getBoundingClientRect().height),
            max_row: Math.round(Math.max(0, ...heights))};
  });
  const imgs = [...document.querySelectorAll('img')].map(im => {
    const pic = im.closest('picture');
    const sources = pic ? [...pic.querySelectorAll('source')].map(s => ({media: s.media, srcset: s.getAttribute('srcset')})) : [];
    return {src: im.getAttribute('src'), shown: im.currentSrc, width: Math.round(im.getBoundingClientRect().width),
            natural: im.naturalWidth, sources};
  });
  const pres = [...document.querySelectorAll('pre')].map(p => ({client: p.clientWidth, scroll: p.scrollWidth}));
  return {vw, column: col.clientWidth, page_scroll: document.documentElement.scrollWidth,
          page_height: document.documentElement.scrollHeight, tables, imgs, pres};
}
"""


def pages(args):
    if args:
        return [Path(a).resolve() for a in args]
    out = [ROOT / 'README.md', ROOT / 'README.ru.md']
    out += sorted((ROOT / 'guide').rglob('*.md'))
    return [p for p in out if '/qa/' not in p.as_posix()]


def render_html(md_path):
    # markdown-it follows CommonMark, as GitHub does: Markdown inside an HTML block is rendered after a blank line
    from markdown_it import MarkdownIt
    text = md_path.read_text(encoding='utf-8')
    body = MarkdownIt('commonmark', {'html': True}).enable(['table', 'strikethrough']).render(text)
    base = md_path.parent.as_uri() + '/'
    return (f'<!doctype html><html><head><meta charset="utf-8"><base href="{base}">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<style>{CSS}</style></head><body><article class="markdown-body">{body}</article></body></html>')


def svg_text_sizes(path):
    """Smallest font size and drawing width of an SVG, in its own units."""
    try:
        raw = path.read_text(encoding='utf-8', errors='replace')
    except OSError:
        return None, None
    m = re.search(r'viewBox=["\']\s*[-0-9.]+[ ,]+[-0-9.]+[ ,]+([0-9.]+)[ ,]+([0-9.]+)', raw)
    width = float(m.group(1)) if m else None
    sizes = [float(x) for x in re.findall(r'font-size\s*[=:]\s*["\']?([0-9.]+)', raw)]
    return (min(sizes) if sizes else None), width


def main():
    from playwright.sync_api import sync_playwright
    strict = '--strict' in sys.argv
    chosen = [a for a in sys.argv[1:] if not a.startswith('--')]
    targets = pages(chosen)
    report = []
    with sync_playwright() as pw, tempfile.TemporaryDirectory() as tmp:
        browser = pw.chromium.launch(channel='chrome', headless=True)
        page = browser.new_page(viewport={'width': VIEW_W, 'height': VIEW_H})
        for md in targets:
            f = Path(tmp) / 'page.html'
            f.write_text(render_html(md), encoding='utf-8')
            page.goto(f.as_uri())
            page.wait_for_load_state('load')
            # a phone reader first sees the page with every <details> block closed: that is the height reported;
            # then all blocks are opened so that no table, code block or picture hides from the checks below
            closed_h = page.evaluate('document.documentElement.scrollHeight')
            folds = page.evaluate("() => { const d = [...document.querySelectorAll('details')]; d.forEach(x => x.open = true); return d.length; }")
            m = page.evaluate(JS)
            rel = md.relative_to(ROOT).as_posix()
            issues = []
            for t in m['tables']:
                t['screens'] = round(t['scroll'] / m['column'], 2)
                if t['screens'] > MAX_TABLE_SCREENS + 0.02:
                    issues.append({'kind': 'table_scroll', 'table': t['index'], 'under': t['under'],
                                   'columns': t['columns'], 'screens': t['screens']})
                elif t['max_row'] > TALL_ROW_PX:
                    issues.append({'kind': 'table_tall_row', 'table': t['index'], 'under': t['under'],
                                   'columns': t['columns'], 'row_px': t['max_row']})
            for im in m['imgs']:
                src = im['src'] or ''
                if src.startswith('http') or not src.endswith('.svg'):
                    continue
                shown = im['shown'] or ''
                shown_path = Path(shown.replace('file://', '')) if shown.startswith('file://') else (md.parent / src)
                mn, vbw = svg_text_sizes(shown_path)
                im['min_font'], im['viewbox_w'] = mn, vbw
                im['has_phone_variant'] = any('max-width' in (s['media'] or '') for s in im['sources'])
                if mn and vbw and im['width']:
                    im['text_px'] = round(mn * im['width'] / vbw, 1)
                    if im['width'] >= 200 and im['text_px'] < MIN_TEXT_PX:
                        issues.append({'kind': 'picture_small_text', 'src': src, 'text_px': im['text_px'],
                                       'phone_variant': im['has_phone_variant']})
            for i, p in enumerate(m['pres'], 1):
                if p['scroll'] > p['client'] + 2:
                    issues.append({'kind': 'code_scroll', 'block': i, 'screens': round(p['scroll'] / p['client'], 2)})
            if m['page_scroll'] > m['vw'] + 2:
                issues.append({'kind': 'page_wider_than_screen', 'px': m['page_scroll']})
            report.append({'page': rel, 'screens_tall': round(closed_h / VIEW_H, 1),
                           'screens_tall_open': round(m['page_height'] / VIEW_H, 1), 'folded_blocks': folds,
                           'tables': len(m['tables']), 'pictures': len(m['imgs']), 'issues': issues})
        browser.close()

    kinds = {}
    for r in report:
        for i in r['issues']:
            kinds[i['kind']] = kinds.get(i['kind'], 0) + 1
    summary = {'schema': 'asrp.mobile_audit.v1', 'viewport': [VIEW_W, VIEW_H], 'pages': len(report),
               'pages_with_issues': sum(1 for r in report if r['issues']), 'issues_by_kind': kinds,
               'thresholds': {'min_text_px': MIN_TEXT_PX, 'max_table_screens': MAX_TABLE_SCREENS,
                              'tall_row_px': TALL_ROW_PX},
               'note': 'Local approximation of GitHub Markdown rendering at phone width; not GitHub itself.'}
    if chosen:  # a partial run prints its findings and leaves the stored report alone
        for r in report:
            print(r['page'], f"({r['screens_tall']} screens tall" + (f", {r['screens_tall_open']} with {r['folded_blocks']} folded blocks open)" if r['folded_blocks'] else ")"))
            for i in r['issues']:
                print('   ', json.dumps(i, ensure_ascii=False))
        print(f"pages={len(report)} with_issues={summary['pages_with_issues']} " + ' '.join(f'{k}={v}' for k, v in sorted(kinds.items())))
        sys.exit(1 if strict and kinds else 0)
    qa = ROOT / 'guide/qa'
    qa.mkdir(exist_ok=True)
    (qa / 'mobile_audit.json').write_text(json.dumps({'summary': summary, 'pages': report}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    lines = ['# Phone-width audit', '', summary['note'], '',
             f"Viewport: {VIEW_W}×{VIEW_H} CSS px. Pages checked: {len(report)}. Pages with findings: {summary['pages_with_issues']}.", '']
    for k, v in sorted(kinds.items()):
        lines.append(f'- `{k}`: {v}')
    lines += ['', '| Page | Screens tall | Findings |', '|---|---|---|']
    for r in sorted(report, key=lambda r: -len(r['issues'])):
        if r['issues']:
            c = {}
            for i in r['issues']:
                c[i['kind']] = c.get(i['kind'], 0) + 1
            lines.append(f"| `{r['page']}` | {r['screens_tall']} | " + ', '.join(f'{k} ×{v}' for k, v in sorted(c.items())) + ' |')
    (qa / 'mobile_audit.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print(f"pages={len(report)} with_issues={summary['pages_with_issues']} " + ' '.join(f'{k}={v}' for k, v in sorted(kinds.items())))
    if strict and kinds:
        sys.exit(1)


if __name__ == '__main__':
    main()
