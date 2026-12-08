# On-screen reference analysis

An analysis of 18 reference images supplied by the maintainer, in my own words. The images are copyrighted, so they stay local in the gitignored folder `LCARS-Terminal.de-Guideline/Sample-Display-Screens/`. Filenames carry the maintainer's descriptors, including the split ratios. Rules confirmed here carry the source tag `screen`.

All measurements are by eye from the images. Treat proportions as accurate to about 5 percentage points and pixel sizes as relative, not absolute.

## What the images are

The images are of mixed provenance, and that affects how much weight each one carries. My first reading of some images was wrong, and the maintainer corrected it. The table below reflects the corrected provenance.

| Kind | Images | Weight as evidence |
| --- | --- | --- |
| Film or episode still | Nemesis research console, TNG "Sins of the Father" science console | Strongest. Shows the screen as it appeared on camera. |
| Photograph of a physical panel, prop, or print | TNG nav console, TNG operations console, TNG "Descent" sensor graphic, DS9 Defiant panel, Voyager nav console, Voyager duty roster print, Voyager Mission Ops I and II (a screen-used prop in a display case) | Strong for layout and shape. Colours depend on the photo's lighting, so hues are only approximate. |
| Screenshot of an authorised 3D reproduction | First Contact bridge (all five), TNG rear panels, TNG engineering warp panel, Picard engineering and science stations | Strong for layout and style. Per the maintainer, the Roddenberry Archive built these from original production drawings and scans. They are still rebuilds, so small details may differ from what was on camera. Several show on-screen controls such as "Hide Controls" or "Crew Chair". |

## Per-image notes

| Image label | Look | What it shows | Nearest layout |
| --- | --- | --- | --- |
| TNG nav console | classic | Large peach and orange blocks along the top, each with a tiny numeral at its bottom-right. Facing elbows in the middle. A radial dial on the left. Many small pill buttons in groups, led by large numerals. At least 6 hues. | top and bottom bar split |
| TNG operations console | classic | A top row of big panels with tiny captions at the bottom. One tall sweep. A lower band of pill groups with large numeral columns. Pale lavender, peach, gold. | top and bottom bar split |
| TNG rear panels | classic | Three screens, each with a pale top bar and a title in gold at the right end: MISSION OPS, ENVIRONMENT, ENGINEERING. A pill group and a text block inside. | thick sidebar, one per screen |
| TNG "Descent" science console | classic | A sensor graphic: gold title at the top right, tables of numbers, a large line-drawn globe in the centre, two lavender side columns. | 1/3 : 2/3 |
| TNG "Sins of the Father" console | classic | A small crew shot. Two list displays with bright outlines on an upper wall panel, and a pill grid below. Low resolution. | not analysable in detail |
| TNG engineering warp panel | classic | A long panel. Two capsule shapes with leader lines at the top left. A long horizontal pipe-like bar through the middle. Stacked pill rows at the lower left and right. | symmetrical dual bracket |
| DS9 Defiant panel | classic | Three columns. The left and right columns hold pill grids and small tables. The centre column is tall and filled with numbered pill rows. Curved shoulders divide the columns. | 3 columns |
| Voyager nav console | classic | A wide panel with a dial at the left. Two long parallel horizontal arms across the middle with small labels in the gap between them. Block rows of varied lengths across the top. | top and bottom bar split |
| Voyager Mission Ops I and II (screen-used prop) | classic, muted | Two near-mirror screens. A top bar with a rounded cap at each end and a gold title block. A black display with a purple grid and a ship diagram. A control strip underneath. | symmetrical, two halves |
| Voyager vertical readout print | classic | An orange, pink and lilac readout. A title at the top right in gold. A two-column list. Pill groups under it. | list |
| Nemesis research console | classic | A film still. A large dark display with a narrow coloured sidebar at the left, about 20% of the width, and a small panel on the right. | thick sidebar, 20 / 80 |
| First Contact bridge 1 | classic and muted | A wide recreation: upper screens above a lower deck. Rounded elbow frames in blue-grey, lavender, and cream. | top and bottom bar split |
| First Contact engineering I | classic and muted | An upper screen with a data-analysis graph, a two-panel stack on the right, a lower deck with a radial dial and pill rows. Labelled 70 / 30. | top and bottom bar split |
| First Contact environment | classic and muted | Two equal displays side by side at the top (stellar cartography and vessel status). The lower deck is similar. Labelled 50 / 50. | even two halves |
| First Contact science I | classic and muted | A wide screen. A list area on the left, about 60 to 66%. A narrower display on the right with a title at the top right. Labelled 66 / 33. | 2/3 : 1/3 |
| First Contact science II | classic and muted | Stacked screens. The upper screen splits about 60 / 40 at the top. | 2/3 : 1/3, mirrored |
| Picard engineering station | Picard | Three tall screens. Light grey and white frames, a dark navy field, orange-red and cyan accents. A 3D ship and a warp-coil render in cyan. | display with side columns |
| Picard science station | Picard | Three screens. A central schematic and holographic globe. Frames are thin and doubled. A title at the top right on the right screen. | display with side columns |

## What the screens confirm

- **Thick-to-thin frames and swept elbows (GEO-01, GEO-02).** Every classic panel is built from large coloured blocks that turn through an elbow into thin arms. The thin arms are roughly one fifth to one tenth the depth of the large blocks. The ruleset's 160px to 28px ratio of about 5.7 to 1 sits at the gentle end of that.
- **Facing sweeps (GEO-07).** The TNG nav console and the Voyager nav console both show two elbows facing each other in the middle of the panel.
- **Caps (GEO-03, BTN-01).** Short bars and buttons end in round caps. Many buttons are half-capped bullets: a flat tab or numeral block joined to a pill. Panel edges end square. The Voyager Mission Ops art caps the ends of its top bar because the bar stops inside the frame.
- **Title cutouts at the top right (TYP-05, TYP-07).** The rear panels, Mission Ops, the First Contact stations, and the readout print all put a large gold title at the right end of the top bar, with black around it.
- **Labels at the bottom-right of blocks (TYP-06).** The big blocks in the nav and operations consoles carry a small numeral at the bottom-right.
- **Segmented bars (STR-03).** Top bars are broken into blocks of different lengths with thin black gaps, and the segments carry tiny labels.
- **Density (DEN-02, DEN-03).** The physical panels carry far more than 50 small parts, and the black fields are packed with pills. The recreations and the Picard stations show the same density.
- **Sparse accent in the Picard look (CLR-05).** The Picard stations use light grey, white, and navy, with orange-red and cyan as the only accents. That matches the `modern_accent` palette strategy.
- **Two parallel arms with labels between them.** The Voyager nav console shows this clearly. It supports the divider design in `top_bottom_bar_split`.

## What the screens contradict or complicate

These findings are not yet applied to the ruleset except where noted.

| Rule | Finding | Suggestion |
| --- | --- | --- |
| CLR-01 (colour cap) | Classic panels carry more than 5 colours. Measured counts are below. | **Applied.** The cap is now strategy-based: 5 for single hue and modern accent, 8 for classic multicolour, with 6 or fewer as the aim. |
| TYP-04 (two text colours) | On black, the large numerals take the colour of their pill group (pink, purple, orange, white). Text colour varies. | Keep as a SHOULD. Note that classic numerals follow their group's colour. |
| TYP-03 (exactly three sizes) | The screens show tiny labels, large numerals, and large titles, plus mid-size readouts. DEN-04's three or four tiers fits better. | No change. TYP-03 already applies only to functional mode. |
| SPC-01 (gap) | By eye, the black gaps are about a quarter to half of a thin arm's thickness. The old 6px default against a 28px arm is about 21%, at the low end. | **Applied.** The default is now 8px, about 29%. The range stays 4 to 12px. |
| Layout proportions | The 20 / 80 split in the Nemesis console and the 40 / 60 in the Voyager nav console sit outside the ruleset's ranges. | Applied. The sidebar range is now 15 to 25% and the left zone of the 1/3 : 2/3 variant is 33.3 to 40%. |
| Frame at the junction | The "Sins of the Father" still shows two list displays side by side whose bright frames meet at the seam. The image is small (400 by 300), so this reading is tentative. The DS9 Defiant panel supports it: curved shoulders divide its three columns. | **Applied.** New variant `junction_split_displays`, an alternative to the outer-frame splits at any ratio. |
| Even 50 / 50 split | The First Contact environment station is two equal halves, each with its own frame and title. No layout variant covered it. | **Applied.** New variant `even_split_two_displays` with a template. |
| Gradients and 3D | The Picard stations show 3D and holographic cyan renders. The Voyager art uses a dark purple grid with a soft gradient. | Consistent with FLT-03 as a SHOULD. No change. |

## Colour counts, measured

To test the colour cap, I counted distinct colours in the photographs and reproductions with a script. It looked at lit, saturated pixels only (so black and grey fields are excluded), grouped them by hue, saturation, and brightness, and counted the groups that covered a given share of the coloured area. Lighting casts in the photographs shift hues, and tints of one colour count separately, so the numbers are rough.

| Image | Colours covering at least 8% of the coloured area | At least 4% | At least 2% |
| --- | --- | --- | --- |
| TNG nav console | 3 | 4 | 5 |
| TNG operations console | 3 | 4 | 6 |
| DS9 Defiant panel | 4 | 5 | 9 |
| Voyager nav console | 3 | 8 | 11 |
| Voyager Mission Ops (prop) | 6 | 8 | 8 |
| Picard engineering | 3 | 6 | 9 |
| Picard science | 3 | 7 | 7 |

Reading the table:

- The colours a viewer notices (the 8% column) number 3 to 6. The colours present at all (the 2% column) number 5 to 11, because tints and small accents add up.
- A cap of 8 sits at the 4% column's maximum for the classic production photographs. It admits every classic screen in the set, and 6 or fewer is the typical count a viewer notices.
- The Picard figures are inflated by blue-greys that count as saturated, so they do not argue against the cap of 5 for the modern-accent strategy. A hue-family count on the same images gives 3 to 4 families, dominated by blue-grey with red and cyan accents.
- The method is crude. It supports raising the cap, but it does not pin down the right number.
## Limits of this analysis

- The reproductions are rebuilds from production material, not footage. They carry strong weight for layout, but a detail that appears only in one of them deserves a second source.
- Colours in photographs of backlit panels shift with lighting and exposure. I recorded colour families and not hex values.
- I did not measure pixel sizes. Statements about ratios are by eye.
- The "Sins of the Father" image is too small to analyse in detail.
