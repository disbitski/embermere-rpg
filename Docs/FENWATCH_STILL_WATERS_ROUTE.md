# Fenwatch Still Waters Route

The road notice board and the communal well have independent interaction
owners. The Still Waters objective asks the player to complete a rest at
the well; accepting it does not supply a navigation route. Preserve the
existing board and rest service contracts rather than extending their
reach or altering the quest to compensate for a visual obstruction.

## From Mara to the Board

The [arrival check](FENWATCH_MARA_ARRIVAL.md) reaches Mara from the saved
PlayerStart. A straight line from that start to the board stance is **not**
the route contract. All six horizontal probes at Z=95 and 155 cleared on
that diagonal, yet four of 42 downward probes hit the village table and one
hit the stool. The table's collision bounds top out at Z=77.4. Even starting
at Mara's stance, a straight approach clips her lamp on the +35 cm lane at
both heights. Leave the furniture in place.

The initialized approach validator checks one alternative around the
shelter. From Mara, go along its west side, then turn toward the road.
Standing centers are at Z=95 cm. Distances use all three axes and the
controller's 350 cm interaction radius across the five saved owners.

| Sample | X, Y (cm) | In F range | Distance to board service (cm) |
| --- | --- | --- | ---: |
| Mara stance | -2230, -1010 | Mara only | 1010.2 |
| Bend | -2230, -380 | None | 687.3 |
| Road midpoint | -1845, -415 | Board only | 338.0 |
| Board stance | -1460, -450 | Board only | 234.8 |

The two legs add 24 and 27 downward first hits on the zone ground within
2 cm of Z=0, plus six clear width rays per leg. The center at the bend is
sampled on both legs. At both the bend and midpoint, the Z=185 ray toward
the board must first hit the saved road board mesh, while the line to the
enabled marker anchor at Z=305 must be clear. The Still Waters service,
not the artwork, owns F. At the midpoint the additional eye-to-service
check targets Z=90. No actors are ignored. Duplicate interaction labels
are rejected before they can collapse into a single candidate.

Three settled editor views at Z=185, roll 0, FOV 90 showed why the turn
matters. From spawn (-2400, -1200), pitch -5, yaw 41.5 toward the service,
Mara and the shelter dominate the view. The shelter also blocked the direct
marker ray there. At the bend (pitch 0, yaw 5) the crest and notices stand
apart from the shelter. At (-1695, -637.5), pitch -5, yaw 70, they are
framed between a tree and a post. The last pose is a separate viewing
position, not a required waypoint.

The previous checks missed injected furniture, a floor gap, a blocking
post, a covered F line, missing or substituted board art, a screened
marker and duplicate service labels. The expanded tests also reject a
disabled or shifted marker and competing services at the bend or midpoint.
All 156 selected host tests and 16 initialized suites passed, including
`EMBERMERE_MARA_BOARD_CONNECTION_SUCCESS` and the existing arrival and
board-to-well controls. This checks sampled geometry and interaction
ranges, not a continuous capsule sweep, rendered marker text or quest
acceptance. On a first visit, try finding the board without route hints.
Record when you recognize it, whether F addresses the board and whether
the camera clears the shelter. No map, quest or interaction logic changed.

### Where the Marker Rays End

`UEmbermereInteractableComponent::CreateWorldMarker` attaches its text to
the owner's root. `MarkerHeight` is a **local** Z offset. Adding 305 cm to
the service's world Z only works when its local up vector points straight
up at unit length. The saved Still Waters service uses SceneRoot at
(-1560, -260, 0), yaw -35, level and unit scale. Its actual transformed
offset ends at **(-1560, -260, 305)**. No misplaced marker was found.

The package checks cover placement, the marker switch and local height.
Those values can all survive a vertical scale change. At half height, for
example, the old check could see clear sky at Z=305 while the attachment
would be at Z=152.5. The approach check now transforms (0, 0, MarkerHeight)
through the service's world transform, requires the result within 0.1 cm
of the intended point above the owner, and aims both rays at the measured
point. The mesh hit, F origin and quest ownership remain separate.

Against the previous check, simulated half-height, sideways displacement
and inverted up all escaped detection. A small in-tolerance shift also
showed that neither ray followed the actual anchor. Both regression tests
now pass. All 158 selected host tests and all 16 initialized Fenwatch suites
passed, including both marker rays. The editor checks the predicted text
origin, not rendered glyphs, camera contrast or physical interaction.

## Connecting the Stances

The December 21 review used the saved Fenwatch map, without starting PIE
or accepting a quest. The direct standing route connects the board stance
(-1460, -450) to the west well stance (-1180, -1600), about 1184 cm.
The line from the board eye position at Z=185 to the well service origin
at Z=90 first hit `Embermere_FenwatchPracticeDummy_TrainingYard_01`.
The line between the standing centers at Z=95 was clear. This distinguishes
a blocked look toward the well's center from a blocked walking route.

Two settled viewport stills were inspected at Z=185, pitch -5, roll 0,
and FOV 90:

| View | X, Y (cm) | Yaw | Observation |
| --- | --- | --- | --- |
| Commons midpoint | -1320, -1025 | -76.3 | Vendor stall at left and the dummy at right frame an open ground lane. The well roof, crest and upper winding mechanism are recognizable beyond the dummy; part of the curb is screened. |
| Well approach | -1236, -1370 | -38.8 | The crest, winding beam, suspended bucket and circular curb read together without the dummy in the foreground. |

A capture at the board stance with yaw -76.3 was requested, but the image
was not available for inspection. The first view from the board therefore
remains a hands-on question. These are static editor views, not player
camera footage. The direct center ray is not a painted occlusion measure.

## Initialized Route Guard

`validate_fenwatch_interaction_approaches_unreal.py` previously checked
each service's local approach independently. It now also checks the
connection between the two existing stances:

- Six unfiltered Visibility rays span the full segment at offsets -35, 0,
  +35 cm perpendicular to the walking direction, at Z=95 and Z=155.
- Thirty-nine downward rays sample the same three lanes, including both
  ends, with twelve equal intervals (less than 100 cm). Every probe must
  first hit `Zone_Ground_Embermere_Glen` within 2 cm of Z=0.
- Existing five-owner selection, range, stance, ground, clearance and
  positive fence controls remain in place.

The host fault-injection tests failed against the old validator: a missing
midpoint floor hit, wrong support actor, wrong floor height, and offset
obstruction all went undetected. All three tests passed with the connection
guard installed, along with all 109 selected host tests. The initialized
saved world then passed the exact
`EMBERMERE_STILL_WATERS_CONNECTION_SUCCESS: 39 terrain supports, six player-width rays`
and existing `EMBERMERE_FENWATCH_INTERACTION_APPROACHES_SUCCESS` markers,
with no Python error. No actor was ignored in the probes, spawned, moved,
or saved. No new native automation, package gate or gameplay test ran.
Both maps and protected user files remained byte-identical; the editor
returned to Causeway, clean outside PIE.

These are discrete samples along one possible walking line, not a capsule
sweep, navigation guarantee, or proof of actual quest wayfinding. The
first-visit playtest should accept Still Waters normally, find the well
without coaching, note whether the practice dummy delays recognition, and
check the moving camera through the gap. Record whether the well's marker
becomes legible before reaching its normal service radius. Do not infer a
need to move the dummy or add a directional marker from the static ray.
The separate [well shaft study](FENWATCH_WELL_SHAFT_STUDY.md) remains
unadopted; the [well approach](FENWATCH_WELL_APPROACH.md) and original rest
and quest acceptance checks still apply.

## When F Reaches the Well

Being able to address the well does not mean a rest can start. The
controller chooses the closest clear interaction owner within **350 cm**.
The [rest service](REST_SERVICE_CONTRACT.md) checks **300 cm** separately.
Both use 3D distance from the character center, not floor-plan distance.
The initialized approach check now verifies that the placed well's rest
component actually references the reviewed communal-well data.

On the saved board-to-well centerline, a read-only survey in 120 intervals
found the following examples. The fractions run from the board stance
to the west well stance, with standing Z=95 cm.

| Fraction | Nearest clear F candidate | Distance (cm) | Within rest radius |
| --- | --- | ---: | --- |
| 60/120 | Armsmaster | 141.6 | No |
| 75/120 | Quartermaster | 263.6 | No |
| 95/120 | None | n/a | No |
| 100/120 | Well | 349.7 | No |
| 108/120 | Well | 298.0 | Yes |
| 120/120 | Well | 248.8 | Yes |

At 100/120 the controller can select the well, but the service can still
ask the player to move closer. At 108/120 the distance check passes.
These are samples, not exact transition points. Other owners and empty
space along the walk are intentional possibilities, not test failures.

The permanent check covers the last 50 cm, at 50, 25 and 0 cm back from
the stance, on the same -35, 0 and +35 cm lanes. It reuses the three end
supports and center stance check, adding six ground probes and eight
diagonal sightlines from Z=185 to the service at Z=90. All nine centers
were 218.0 to 294.5 cm from the well. Each requires zone ground, both
distance checks and a clear well ray. A closer visible candidate wins F;
a clear tie depends on iteration order. Reject either here, while allowing
a covered closer owner or a clear farther one.

The previous approach check missed a foreign support and a low obstruction
at (-1225.83, -1559.70), plus a missing service component, empty data and
substituted data in host fixtures. All five faults now fail validation.
All 163 selected host tests and 16 initialized suites passed, including
`EMBERMERE_WELL_ARRIVAL_SUCCESS` and the original 39/6 connection control.
This is sampled editor geometry, not a continuous movement or rest test.
No F press, resource change, quest progress or gameplay adjustment was
required. On a normal visit note when the player first tries F, which
owner answers and whether any move-closer feedback makes sense.
