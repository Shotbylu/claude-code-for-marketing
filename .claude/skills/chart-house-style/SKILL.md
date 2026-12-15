---
name: chart-house-style
description: House style for every chart in this repo. Use before drawing, redrawing or reviewing any chart in a case study, the dashboard or the Pages site. Covers the headline rule, the palette, choosing a chart type for the point, labels, source lines and the checks to run.
---

# Chart house style

Every chart answers one question a marketing lead would ask, and its title answers it.
Charts are drawn by `portfolio/figures.py` from each study's `outputs/*.csv`. A chart never
holds a number that its CSV does not.

## 1. The headline is the finding

- **Title:** one sentence, a full claim with the number in it, at most 70 characters.
  "London's cheapest test drive fails the no-show limit", not "Cost per test drive by ad".
- **Subtitle:** what is measured, the unit and the scope. "Cost per attended test drive, USD · 8 ads in 2 dealer markets".
- **Source line (bottom left, always):** `Source: <study> outputs/<file>.csv · <case/delivery ids> · HackerRank exercise data`.
  Add one short note on what the chart cannot show, if there is one.
- **Kicker (top left):** `NN · BRAND · SKILL` in small bold capitals, ink colour. No per-brand colours.

## 2. Palette (validated with the dataviz validator, light surface #FFFFFF)

| Role | Hex | Use |
|---|---|---|
| Ink | `#0E1E2F` | titles, values, labels |
| Ink 2 | `#5B6B7B` | subtitles, axes, source line |
| Grid | `#E3E8EE` | gridlines, rules |
| Context | `#B9C4CF` | everything that is not the point |
| Focus | `#1F4FD1` | the one thing the title talks about |
| Compare | `#E0892B` | a second series only when two series are the point (always direct-labelled) |
| Pass | `#1E7F4F` | meets the quality limit (always with the word "Pass") |
| Fail | `#C8382A` | breaks the quality limit (always with the word "Fails") |
| Pending | `#B9C4CF` + `//` hatch | not yet settled (always with the word "Pending") |

Rules: highlight one thing, grey the rest. Pass and fail are never shown by colour alone,
because red and green sit in the colour-blind floor band. No brand colours, gradients,
shadows or 3D. One axis per chart, never two y-scales.

## 3. Pick the form from the point

| The point | Form |
|---|---|
| Ranking against a limit (cost per result, failure rate) | Horizontal bars sorted by value, limit as a dashed ink line labelled on the line |
| Two values per item (before/after, two regions) | Dumbbell or slope chart |
| Where people drop out | Funnel as horizontal bars with the step-to-step % between steps |
| Where money goes (budget split, unallocated remainder) | Waterfall: total, allocations, remainder |
| Change over a video or over time | Line with the key moment shaded and annotated |
| One number is the story | A stat panel, not a one-bar chart |

## 4. Marks and labels

- Bars 0.55 of the band, square ends, 2 px white gap between adjacent bars.
- Lines 2 px; markers 6–8 px only where labelled.
- Direct-label the values the title mentions, plus endpoints. Never label every point.
- Values sit in Ink, never in the series colour.
- Gridlines on the value axis only, Grid colour. No chart border, no tick marks.
- Font: DejaVu Sans (ships with matplotlib, so it renders the same everywhere). Title 18 pt bold,
  subtitle 11, labels 10.5, source 9.
- Figure 11.4 in wide, 160 dpi, white background. Left margin sized to the longest label.

## 5. Checks before you call a chart done

1. Every number on the chart appears in the CSV it was drawn from.
2. The title's claim is true for every row shown, and says "in this exercise" if it could read as a general law.
3. Nothing overlaps: open the PNG and look at it.
4. `python verify.py` passes.
