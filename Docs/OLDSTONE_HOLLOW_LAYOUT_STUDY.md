# Oldstone Hollow: Entry, Court, Overlook

**Paper study only.** Oldstone Hollow is a proposed third site, not a map
or a destination visible from Causeway. The first visit should reveal a
small ruin court below the entry and a higher shelf that looks back across
it. The player can retrace every step without jumping, dropping, or using
an interaction.

## One Route

North is +Y. Coordinates are study-local centimeters, with the entry floor
at Z=0. The row order describes the outbound centerline; the return uses
the exact reverse. The sketch is not to scale.

```text
                        N (+Y)

                                           H  Far threshold
                                           |
    Blind court wall                       |
    D  Court ---- E ===== ascend ===== F -- G  Overlook
    |
    C  Descent toe
    ^
    B  Descent lip
    |
    A  Entry
```

| Point | X | Y | Floor Z | Transition or cue |
| --- | ---: | ---: | ---: | --- |
| A | 0 | 0 | 0 | Squared entry mouth with open daylight behind it on return. |
| B | 0 | 600 | 0 | First ramp lip; keep the split crest visible ahead. |
| C | 0 | 1200 | -120 | Descent ends before the court turn. |
| D | 0 | 2000 | -120 | Flat court turn. A split crest on the blank north wall is a reference, not an opening. |
| E | 400 | 2000 | -120 | East ramp starts beyond the court landing. |
| F | 1600 | 2000 | 120 | Ramp ends at the start of the upper landing. |
| G | 2000 | 2000 | 120 | Overlook turns north on the flat. Frame the far threshold ahead and the court behind. |
| H | 2000 | 3000 | 120 | Flat, turnable end at a visibly closed threshold. No portal or usable door. |

B to C descends 120 over 600; E to F rises 240 over 1,200. Both have a
nominal 20% grade, the same rise/run ratio as the Causeway greybox ramps.
The next study, if approved, starts with a **600 cm clear width** on runs
and ramps, and **800 x 800 cm flat turning areas** at D, G and H. D's and
G's pads meet the east ramp at X=400 and X=1600 without overlapping the
slope. H leaves 400 cm of flat floor beyond its center before the closed
face. These are provisional dimensions. Start with Causeway's 75 cm
dressing setback beyond lane bounds; that clearance is not a substitute
for the player's camera envelope. No ArtSource or editor assets are needed
for this study.

## Wayfinding In Both Directions

- **Entry to court:** from A and B, keep a clear axial view toward the
  raised split crest. The visible grade and open court floor should read
  as the next step; do not make the blind wall look like an onward gate.
- **Court to overlook:** the side opening must show supported ramp floor
  before the player turns east. Carry the floor edge through the flat turn
  so the turn does not depend on a material color break. The far threshold
  becomes visible on the upper shelf, not as a competing cue from entry.
- **Overlook to entry:** the far threshold is an endpoint, not connected
  travel. The player turns on H's flat floor, returns to G, and sees the
  ramp opening across the upper landing. At D, the entry mouth should frame
  the climb back. The only descent is back down the ramp; the overlook edge
  is closed, not a shortcut into the court. Use the visible ramp at F instead
  of adding a drop or an alternate traversal mechanic.

## Evidence And Gates

- Causeway's [configured routes and ramps](MARSHWARD_CAUSEWAY_GREYBOX.md#layout)
  inform the dimensions; they do not verify this proposal. Its
  [two-direction stills and uncoached walk plan](MARSHWARD_TRAVERSAL_CANDIDATE.md)
  separate first-visit turns and moving-camera checks from trace evidence.
  Use the same evidence split if an Oldstone blockout is ever approved.
- The [distant-vista review](MARSHWARD_DISTANT_VISTA.md) leaves no route
  through Causeway's north opening. This study leaves that horizon and all
  existing assets, maps, startup behavior and saves unchanged.
- Before any prototype, get approval for a separate standalone test map and
  obtain hands-on Causeway route, ramp and return feedback. Before dressing an
  approved blockout, verify support and clearance across full lane widths and
  joins, then test entry/court/overlook visibility and normal camera motion
  in both directions. Include a positive blocked-edge control. The 450 cm
  spring arm makes the landing and edge turns a separate check from foot
  clearance. Test whether an uncoached player sees the ramp and can return
  unaided, without treating the closed threshold as a portal.
- Only route adjacency, grade arithmetic and the relationship to existing
  contracts were reviewed on paper. No collision, sightline, camera, or
  player-acceptance result is claimed. Encounters, connected travel and
  persistence remain out of scope and need separate approval and contracts.
