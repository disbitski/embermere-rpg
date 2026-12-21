# Fenwatch Still Waters Route

The road notice board and the communal well have independent interaction
owners. The Still Waters objective asks the player to complete a rest at
the well; accepting it does not supply a navigation route. Preserve the
existing board and rest service contracts rather than extending their
reach or altering the quest to compensate for a visual obstruction.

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
