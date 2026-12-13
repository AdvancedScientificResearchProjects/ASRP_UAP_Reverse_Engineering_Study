"""Phone layout: every figure a page shows has a portrait twin, pages offer it, the twin is drawn for a narrow
screen, figure descriptions equal the SVG <desc>, and the twins equal a fresh build.

Run from the repository root:  python3 -m unittest discover -s tests -v
"""
import glob
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import mobile_pictures  # noqa: E402

FOLDERS = ("banner", "diagrams")


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


class MobileTest(unittest.TestCase):
    def test_every_shown_figure_has_a_phone_twin(self):
        shown = set()
        for page in mobile_pictures.pages():
            shown.update(os.path.basename(x) for x in re.findall(r'(?:!\[[^\]]*\]\(|src=")([\w./-]+\.svg)', read(page)))
        checked = 0
        for folder in FOLDERS:
            for svg in sorted(glob.glob(os.path.join(ROOT, "guide/assets", folder, "*.svg"))):
                name = os.path.basename(svg)
                if "-mobile" in name:
                    self.assertTrue(os.path.exists(svg.replace("-mobile", "")), "phone twin without desktop figure: " + name)
                elif name in shown:
                    self.assertTrue(os.path.exists(os.path.join(os.path.dirname(svg), mobile_pictures.twin(name))), "no phone twin for " + name)
                    checked += 1
        self.assertGreater(checked, 0)

    def test_twins_are_portrait_420_wide_with_readable_text(self):
        twins = glob.glob(os.path.join(ROOT, "guide/assets/*/*-mobile.*.svg"))
        self.assertTrue(twins)
        for svg in twins:
            raw = read(svg)
            m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', raw)
            self.assertTrue(m, "no viewBox: " + svg)
            w, h = float(m.group(1)), float(m.group(2))
            self.assertLessEqual(w, 420, os.path.basename(svg))
            self.assertGreater(h, w, os.path.basename(svg) + " is not portrait")
            sizes = [float(x) for x in re.findall(r"font-size='([0-9.]+)'", raw)]
            # 13 units in a 420-wide drawing shown 390 px wide is about 12 px
            self.assertGreaterEqual(min(sizes), 13, os.path.basename(svg))
            for need in ("<title", "<desc", 'role="img"'):
                self.assertIn(need, raw, os.path.basename(svg))
            # status shapes are drawn, not typed: no glyph a phone font may lack
            self.assertIsNone(re.search(r">[^<]*[■◧✕◇◌✓▪→←][^<]*</text>", raw), os.path.basename(svg) + " types a status glyph")

    def test_twin_desc_equals_desktop_desc(self):
        for svg in glob.glob(os.path.join(ROOT, "guide/assets/*/*-mobile.*.svg")):
            self.assertEqual(mobile_pictures.svg_desc(svg), mobile_pictures.svg_desc(svg.replace("-mobile", "")), svg)

    def test_pages_offer_the_twin_and_descriptions_are_current(self):
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools/mobile_pictures.py"), "--check"], capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stdout[-3000:])

    def test_twins_equal_a_fresh_build(self):
        twins = sorted(glob.glob(os.path.join(ROOT, "guide/assets/*/*-mobile.*.svg")))
        before = {p: read(p) for p in twins}
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools/mobile_visuals.py")], capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stdout[-1500:] + r.stderr[-1500:])
        self.assertEqual(before, {p: read(p) for p in twins}, "phone twins are stale: run tools/build_visuals.py and tools/build_diagrams.py")

    def test_no_wide_tables_on_reader_pages(self):
        """Tables of four or more columns do not fit a 390 px screen; they are lists of short entries
        (tools/mobile_audit.py measures the rest in a browser at phone width)."""
        for page in mobile_pictures.pages():
            in_code = False
            for n, line in enumerate(read(page).split("\n"), 1):
                if line.startswith("```"):
                    in_code = not in_code
                if not in_code and re.match(r"^\|[\s:|-]+\|$", line):
                    self.assertLessEqual(line.count("|") - 1, 3, "%s:%d: table wider than three columns" % (page, n))

    def test_markup_is_idempotent_and_keeps_alt(self):
        page = os.path.join(ROOT, "guide", "TRACKS.md")
        line = '<a href="assets/diagrams/tracks-map.en.svg"><img src="assets/diagrams/tracks-map.en.svg" width="100%" alt="a &quot;b&quot;"></a>'
        once = mobile_pictures.to_picture(line, page)
        self.assertIn('srcset="assets/diagrams/tracks-map-mobile.en.svg"', once)
        self.assertIn('alt="a &quot;b&quot;"', once)
        self.assertEqual(mobile_pictures.to_picture(once, page), once)
        self.assertEqual(mobile_pictures.to_picture("![x](assets/diagrams/none.en.svg)", page), "![x](assets/diagrams/none.en.svg)")
        icon = '| <img src="assets/icons/study.svg" width="44" alt=""> | **x** |'
        self.assertEqual(mobile_pictures.to_picture(icon, page), icon)

    def test_figure_descriptions_equal_the_svg_desc(self):
        blocks = 0
        for page in [p for p in mobile_pictures.pages() if mobile_pictures.described(p)]:
            text = read(page)
            for line in text.split("\n"):
                if not mobile_pictures.FIG_LINE.fullmatch(line):
                    continue
                src, alt = mobile_pictures.figure_of(line)
                desc = mobile_pictures.svg_desc(os.path.join(os.path.dirname(page), src))
                tail = text.split(line, 1)[1]
                m = re.match(r"\n\n<details><summary>(Figure description|Описание рисунка)</summary>\n\n(.*?)\n\n</details>", tail, re.S)
                if desc and len(desc) > len(alt):
                    self.assertTrue(m, "no description under %s in %s" % (src, page))
                    self.assertEqual(mobile_pictures.unescape_text(m.group(2)), desc)
                    self.assertEqual(m.group(1), "Описание рисунка" if src.endswith(".ru.svg") else "Figure description")
                    blocks += 1
        self.assertGreater(blocks, 0)


if __name__ == "__main__":
    unittest.main()
