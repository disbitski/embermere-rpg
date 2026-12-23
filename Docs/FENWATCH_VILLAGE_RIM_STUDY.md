# Fenwatch Village Ground Rim Study

## Measured Baseline

The initial village view shows a round, raised-looking ground patch. The
settled Fenwatch editor readback on December 23 identified it as the original
`Safe_Area_Ring`, not a walking platform:

| Actor | Mesh | Location | Scale | World Z bounds | Collision |
| --- | --- | --- | --- | --- | --- |
| `Zone_Ground_Embermere_Glen` | Engine Plane | (0,0,0) | (90,90,1) | 0 | BlockAll, QueryAndPhysics |
| `Safe_Area_Ring` | Engine Cylinder | (-1800,-850,8) | (8,8,0.08) | 4..12 | NoCollision |
| `Combat_Pocket_Ring` | Engine Cylinder | (2100,800,8) | (15,15,0.08) | 4..12 | NoCollision |

All three use the same saved `M_EmbermereGround` material, have zero
rotation and overlap generation disabled. The ground material computes
moss and the dirt path from world XY, not individual mesh UVs. The village
ring is an 800 x 800 cm visual-only legacy blockout cylinder; it is not
safe-zone or navigation authority. The existing saved-map validator
already requires both visual rings to remain NoCollision.

A settled viewport at (-2320,-1150,185), yaw 30, pitch -12, roll 0 and
FOV 90 shows the rim's dark side and shadow in front of the village
props. The continuous terrain path crosses the raised-looking edge.
Seven unfiltered downward Visibility probes at radius 320, 380, 395, 400,
405, 420 and 480 cm along the southwest radial line (direction from the
ring center toward the saved start) hit exact zone ground at Z=0.0001.
Five unfiltered rays from radius 480 to 320 at Z=1, 6, 10, 95 and 155
were clear. No sampled collision obstruction or support loss was found.
The rim and its apparent separation are a visual issue; walking was not
performed.

## Source Study Brief

Compare three options in a new isolated Blender scene, without changing
the existing meshes, material, collision or map:

- Reconstructed 32-sided comparison cylinder of measured radius 400, bottom
  Z=4 and top Z=12. This approximates the saved silhouette, not an export
  of the Engine asset.
- Independent 32-sided shallow closed surface with the same radius and
  centered ground-level origin. Flat inner surface at Z=1.5 to radius
  350, taper to Z=0.5 at radius 400, bottom Z=0.25. One UV channel, no
  collision objects, no new gameplay or material authority. This models
  reduced visual separation, not a traversable ramp.
- Bare ground control. Because the original path is world-position based,
  a separate visual mesh may not be necessary; compare the alternatives
  before adopting any geometry or removing the existing marker.

Use the same illustrative world-XY moss/path shader on the preview ground
and both discs, with fixed lighting and a camera at the measured view
relative to the ring center. Match the path line and width from the saved
material builder; do not claim exact Unreal color or shadow parity. This
source-only comparison must not export or import any candidate. Retain
the current safe/combat rings and actual ground until a separate approved
integration review checks route visibility, physical camera/footing,
depth precision, overlap/nav, and unchanged gameplay authority.

## Comparison And Verification

The independent [source scene](../ArtSource/Blender/Environment/FenwatchVillageRimStudy/FenwatchVillageRimStudy.blend)
contains the reconstructed reference and the candidate, not an exported
Engine asset. The [builder](../Scripts/blender/study_fenwatch_village_rim.py)
ran in an isolated headless Blender MCP process with factory startup.
Three matched renders share the illustrative world-XY path shader and
local camera (-520,-300,185), yaw 30, pitch -12 and horizontal FOV 90:

| Comparison | Preview | Observation |
| --- | --- | --- |
| Raised | [Raised ring](../ArtSource/Blender/Environment/FenwatchVillageRimStudy/raised.png) | A distinct faceted side interrupts the continuous path. |
| Shallow | [Tapered surface](../ArtSource/Blender/Environment/FenwatchVillageRimStudy/shallow.png) | The edge becomes much less distinct; the dirt lane continues across it. |
| Bare | [Ground only](../ArtSource/Blender/Environment/FenwatchVillageRimStudy/bare.png) | The same dirt lane continues without a raised outline. |

The shallow option is 800 x 800 x 1.25 cm, 192 triangles, one UV channel,
zero non-manifold edges, no authored collision, centered origin and exact
profile from the brief. The reference is 800 x 800 x 8 cm, 128 triangles,
one UV and zero non-manifold edges. A separate headless run reopened the
saved file and verified the [metrics](../ArtSource/Blender/Environment/FenwatchVillageRimStudy/study_metrics.json),
positive closed volumes, exact taper vertex rings, shared preview material
and expected render visibility. The live Blender scene readback before
and after was unchanged. No existing source or Unreal asset was edited.

The bare control suggests the extra cylinder may not be needed to paint
the road, and avoids a second close-to-ground surface. Review that option
first in a separately approved editor comparison rather than assuming the
new mesh should be imported. The isolated renders omit village props and
cannot determine gameplay zone readability, target-ring contrast, shadow
parity or depth precision in Unreal.

The existing initialized five-owner interaction, Still Waters and Mara
arrival gates all passed after the measured rim probes. An initial readback
used a nonexistent overlap getter and was rejected before mutation; the
accepted pass used the `generate_overlap_events` editor property and had
no Python error. Both maps and protected user files remained byte-identical;
Causeway was left All Saved outside PIE. No fresh package, native, host
suite or gameplay run was needed for this independent source study.
