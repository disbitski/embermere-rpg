# Marshward Causeway Consolidated Regression

November 29, 2026. Revalidated the unchanged standalone Causeway in a
fresh Unreal process, then checked support and clearance in the separately
relaunched editor. The gates found no regression that warranted a content
change. They do not establish physical traversal, finished travel or
cross-level persistence.

## Fresh Saved Packages

The initialized editor had no dirty map or content packages and no PIE world.
After quitting gracefully through Unreal's Python-mode Output Log, both the
real editor's exit and the absence of a listener on MCP port 8123 were
verified. From the project root, the fresh check used:

```zsh
DEVELOPER_DIR=/Applications/Xcode_26.1.1.app/Contents/Developer \
  "/Users/Shared/Epic Games/UE_5.8/Engine/Binaries/Mac/UnrealEditor.app/Contents/MacOS/UnrealEditor" \
  "$PWD/Embermere.uproject" -Unattended -NoSplash -NullRHI \
  "-ExecutePythonScript=$PWD/Scripts/validate_marshward_greybox_unreal.py" \
  -Abslog=/tmp/embermere-nov29-causeway-packages.log
```

The process exited zero without `LogPython: Error`. The four explicit
success markers report:

| Marker suffix | Verified contract |
| --- | --- |
| `PACKAGE_SUCCESS` | 21 imported mesh packages including the retained unplaced greybox marker; 20 installed imported types; 53 placements (22 original roles and 31 dressing); standalone map with no quest, service or save authority. |
| `MARSH_PACKAGE_SUCCESS` | 17 dressing mesh types, full-width corridors plus 75 cm of clearance from visible dressing bounds, and the exact pool/shore exception. |
| `WAYMARKER_PARITY_SUCCESS` | Carved marker bounds of 180 x 140 x 520 cm and original 120 x 100 x 440 cm collision box at Z=220, with baseline rotation. |
| `WET_PEAT_SUCCESS` | Opaque ten-node material graph, one noise level, basin-only override and no displacement or physics authority. |

The validator also rechecked the original layout and PlayerStart. This is
fresh-process evidence, distinct from the initialized placement-validation
run in the [November 28 loop review](MARSHWARD_LOOP_REVIEW.md).

## Initialized World And Smoke

The project launcher reopened Unreal with MCP on 8123. The saved Causeway
map was loaded in its own Output Log submission; the live checks ran after
an editor frame/tool boundary. The complete suite passed **579 support and
1,104 clearance rays**, the positive marker control and every existing art
and route control. These include the nine positive arrival landmark rays,
15 platform and 10 basin supports and 24 sampled clearance rays on the
eastern shoulders, plus five pool and twelve shore basin first hits.

The budget audit matched 53 placements, 9,558 placed LOD0 triangles and
91 render sections, with 37 BlockAll and 16 NoCollision actors and 20 box
and 32 convex shapes on collision-enabled components. The lighting audit
matched two lights, 13 effective materials and 91 owner slots, including
exact basin/pool/shore ownership. Neither audit measures frame cost.

Normal floating PIE reached the Human Warrior picker and stopped. Its
640 x 394 preview did not yield a new character-confirmation, HUD, or
player-camera check. Unreal returned to the correct Causeway map, All Saved
and outside PIE, with empty dirty-package lists. The initialized check
logged no Python errors; its snapshot is
`/tmp/embermere-nov29-causeway-live-editor.log`.

## Preservation And Remaining Checks

All 80 focused host tests passed. The 76 tracked files in the three Causeway
source folders matched the starting commit by SHA-256, and the 18 Blender
source hashes also matched the [November 27 audit](MARSHWARD_ASSET_QUALITY.md).
Both maps, the protected save and the keeper material matched their recorded
hashes. No Blender source audit, FBX import, C++ build, native test suite or
Fenwatch validation suite was rerun.

The [loop review](MARSHWARD_LOOP_REVIEW.md) remains the static visual evidence.
During a hands-on walk, check the southern turn without route coaching, both
ramp joins and moving-camera room past the shoulder markers. Sampled rays
do not certify those behaviors or the visual clearance of NoCollision art.

## Ordered Route Preflight

The route and dressing validators now check the ten ordered waypoints
against the authored platform tops, span, and the low and high endpoints of
both ramps before testing the route. This keeps each fixed corridor width
attached to the intended leg. The existing sampling, widths, and 75 cm
dressing buffer are unchanged.

An in-memory fixture that shortened the final leg by 10 cm reached the
first support trace before the fix, despite no longer closing at arrival.
The same fixture is now rejected before tracing or checking dressing assets.
Host tests also reject a reversed loop, a shifted ramp endpoint, and a stale
waypoint after a ramp move. All 91 selected host tests passed. No map or art
changed.

On December 8 the updated validators ran in the initialized Causeway editor
outside PIE. `EMBERMERE_MARSHWARD_TRACES_SUCCESS` reported 579 support rays,
1,104 clearance rays, and the positive marker control; the existing arrival,
shoulder, and dressing controls also passed. The initialized dressing check
reported `EMBERMERE_MARSHWARD_MARSH_PACKAGE_SUCCESS`: 17 meshes, 31 placements
including the pool shore, and full-width corridors plus the 75 cm buffer.
No Python errors were logged for the run. `DEC08_CAUSEWAY_RESUME_CLEAN`
confirmed no dirty map or content packages, and both map and protected file
hashes matched. This was a live editor check, not a fresh-process package
run or a physical traversal test.

## Ramp Support Ownership

The route validator previously accepted an interior hit at the expected
height even when the hit came from a different actor. In an isolated host
fixture, substituting platform hits at the correct height on either ramp
let the route loop finish. The validator now requires the exact saved
arrival or return ramp actor to be the first hit at all 36 existing ramp
interior samples (six stations across three lanes per ramp). The 2 cm
height check remains in force. The interior rule does not require a ramp
hit at a shared endpoint, where an adjoining surface can be coplanar.

On December 9 all 94 selected host tests passed. In the initialized editor,
`EMBERMERE_MARSHWARD_RAMP_SUPPORT_OWNERS_SUCCESS` confirmed the 36 exact
owners, and the existing route suite again passed 579 support rays,
1,104 clearance rays, and all controls with no Python errors. No sample
positions, tolerances, content, or save files changed. This is first-hit
evidence at sampled points, not a continuous walk or capsule sweep across
either ramp join.

### Ramp Join Ownership

Each shared endpoint now accepts the exact saved ramp or its specific
neighbor: arrival island at the lower arrival join, span 01 at the upper
arrival join, ruin island at the upper return join, and east return at the
lower return join. The lower return readback hit the ramp in two lanes and
the east platform in the third, so requiring only one owner would reject
valid support. The same height from a third actor no longer passes. The
existing height tolerance and probe positions remain unchanged.

The host fixture accepted an unrelated actor on all four joins before the
fix. The revised check rejects each substitution and accepts either intended
owner. On December 10 all 95 selected host tests passed, and the initialized
editor reported `EMBERMERE_MARSHWARD_RAMP_JOIN_OWNERS_SUCCESS`: 24 endpoint
hits at 12 unique positions, visited from both adjoining legs. The 36
interior owner checks, 579 support rays, 1,104 clearance rays, and all
existing controls also passed. No maps or packages were changed. This
still does not establish continuous player support or camera clearance.

### Ramp Interior Walkability

The same 36 interior support hits now have to pass the configured pawn's
native `CharacterMovementComponent.IsWalkable` check as well as ownership
and height. The validator uses the movement component on the map's
configured default pawn class, without spawning a pawn or changing the
sample positions, trace channel, or tolerances. Ramp join ownership
remains a separate check.

On December 16 both ramp tops returned an impact normal Z of 0.980581
(about 11.31 degrees from flat), against the pawn's default threshold of
0.710000 (about 44.77 degrees from flat). The native check accepted the
ramp samples and rejected a separate side hit on the Arrival Waymarker
with normal Z=0. The host regression first showed that the old validator
would accept a hit with the correct owner and height even when the
movement check rejected it; the new validator rejects that case on both
ramps. All 101 selected host tests passed.

The settled editor reported `EMBERMERE_MARSHWARD_RAMP_WALKABILITY_SUCCESS`
for all 36 hits, plus the full 579 support / 1,104 clearance route suite
and 17-mesh/31-placement dressing check. No Python errors or dirty
packages were reported for the run. Both maps and protected files were
unchanged. The slope test applies to these ray hits, not capsule travel,
step-up at a join, or a hands-on walk.

## Crossing Deck Join Support

The flat crossing's existing route samples hit the six span-to-span joins
on 100 cm stations at Y=2100, 2700, 3300, 3900, 4500 and 5100. The
settled editor confirmed that all seven spans meet at those bounds and
have their tops at Z=120. At each exact join, one of the two adjoining
actors supplied the first hit, so that hit alone could not verify both
edges.

The validator now probes 2 cm south and north of each join in the same
three lanes (X=-50, 0 and 50). Each of the 36 additional downward
Visibility rays must first hit the proper span and satisfy the existing
2 cm height tolerance. No actors are ignored. Host fixtures withheld
support on either side of the first join and substituted a third actor
at the right height near the final join. The old loop missed all three
faults; the additional checks reject them. The original 579 support and
1,104 clearance rays are unchanged.

On December 17 all 103 selected host tests passed. The settled editor
reported `EMBERMERE_MARSHWARD_DECK_SIDE_SUPPORT_SUCCESS` for all 36 hits
and passed the existing route and 17-mesh/31-placement dressing suites.
Both maps and protected files were unchanged, and the editor ended with
no dirty packages outside PIE. These are discrete edge samples, not a
continuous capsule sweep or a hands-on walk.

## Pawn Support Collision Responses

Visibility hits and saved profile names alone do not establish that the
loaded floor and the configured character capsule block one another.
The live route preflight now checks the four walking platforms, two
ramps and seven deck spans (13 roles). It resolves the configured pawn
class, requires query collision on the capsule and each support, and
requires a Block response in both directions using their object channels.
No pawn is spawned, and no collision response or profile is modified.

On December 18, the native configured capsule was Pawn with
QueryAndPhysics enabled; each walking support was WorldStatic, with
query collision and a blocking response to Pawn. The capsule blocked
WorldStatic. Host fixtures demonstrated that the earlier route could pass
its geometry probes even if a visible span ignored Pawn, the capsule
ignored or overlapped WorldStatic, or the capsule had no query collision.
All 106 selected host tests passed with the new preflight.

The settled editor reported `EMBERMERE_MARSHWARD_PAWN_SUPPORT_RESPONSE_SUCCESS`
for all 13 roles, along with 579 support rays, 1,104 clearance rays, all
existing controls, and the 17-mesh/31-placement dressing check. Both maps
and protected files remained unchanged, and the editor ended clean outside
PIE. These are component settings and discrete trace results, not a
moving capsule sweep or a physical traversal.

## Blocked Clearance Diagnostics

A blocked route-clearance ray now reports the first blocking actor label,
the one-based route leg, signed lateral lane offset, probe height above the
route, and world-space impact point in centimeters. If Unreal supplies a hit
without a resolved actor, it reports that explicitly. The earlier error gave
only the destination ground sample, which could be beyond the obstruction.

The host fixture reproduces both a named blocker and an unresolved actor
without modifying the map. All 96 selected host tests passed on December 11.
The saved Causeway still passed 579 support rays, 1,104 clearance rays, and
all controls in the initialized editor, with no dirty packages or Python
errors. This changes failure reporting only; traces, collision, and physical
playtest requirements are unchanged.

## Live PlayerStart Route Alignment

The fresh-package validator already checked the saved start; the live route
validator previously reached its first collision trace with a missing,
duplicate, shifted, or reversed PlayerStart. The live preflight now requires
exactly one PlayerStart at the first route waypoint plus 100 cm of elevation,
facing the first leg. The saved layout therefore expects (0, 0, 100) and a
yaw of 90 degrees, using the existing strict 0.1 cm per-axis and 0.1 degree
tolerances. No spawn transform, route sample, or package contract changed.

On December 12 the isolated host cases failed before the fix and passed
after it. All 99 selected host tests passed. In the settled editor,
`EMBERMERE_MARSHWARD_ROUTE_START_SUCCESS` passed along with 579 support
rays, 1,104 clearance rays, all existing controls, and the 17-mesh,
31-placement dressing check. The accepted run logged no Python errors
and ended outside PIE with no dirty packages. Both maps and the protected
files matched their original hashes. This is a read-only initialized
check, not proof of actual pawn spawn, movement, or a fresh package run.

## Arrival Origin Support

The route leaves and returns to the arrival origin at (0, 0, 0). Its
existing three-lane endpoint probes visit five positions: the center
twice and the points 50 cm to either side on each axis. All six first hits
in the settled editor were the saved Arrival Island at Z=0. The South
Return starts at X=100 cm, so it is not an alternate owner at these points.
The separate arrival-vista ground check at (500, -450, 0) still accepts
either original surface at their coplanar overlap.

An isolated host fixture substituted a wrong actor at the right height
for each of the six endpoint hits in turn. The old validator reached
the marker control each time. The new check requires the exact Arrival
Island actor without changing the existing 2 cm tolerance or probe
positions. All 100 selected host tests passed.

On December 13, `EMBERMERE_MARSHWARD_ORIGIN_SUPPORT_OWNER_SUCCESS`
confirmed all six hits. The settled editor also passed the full 579
support / 1,104 clearance suite, all existing controls, and the 17-mesh,
31-placement dressing check. No Python errors or dirty packages were
reported in the run. Both maps and protected files remained byte-for-byte
unchanged. This proves sampled editor-world support, not a spawned
pawn's footing or a hands-on walk.

## Southern Return Floor Ownership

**The southern turn is level, with no authored step or material change
across the approach.** In the loaded map, both unrotated Engine cubes
use `M_MarshwardGreyboxGround`, BlockAll and QueryAndPhysics. Their tops
overlap for 200 cm along the approach, rather than meeting at a single
edge. Dimensions below are measured world bounds in cm.

| Platform | X | Y | Z |
| --- | --- | --- | --- |
| EastReturn | 2100 to 3300 | 400 to 6800 | -120 to 0 |
| SouthReturn | 100 to 3300 | -600 to 600 | -120 to 0 |
| ArrivalIsland | -1300 to 1300 | -1100 to 1100 | -120 to 0 |

Settled editor viewport views at (2700,1500,260), pitch -10/yaw -90 and
(2700,700,260), pitch -16/yaw -135, roll 0, showed a pale continuation
to the left of the southbound approach. The outer edge against the lower
basin was more distinct than the join across the lane. The grid and editor
icons are not player cues. Keep the [marker study](MARSHWARD_MARKER_FRAMING.md)
separate from first-visit recognition: ask where the walker turned after
an uncoached lap, not whether they saw a particular sign.

### What the route now checks

Height alone could pass if an unrelated collider took over the floor.
The last two legs now check the first hit against the saved platform
footprints. The three lanes contribute 192 samples heading south
and 84 heading west, counting the corner on each leg. These 276
checks reuse the original support rays. The ramp toe keeps its ramp or
platform rule and the final origin still requires ArrivalIsland.

At X=2650, 2700 and 2750, either EastReturn or SouthReturn is valid at
Y=400, 500 and 600. Six extra downward rays require **SouthReturn at
Y=398** and **EastReturn at Y=602**, two centimeters outside the overlap.
No actor is ignored. Every sampled top must stay within the original strict
less-than-2 cm tolerance. The live readback at all seven rows (including
402 and 598) gave Z=0 and normal Z=1 in each lane. EastReturn happened
to win every sampled tie; that ordering is not a requirement. Similarly,
either SouthReturn or ArrivalIsland is valid within their shared footprint.
First hits do not establish the condition of a hidden second surface.

### Verification

The old host fixture reached the later marker control in 19 invalid cases:
eight foreign floors at the right height, four misplaced named supports,
six wrong owners just outside the shared strip and one missing edge hit.
The new check rejects those cases and both signs of a 2 cm edge step.
Both valid overlap preferences pass. All 143 selected host tests passed.

On December 28 the settled editor reported
`EMBERMERE_MARSHWARD_RETURN_OWNER_SUCCESS: 276 route owners, 6 exclusive-side supports, no ignored actors`.
All 579 route supports, 1,104 clearance rays, positive marker and earlier
controls passed, including reciprocal pawn responses on 13 roles. All 20
nominal southern camera sweeps cleared with three supports and a positive
blocker. The separate 17-mesh, 31-placement dressing check retained the
full widths plus 75 cm. The editor finished clean on Causeway outside PIE.
No layout, content or collision changes, fresh package process, native run,
PIE or physical traversal. This checks sampled support, not continuous
clearance, moving-camera behavior or player recognition.
