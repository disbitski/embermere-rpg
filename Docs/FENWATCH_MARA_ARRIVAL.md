# Fenwatch Mara Arrival

The initial Fenwatch view should lead a new character toward Mara without
making her greeting or quest interaction available from across the village.
The original quest giver retains all dialogue, quest and reward authority;
the colocated [keeper presentation](NPC_PRESENTATION_CONTRACT.md) observes
that authority and supplies the contextual greeting.

## Saved Start and First View

On December 22, the settled saved map contained one
`PlayerStart_Embermere_Village` at (-2400, -1200, 95) with yaw 32, pitch
0 and roll 0. Mara's saved quest owner is at (-2050, -850, 140), her art
wrapper at (-2050, -850, 0), and the greeting widget at Z=235. Her bearing
from the start is 45 degrees, 13 degrees to the right of the start yaw.

Two viewport-only stills used Z=185, pitch -5, roll 0 and FOV 90:

| View | X, Y (cm) | Yaw | Observation |
| --- | --- | --- | --- |
| Saved start | -2400, -1200 | 32 | Mara and her staff are visible slightly right of center, in front of the open shelter; the other two NPCs read separately to the left. |
| Midpoint | -2315, -1105 | 44 | Mara occupies the near center with the shelter behind her; the shield-bearing NPC still reads separately. |

The two stills are editor eye-height views, not the active third-person
camera or painted quest and greeting widgets. No art or layout retune was
warranted from these observations.

## Greeting Before Interaction

Using standing center Z=95, the saved 420 cm greeting radius is measured
from the wrapper origin and the 350 cm F radius from the quest owner.
The native range methods use three-dimensional actor distances. The
following are geometric results, not observed widget or F behavior:

| Sample | X, Y (cm) | Greeting distance (cm) | Mara F distance (cm) | Range state |
| --- | --- | --- | --- | --- |
| Start | -2400, -1200 | 504.0 | 497.0 | Neither |
| Midpoint | -2315, -1105 | 379.8 | 370.5 | Greeting only |
| Existing Mara stance | -2230, -1010 | 258.9 | 245.0 | Greeting and Mara F |

No other existing F owner is in range at any of these three samples.
The local approach guard already used the staging point (-2450, -1210),
not the actual saved start. It now also validates the real start-to-stance
connection, including the opening greeting-only range window:

- Require one named PlayerStart at the saved location within 0.1 cm per
  axis, level pitch/roll within 0.1 degree, and Mara within its forward
  90-degree horizontal cone. This checks facing, not camera projection.
- Reuse the board-to-well connection's three-lane support sampling and
  unfiltered width checks. The approximately 255 cm segment has 12
  downward samples (three intervals per lane) requiring exact zone ground
  and less than 2 cm altitude error, plus six clearance rays at Z=95/155.
- Read the actual greeting origin, radius, enabled state and widget
  location. Require the three distinct range states above and clear
  unfiltered Visibility rays from start and midpoint at Z=185 to the widget
  anchor. The existing stance F sightline and all five owner checks remain.

The guard is part of `validate_fenwatch_interaction_approaches_unreal.py`.
Host fault injection initially passed faulty missing/duplicate starts,
reversed or shifted start, missing start ground, blocked midpoint greeting
sightline, and too-small/too-large greeting ranges. The revised validator
rejected them; all eight approach tests and all 114 selected host tests
passed. The initialized map passed exact `EMBERMERE_MARA_ARRIVAL_SUCCESS`,
`EMBERMERE_STILL_WATERS_CONNECTION_SUCCESS` and the existing five-owner
interaction marker, without Python errors. Both maps and protected user
files were byte-identical afterward; the editor returned to clean Causeway
outside PIE. No package, native, gameplay or PIE rerun was made.

The first-visit hands-on check still needs a normal new character to
recognize Mara, see the greeting appear before entering interaction range,
and use physical F at the intended stance. Record any camera clipping or
marker/greeting contrast issue; samples cannot certify moving-camera
clearance, NoCollision visual occlusion or actual widget behavior.
