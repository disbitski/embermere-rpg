# Marshward Causeway Traversal Candidate

**Status (November 30, 2026): ready for hands-on traversal review, not
player-accepted.** Open `/Game/Maps/L_MarshwardCauseway_Greybox` explicitly.
Fenwatch remains the startup map. Causeway has no connected travel, encounter
or progression loop, swimming, or cross-level save behavior.

The candidate keeps the arrival island, raised crossing, broken ruin gateway,
eastern descent and southern connector. Its 53 static placements comprise
22 original roles and 31 dressing actors. There are 20 installed imported
mesh types, plus the Engine Cube; the 21 validated import packages include
the retained, unplaced original marker. The west basin pool and mud shore
are visual only; the original dry catch at Z=-120 remains solid.

## What Is Verified

| Evidence | Result | Limit |
| --- | --- | --- |
| [November 27 source/import audit](MARSHWARD_ASSET_QUALITY.md) | 18 retained Blender files and 21 declared exports matched the imported UV counts, pivot bounds, material slots, triangles and simple-shape counts. | Not UV packing, cooked collider parity or frame cost. |
| [November 28 static loop review](MARSHWARD_LOOP_REVIEW.md#integrated-review-2026-11-28) | Nine settled views covered arrival, crossing and return in both directions, ruin descent and the southern connector. No concrete visual blocker warranted a retune. | Not live camera motion or first-visit navigation. |
| [November 29 fresh package regression](MARSHWARD_REGRESSION.md) | Fresh Unreal process exited zero with the 21-package, 53-placement, full-width plus 75 cm buffer, marker parity and wet-peat checks. | Saved layout and collision ownership, not input or player feel. |
| November 30 live refresh | All 80 focused host tests passed. The settled map passed 579 support and 1,104 clearance rays, the positive marker control, all earlier art and route probes, plus lighting and budget audits. | Sampled geometry does not certify player-volume clearance, painted contrast or dynamic occlusion. |
| November 30 PIE smoke | Normal in-viewport PIE reached the Human Warrior HUD through Unreal Slate: level 1, 100/100 HP, 50/50 mana. PIE stopped cleanly. | Startup through the HUD only. No movement, physical input or player-camera acceptance was claimed. |
| [December 14 startup readback](#settled-pawn-on-arrival) | The local controller possessed a grounded Human Warrior on the Arrival Island at the expected horizontal origin and heading. | One settled pose after confirmation, not the spawn frame or a hands-on walk. |
| [December 15 active camera readback](#active-camera-on-arrival) | The PIE camera stayed at its full arm length, with the ramp and span entry projected on the horizontal centerline. | Numeric placement only; the available capture included editor-only markers. |

The current inventory is unchanged: 9,558 placed LOD0 triangles, 91 sections,
13 effective materials, 37 BlockAll and 16 NoCollision actors. The live log
at `/tmp/embermere-nov30-candidate-live-editor.log` contains the exact route
marker and `NOV30_CANDIDATE_FINAL_CLEAN`, with no November 30 Python errors.
Causeway was left All Saved outside PIE. Both maps, all 76 tracked Causeway
source files and the protected save/keeper files are unchanged. No new import,
fresh package process, native run or Fenwatch suite was needed for this review.

## Settled Pawn On Arrival

On December 14, normal in-viewport PIE started on Causeway with no spawn
override. An Unreal Slate Enter press confirmed the fresh Human Warrior,
and the HUD showed level 1, 100/100 HP and 50/50 mana. No movement input
was sent and Chronicle was not used. The readback used the PIE world
`/Game/Maps/UEDPIE_0_L_MarshwardCauseway_Greybox`, not the editor world.

| Observation | Readback |
| --- | --- |
| Saved start in the PIE copy | (0, 0, 100) cm, yaw 90 degrees |
| Possession | Local `EmbermerePlayerController` owned the `EmbermereCharacter` |
| Settled pose | (0, 0, 90.150) cm; pawn and controller yaw 90 degrees |
| Movement and capsule | Grounded, zero velocity, 88 cm half-height, capsule bottom at Z=2.150 cm |
| Unfiltered downward Visibility ray | First hit `Marshward_ArrivalIsland` at Z=0 |

The settled capsule center is not expected to remain at the PlayerStart
actor's Z=100. This measurement does not reconstruct how it got to the
floor or establish player movement, camera clearance, or cooked startup.
It provided no reason to move the start or change gameplay. PIE stopped,
and a new editor-world run passed 579 support rays, 1,104 clearance rays,
all existing controls, and the 17-mesh/31-placement dressing check. Both
maps and protected files stayed unchanged; the editor ended with no
dirty packages and no active PIE session.

## Active Camera On Arrival

On December 15, normal in-viewport PIE reached the fresh Human Warrior HUD
through the picker. No movement, camera override, or Chronicle action was
used. The live PlayerCameraManager targeted the possessed character and
matched its FollowCamera location at (0, -450, 90.15) cm. Pitch and roll
were zero, yaw was 90 degrees, and FOV was 90 degrees. The 450 cm spring
arm was at full length with no collision correction.

The local player's projection placed these authored points inside the
3062 by 1791 pixel viewport (rounded to the nearest pixel):

| Sample | World XYZ (cm) | Viewport XY (px) |
| --- | --- | --- |
| Arrival ramp foot | (0, 900, 0) | (1531, 1002) |
| First span entry | (0, 1500, 120) | (1531, 871) |
| West ruin pillar | (-500, 6800, 570) | (1641, 790) |
| East ruin pillar | (500, 6800, 470) | (1421, 812) |
| Lintel | (-280, 6800, 1050) | (1592, 685) |

The ramp and span points were horizontally centered; the pillar points
fell to either side. Projection does not show whether points are hidden
by the player mesh, terrain, or HUD. The viewport-only capture taken
during PIE included the editor PlayerStart icon and axis gizmo, so it is
not accepted as a gameplay frame. Actual player-view readability and
camera motion still need hands-on review. No camera settings were changed.

After PIE stopped, 579 support rays, 1,104 clearance rays, all route
controls and the 17-mesh/31-placement dressing check passed. The editor
ended with no dirty packages; both maps and protected files were unchanged.

## Southern Turn Camera Samples

The separate [camera diagnostic](../Scripts/validate_marshward_south_camera_unreal.py)
reads the saved Causeway in the settled editor, outside PIE. It uses the
configured pawn's 450 cm nominal spring arm, 12 cm sphere and Camera channel.
Three visibility probes first verify the expected Z=0 floor owners. Each
camera sweep starts 88 cm above that floor (the default capsule half-height)
and extends backward from the supplied view direction. No actors are ignored.

| Position (cm) | Sampled view yaw |
| --- | --- |
| East return (2700, 700) | -90, 90 |
| Corner (2700, 0) | -90, -135, 180 and 0, 45, 90 |
| South connector (2200, 0) | 180, 0 |

At pitches -10 and -25, all **20 sweeps** were clear on December 5. A
separate horizontal sweep from `(-450, 650, 88)` hit `Marshward_ArrivalMarker`,
proving the Camera-channel path detected the known blocker. All 25 focused
host tests passed, including five for sample geometry. The diagnostic emits
`EMBERMERE_MARSHWARD_SOUTH_CAMERA_DIAGNOSTIC_COMPLETE` and reports the actor
for each blocked sample, should a later scene produce one.

Run the script through the editor's Python Output Log after Causeway is
fully loaded. This is a set of fixed sweeps, not an active spring arm, a
continuous orbit, or proof of how the turn reads. The separate existing
route suite passed 579 support rays, 1,104 clearance rays and its controls.
The map, gameplay camera, and route guards are unchanged.

## Hands-On Acceptance

Start normal PIE from PlayerStart and confirm a fresh character in the
picker. Use normal movement and camera controls. Do not load or save
Chronicle, use a spawn override, or change map settings. Give a first-time
tester only the prompt: **"Explore the ruin, then find your way back to
where you started."** Do not show them the route below until after they
describe where they expected to go.

| Check | What to record |
| --- | --- |
| Uncoached first lap | At the ruin, which continuation looked intended: east descent, back across the bridge, the north gateway, or something else? At the southern junction, where did the path appear to go before turning the camera? Note hesitation and backtracking, not just whether the tester eventually returned. |
| Guided laps, both directions | Follow arrival ramp -> crossing -> ruin island -> east ramp -> lower eastern platform -> south connector -> arrival; reverse the complete loop. At both ends of each ramp, report any snag, unintended drop, jump needed or abrupt camera shift. |
| Southern turn camera | Walk the corner both ways while panning from the incoming leg toward the next leg. Report the direction and first spot of any camera pull-in, loss of the onward floor, or hesitation, even if you can keep walking. |
| Markers and approach | Pass the shoulder markers in both directions while turning the camera naturally. Note any camera compression, clipping, or momentary loss of the ramp or the next landmark. The marker can be prominent without obscuring where to go. |
| Off-route cues | From the walking lane, check that reeds, scrub, the pool and the mud shore do not hide the route edge or look like a shortcut. Report any place where shadow or similar-colored platforms make the next step unclear. |

For each check record **pass / issue / not tested**, the first location
(named segment and direction), the input or camera move, and what happened
versus what you expected. Stop PIE after the walk without saving. Reproduce
any issue in the same direction before proposing a narrow change; leave
unobserved checks open rather than treating a clean smoke test as acceptance.
