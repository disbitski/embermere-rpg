# Marshward | Worn Turn

## Design brief

Can the floor itself suggest the westward continuation without an arrow,
a new landmark or a change to the walking surface? Compare a plain stone
reference with a single fan of timeworn flags. Work **off the map**. This
is a surface proposal for review, not a request to replace the floor.

Two fresh, settled Unreal viewport views at horizontal FOV 90, roll 0:

| Station in cm | Pitch / yaw | What to preserve or investigate |
| --- | --- | --- |
| (2700,1500,260) | -10 / -90 | The far rim reads against the dark basin. The pale slab continues left without a clear change across the lane. |
| (2700,700,260) | -16 / -135 | The opening between the shoulders is visible; the two walking surfaces still read as one color. |

The editor grid and sprites do not count as guidance. The
[shared floor](MARSHWARD_REGRESSION.md#southern-return-floor-ownership)
has no step at this turn. The [existing stones](MARSHWARD_MARKER_FRAMING.md)
are outside the earlier sampled headings. This motivates a comparison,
not a finding that first-time walkers are lost.

Build a clean-room Blender model of the joined slab silhouette with the
authored dimensions. Use the corner (2700,0,0) as local origin, reflect Y,
and keep the top exactly level. Center a quarter-circle of worn sandstone
courses on a 420 cm bend, tangent to both straight legs. Vary joints and
broken corners; let the shoulders fade back into peat-green ground. Avoid
painted arrows, bright borders and raised steps. Keep the cue reversible.

Use the same mesh, light, camera and exposure for both conditions.
Only a local surface mask may change. Inspect both matched pairs plus a
close view. Reopen the saved source independently to verify scale, UVs,
mask, camera and level support. No export, Unreal material or map edit,
new placement, collision, travel or gameplay role. Keep the plain route
unless an uncoached traversal review and a separate decision justify more.

## Paired views

**Keep the level as it is. Retain the worn variant for review.** Looking
south, the pale stones begin to bend left before the far edge. Looking
diagonally, their far end continues along the connector rather than leading
into the basin. The darker perimeter still defines the edge of the slab.
The abrupt end of the last full stones could also look like a stopping
point. That is the main trade-off to check, particularly in reverse.

These are original Blender renders, **not Unreal screenshots**. The
reference uses the measured footprint and the ground color from the kit
with a subtle shared grain. The dark lower box is a simplified basin.
No dressing, UI, player, editor grid, Unreal sky or post-processing was
reproduced. Compare across a row, not against the game's brightness.

| Plain reference | Worn stone |
| --- | --- |
| ![Looking south over the plain approach](../ArtSource/Blender/Environment/MarshwardTreadStudy/approach_plain.png) | ![Stone runs start to bend left ahead of the rim](../ArtSource/Blender/Environment/MarshwardTreadStudy/approach_worn.png) |
| ![Diagonal across the level join](../ArtSource/Blender/Environment/MarshwardTreadStudy/diagonal_plain.png) | ![Diagonal along the westbound continuation](../ArtSource/Blender/Environment/MarshwardTreadStudy/diagonal_worn.png) |

![Five uneven stone runs with split faces and faded outer edges](../ArtSource/Blender/Environment/MarshwardTreadStudy/detail_worn.png)

## How it works

Open [MarshwardTreadStudy.blend](../ArtSource/Blender/Environment/MarshwardTreadStudy/MarshwardTreadStudy.blend).
The diagonal camera and worn version are selected for rendering. In the
joined floor's shader set **Wear** to 0 for plain or 1 for worn. Both
conditions use the same 90-degree horizontal lens, Cycles lighting, 24
samples and AgX transform. The detail view uses (2960,720,600), pitch -44,
yaw -127. Positions above use Unreal centimeters.

The [builder](../Scripts/blender/study_marshward_tread.py) makes two
tangents and a quarter circle. Each of five courses uses its own radius
to space the joints by distance rather than by angle. Shorter inside runs
and longer outside runs give the turn its fan. Seeded edge chips, occasional
splits and missing shoulder patches break up the pattern. The packed
1536-square non-color field uses red for wear, green for stone tone and
blue for apparent relief. Wear multiplies both color coverage and bump
strength. No displacement, added step, overlay mesh or authored collision.

The original two platforms occupy 768 and 384 square meters with 24 in
common. The study represents that union once: **1,128 m²**, 32 by 74 m
overall, 1.2 m deep, 20 triangles, one UV channel, one material. The
unbroken top stays at Z=0. The separate basin proxy does not own the turn.
The 20 m field has 1.302 cm texels. Its red channel integrates to 35.093 m²
of weighted coverage, not a proposed collision area or a player lane width.
The [source measurements](../ArtSource/Blender/Environment/MarshwardTreadStudy/tread_metrics.json)
include the mask digest and camera settings.

## Reproduction and checks

Use Blender MCP `blender_python_exec` with `transport=headless`,
`factory_startup=true`, the builder's absolute `script_path` and
`args.project_root` set to the absolute repository root. Build with no
input file in a disposable checkout: this writes the study outputs. For
read-only review, specify the saved source as `blend_file` in a separate
process and set `args.verify_only=true`. Keep the supplied images and
metrics beside it. No add-on session reset or external texture is needed.

- An initial underside UV wound backwards. Reflecting its V coordinate
  fixed the sign before acceptance. The final reopened Blender 5.1.2 file
  passed manifold, volume, pivot, scale, positive UV area, camera, packed
  mask and metrics checks. The stored mask agrees with the generator to
  half an 8-bit code. A separate inspection found all 28 pairs of UV face
  bounds separated. A bad UV and a 5 cm camera shift each failed in memory;
  restoring the values passed without writing the file.
- A second check reads the authored rectangles directly from
  [layout.json](../ArtSource/Blender/Environment/MarshwardGreybox/layout.json).
  The reopened floor returned 1,128 flat hits, 1,567 outside misses and
  21 level hits around the platform overlap. These are Blender geometry
  checks, not a simulation of Unreal collision.
- On the 1152 by 648 previews, 46,583 approach and 98,829 diagonal pixels
  differed by more than 0.03 in at least one decoded RGB channel. The upper
  228 rows differed by at most one output code, not exactly zero after
  denoising. This detects duplicate or mismatched controls, not recognition.
- The live Blender summary matched before and after isolated work. All 150
  selected host tests passed. The separate saved Causeway editor passed
  579 support and 1,104 clearance rays, 276 return owner checks plus six
  exclusive probes, 20 radial and 72 corner camera checks with controls,
  and 17 meshes / 31 dressing placements. The original viewport camera
  was restored. No dirty packages or PIE world remained. Both maps, the
  protected files, 76 retained source files and 34 installed Causeway
  packages were byte-identical. No export, import, placement, game settings,
  native automation, fresh package process or player run.

Before considering adoption, use the [uncoached lap](MARSHWARD_TRAVERSAL_CANDIDATE.md#hands-on-acceptance)
**before showing these images**. Record where the walker actually turned.
If a trial is approved, review in motion from both directions and check
the coplanar overlap explicitly: an override on only one cube can leave a
second plain surface competing at the same height. This study neither
selects an Unreal implementation nor establishes player acceptance.
