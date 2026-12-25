# Fenwatch Open Understory Study

## Brief

The [target circle review](COMBAT_FEEDBACK_CONTRACT.md#perimeter-review)
found a collision intersection near segment 13 at Marsh Prowler 02. A
settled Fenwatch inspection identified a **tall forked tree**, despite the
`FabPass_Wild_Bush_01` label. The trunk sits to the right of the creature
from the solo stance and crosses its body in a reverse view. This warrants
an isolated silhouette comparison, not a claim that the live target circle
is broken or authorization to replace a blocking tree with nonblocking art.

Study a low pair of original, outward-splaying marsh plants with a gap down
the middle. Use closed, faceted willow leaves, warm restrained seed tips and
dark stems, not sampled vendor geometry or textures. Use a shared origin at
the measured tree pivot (1680,1260,0), in cm. Keep the two tufts below 90 cm
and within 260 x 140 cm, with grounded stems, one UV channel, no collision
or navigation objects and at most 700 triangles combined. Hold the whole
study beyond the outer pulsing circle, including segment corners, with at
least 10 cm to spare. It is a design alternative, not a second placement.

Use the same illustrative ground, subject reference, cyan segment planes,
camera settings and light in each comparison. Include a narrow trunk gauge
derived from registered collision samples, the open alternative and a bare
control. Do not copy the vendor asset or confuse its collision shape with
its rendered crown. Check the two pulse extremes from both measured poses.
Reopen the isolated saved scene and repeat the geometry and sightline checks.
No export, map edit, package save, selecting an enemy, combat action or
integration is part of this study.

## What Is Actually In Fenwatch

The original [zone placement](../Scripts/place_fab_zone_pass.py) still owns
this wilderness placement. Settled registered editor readback found the
SoulCave `SM_S_Soul_bush` with `M_Soul_Bush` at (1680,1260,0), zero rotation
and unit scale. It has a bare branching silhouette, a `BlockAll` profile,
QueryAndPhysics enabled and overlap generation disabled. The actor bounds
span X=1419.26..1939.69, Y=1085.40..1438.87 and Z=0.21..593.81 cm. The broad
bounds cover the crown as well as the stem; they are not the trunk collider.
The same vendor mesh is used elsewhere, so a global mesh edit would be
especially inappropriate.

From Z=500 at the pivot the first Visibility hit was the tree at Z=325.
At the four cardinal points 70 cm away, the first hit was exact zone ground
at Z=0.0001. Sixteen inward rays from radius 100 cm to the pivot centerline
first hit the same tree. These are sampled distances from the pivot, not a
reconstruction of the collision hull:

| Z (cm) | +X | -X | +Y | -Y |
| ---: | ---: | ---: | ---: | ---: |
| 16 | 8.80 | 8.20 | 8.48 | 8.59 |
| 95 | 10.25 | 6.75 | 8.48 | 8.59 |
| 155 | 11.36 | 5.64 | 8.48 | 8.59 |
| 225 | 12.65 | 4.35 | 8.48 | 8.59 |

Both editor poses used 90 degrees horizontal FOV and zero roll. The actual
camera was set and read back before each settled, viewport-only capture.

| Pose | XYZ (cm) | Yaw / pitch | What the still showed |
| --- | --- | --- | --- |
| Solo stance 02 | (1225,1000,185) | 12 / -12 | The Prowler reads separately from the upright tree to the right, near the ground rim. |
| Reverse diagnostic | (1700,1660,185) | -90 / -10 | The trunk crosses the creature's midsection; part of the body and the head remain visible to the right. |

From each pose a Visibility ray to the home's center at Z=95 was clear
when ignoring only the owning Prowler. Rays to segment 13 at the two
sampled extremes, (1680.06,1251.48,16) and (1679.36,1256.78,16), first
hit the tree in all four cases. The clear reverse body-center ray alongside
the screened silhouette illustrates why a collision test cannot establish
painted visibility. Neither capture shows a selected target. The reverse
editor pose is not an approved second pull stance.

## Matched Comparisons

![Split sedge detail](../ArtSource/Blender/Environment/FenwatchUnderstoryStudy/split_sedge.png)

The [isolated scene](../ArtSource/Blender/Environment/FenwatchUnderstoryStudy/FenwatchUnderstoryStudy.blend)
uses a neutral center reference instead of a creature. The trunk gauge is
a plain 16-sided 8.6 cm radius cylinder up to Z=325, not a copy of the
measured tree. The bare control removes just the study foliage and gauge.
All six comparisons show the base pulse on an illustrative plane at Z=12.
The split sedge detail above instead uses Z=0 and no combat guides.

| View | Narrow trunk gauge | Bare control | Split sedge |
| --- | --- | --- | --- |
| Stance | [Gauge](../ArtSource/Blender/Environment/FenwatchUnderstoryStudy/stance_gauge.png) | [Bare](../ArtSource/Blender/Environment/FenwatchUnderstoryStudy/stance_bare.png) | [Open](../ArtSource/Blender/Environment/FenwatchUnderstoryStudy/stance_open.png) |
| Reverse | [Gauge](../ArtSource/Blender/Environment/FenwatchUnderstoryStudy/reverse_gauge.png) | [Bare](../ArtSource/Blender/Environment/FenwatchUnderstoryStudy/reverse_bare.png) | [Open](../ArtSource/Blender/Environment/FenwatchUnderstoryStudy/reverse_open.png) |

In the stance study, the two plants sit to the right of the reference,
with one farther away. In reverse, they frame the near arc instead of
placing a trunk across it. This loses the tree's high branching silhouette
and does **not** preserve its collision role. Do not substitute this mesh
for the saved actor. A future comparison needs separate approval and checks
for camera motion, vendor reuse, cover, collision, foliage density, target
presentation, painted pulse contrast, grounding and the normal pull routes.

## Geometry And Controls

The [builder](../Scripts/blender/study_fenwatch_understory.py) ran through
Blender MCP in isolated factory startup, with absolute `project_root`; a
second headless run opened the saved source with `verify_only=true`.
The [metrics](../ArtSource/Blender/Environment/FenwatchUnderstoryStudy/study_metrics.json)
record 238.36 x 85.54 x 74 cm, 576 triangles, six grounded stems, 24 folded
leaves, six seed tips, one UV layer, zero non-manifold edges and no authored
collision. The source uses a tree-relative origin in cm with Unreal Y
reflected. Only `Fenwatch_SplitSedge_StudyOnly` is the plant. Preview ground,
guide, trunk gauge, light, circle and cameras are never export roles.

The home is local (20,160,16). At the 152.789 cm measured radius, 3.5%
maximum pulse, 5.5 cm thickness, 48 tangent segments and 1.06 arc coverage,
the maximum segment corner radius is 161.236 cm. The entire plant lies
on the outward side of a line 189.06 cm from the home, guaranteeing at
least **27.824 cm** of horizontal separation even between pulse samples.
That bound applies to the saved home, not a moving enemy.

Independent mesh ray tests from two poses to 48 segment centers at each
pulse extreme found no candidate hits in 192 samples. The first full-height
east fan screened centers 7, 9 and 10 at minimum pulse in reverse and 9 and
10 at maximum. Reducing that fan's height to 65% kept its roots fixed and
cleared the samples. The narrower 8.5 cm gauge missed the minimum-pulse
stance sample; rounding the measured 8.5883 cm south reach outward to 8.6 cm
hit index 13 in both poses at both extremes. Both results are retained to
show sensitivity. The wider gauge also hits indices 34 and, at peak, 35 in
reverse. These are mesh proxies, not an Unreal visibility verdict. Neither
the center guide nor other scenery is a blocker in the Blender ray counts.

The independent reopen repeated topology, UV count/range, dimensions,
grounding, separation, and sampled ray checks. The live Blender scene
summary was unchanged before and after. Fenwatch's focused Prowler ring
support and pull-lane controls passed. The editor returned to clean Causeway
outside PIE, and both maps and protected files retained their exact hashes.
No FBX, placement, vendor edits, navigation, native build, package gate,
PIE, quest or gameplay acceptance was involved.
