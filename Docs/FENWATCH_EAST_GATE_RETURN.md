# Fenwatch East Gate Return

The existing timber gate at `(1080, 540, 0)`, yaw `20`, marks the return
from the wilderness to Fenwatch. Its 250 cm opening is distinct from the
solid cross-braced fences and their terminal stones. The gatewatch post is
separate roadside dressing, not a service, entrance, or map transition.

## Return Views

Three settled Unreal editor viewport stills on December 3 used Z=185 cm,
pitch -5, roll 0 and FOV 90. All were aimed back toward the existing gate.

| View | X, Y (cm) | Yaw | Observation |
| --- | --- | --- | --- |
| Wilderness centerline | 1680, 758 | -160 | Both tall posts and the span frame a continuous road and village buildings. The lower cross-braced fence reads as a boundary, not a second opening. |
| North shoulder | 1569, 1063 | -134 | The visible fence rails lead the eye to the taller opening; village roofs and the gatewatch shelter are visible beyond. Foreground roots and leaves occupy the lower edge. |
| South shoulder | 1791, 453 | 173 | Rock and canopy hide much of the right post and near shoulder. The span, left post, and village silhouette remain visible; this is the least explicit view of the opening. |

The existing initialized road-boundary suite passed its three clear opening
lanes and positive gate-support, fence, and boundary-stone controls. The
gatewatch suite also passed its structural, decorative-clearance, and
protected-route checks. Both emitted their success markers without Python
errors.

A separate return-direction check cast unfiltered Visibility rays from
gate-local X=+180 to -180 at Y=-100, 0, +100 and Z=140; all three cleared.
The matching reverse rays through the two fence centers, local X=+130 to
-130 at Z=118, first hit their respective saved fence actors. These are
threshold samples, not full approaches, capsule sweeps, or moving-camera
tests.

No placement, art, or collision change was warranted by these stills.
For an uncoached return, approach from the wilderness without a waypoint
prompt. Note whether the tall span and road distinguish the passable opening
from the fenced shoulders, especially when entering from the south. Report
where the rock or foliage hides the opening and whether the player tries to
cross a fence. Actual movement and camera clearance remain unverified.
