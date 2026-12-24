**English | [Русский](PHONE_CHECK.ru.md)**

[← UAP Reverse Engineering Study](../../README.md) · [Guide index](../README.md)

# Checking on a phone: what to open and what to look at

The automated check (`tools/mobile_audit.py`) lays the pages out in a browser at 390 px width. It does not replace a real phone or the GitHub app. This page is a short list for a person with a phone in hand; it takes about 10 minutes.

## Where to look

1. The phone's browser, github.com.
2. The GitHub app.

In each, the light and the dark theme.

## What to open

1. The root `README.md`: the longest page, six figures.
2. [Track 1: the experiment](../EXPERIMENT.md): nine figures, former wide tables now lists.
3. [Tracks](../TRACKS.md): eight diagrams, among them the largest ones (cross-archive links, detective board).
4. [Figure gallery](../FIGURES.md): long file paths in list entries.
5. Any of them in Russian, for comparison.

## What to look at

- **Figures.** The portrait variant opens (narrow, read top to bottom), not a shrunken desktop one. Small text reads without zooming. Nothing is cut off at the edges.
- **Diagrams.** A link to a card further down runs along the side gutter, or is written inside the source card as an arrow row "label: target". Every card named in a row exists on the same figure.
- **Tables.** None runs off the right edge of the screen; the former wide tables are lists whose entries name each field.
- **Folded blocks.** "Figure description" opens on a tap and holds the text of the figure.
- **Links.** The language switch on line 1 and the back-link on line 3 of each page lead where they should.
- **Themes.** On the light theme the dark figures look tidy; on the dark theme they do not merge with the page.

## Known in advance

- The folder tree on the Navigation page and in the README is a code block: it scrolls sideways on a phone.
- The banner and some dashed arrows are animated and do not stop.
- A click on a figure opens the desktop SVG, not the phone variant.

## How to report a problem

A screenshot and three facts: the page, the way of viewing (browser or app), the theme. That is enough to reproduce it.

Automated report: [mobile_audit.md](mobile_audit.md).
