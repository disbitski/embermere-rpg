# Causeway Marker Framing

## Comparison brief

The [loop review](MARSHWARD_LOOP_REVIEW.md#integrated-review-2026-11-28)
leaves a practical question: does the existing warm stone appear **before**
the southbound walker starts turning west, or does it confirm the new
heading only after the turn has begun?

Compare the retained blockout and installed carved marker at the same three
saved roles using the [southern camera samples](MARSHWARD_TRAVERSAL_CANDIDATE.md).
Measure the isolated projected footprint, frame-edge clipping and change in
outline. Include a straight approach, the diagonal and the exit, plus reverse
controls. Separate heading from art: the same camera, scale and projection
must apply to both meshes. Read only the render meshes in isolated Blender;
omit collision helpers. Do not edit either source, export replacements, add a
sign, or change the route. A clear frame in this study is not painted
contrast, level occlusion, player recognition or approval to replace art.

## Finding

**Keep the carved stone. Neither version previews the west exit in the
straight or diagonal samples.** At the corner the arrival stone comes into
frame after more than half of the turn. In the west-facing sample it can
confirm the heading. Changing the carving back to the blockout at the same
locations would not bring a marker into those earlier frames.

At both pitches, all three marker envelopes are outside the horizontal
frame looking south on the eastern return, looking south or southwest
at the corner, and looking east at the corner or on the connector.
That is ten empty views out of twenty. The other ten have the **same
marker identities** in both versions. No shared pixel changed owner.

| Corner view | Blockout | Carved | Lost / gained |
| --- | ---: | ---: | ---: |
| South, either pitch | 0 | 0 | 0 / 0 |
| Southwest, either pitch | 0 | 0 | 0 / 0 |
| West, pitch -10 | 1,974 | 1,941 | 63 / 30 |
| West, pitch -25 | 2,537 | 2,512 | 63 / 38 |

Counts are isolated first-hit pixel centers, not a visibility score. Only
the arrival stone contributes in the two west views. At -10, 17 samples
hit the old projecting inset and 42 hit the new diamond. The relief can
change surface detail without widening the view. As a reverse control,
looking northeast from the corner at -10 catches the return stone alone
(1,840 versus 1,836). Looking north there catches both return and ruin.

At the halfway heading, even the arrival stone's rightmost projected
bounding-box corner falls about 98 pixels left of frame at -10 and 142
at -25. This is not a subpixel miss. Sampling the second half of the
turn in one-degree steps, the first **vertex** strictly inside the frame
appears at 50 degrees from south at -10, or 52 degrees at -25, for both
versions. The eye follows the boom arc; it is not fixed at the pawn pivot.
These samples do not time the first painted pixel or a player's glance.

## Reproduction

From the project root, run the [read-only comparison](../Scripts/audit_marshward_marker_framing.py)
with a separate factory-startup Blender process:

```sh
blender -b --factory-startup --python-exit-code 1 --python-expr \
  'import sys,runpy; sys.path.insert(0,"Scripts"); runpy.run_path("Scripts/audit_marshward_marker_framing.py",run_name="__main__")'
```

The Blender MCP run loaded only the named 36- and 352-triangle render
objects in a separate process. It used the existing three stations,
ten headings across those stations, pitches -10 and -25, a pivot 88 cm
above ground and a 450 cm arm. The reference frame is 1280 by 720 with
90-degree horizontal FOV and square pixels. Inverse yaw and local Y
reflection convert Unreal rays to source space, ignoring the old kit's
preview placement. Each mask records the closest triangle along each
candidate ray. The relief subset is local |Y| > 54.01 and 240 < Z < 400 cm.
The two meshes keep their 180 by 140 by 520 cm envelopes; the original
foot starts 0.000031 cm above zero, within the 0.001 cm source check.

The independent check used Unreal's read-only
`ProceduralMeshLibrary.get_section_from_static_mesh(mesh, 0, 0)` for each
loaded package. Reflected source and imported position sets matched to
0.001 cm (24 and 192 unique positions, respectively). A separate world-space
forward projection intersected each imported triangle with horizontal
pixel-center scanlines and unioned the spans. Per-role counts and both
directions of outline difference agreed exactly across all 20 frames.
This cross-check did not classify relief or test lighting. The live check
also matched all three carved actors, unit scales, locations, rotations,
shared material, paired bounds and body-box parity.

## Limits and playtest

Eight new host controls include a separate box-versus-plane check covering
all 30 excluded role/view pairs. All 138 selected host tests passed. In
the settled editor the 20 camera sweeps were clear with three supports
and a positive blocker. All 579 support and 1,104 clearance rays, six
body hits, six decorative clears, arrival controls and the 17-mesh,
31-placement dressing check passed. The editor remained clean outside PIE.
No source, import, map, C++, lighting or navigation change. No fresh
package, native automation or PIE run.

Keep the [first lap uncoached](MARSHWARD_TRAVERSAL_CANDIDATE.md). Ask
where the walker decided to turn **before** mentioning a landmark. On a
second pass, note when the stone becomes recognizable relative to that
decision and whether the ramp or edge drops out while rotating. The
isolated masks omit the rest of the level, shading, HUD and motion.
