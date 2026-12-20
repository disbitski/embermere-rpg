# Fenwatch Communal Well Approach

The south-commons well and its separate rest service share the saved
location (-950, -1600, 0). The well is static presentation art; the
[rest service contract](REST_SERVICE_CONTRACT.md) retains gameplay authority
and a 300 cm service radius.

## Approach Views

Three settled editor viewport stills on December 19 used Z=185 cm,
pitch -5, roll 0 and FOV 90. Distances below are from the sampled
standing center at Z=95 to the saved service origin, as in the existing
interaction approach validator.

| View | X, Y (cm) | Yaw | Service distance (cm) | Observation |
| --- | --- | --- | --- | --- |
| West staging | -1400, -1600 | 0 | 459.9 | Full roof, crest, bucket and curb read as a well, distinct from the neighboring shelter. |
| Vendor bypass | -1260, -1530 | -13 | 331.7 | The bucket and open shaft are prominent; part of the roof and nearer curb are outside the frame. |
| Rest stance | -1180, -1600 | 0 | 248.8 | Close view of the bucket and shaft; the roof crest is partly cropped and the green ground is visible inside the shaft. |

The middle view is within the controller's 350 cm radius but outside
the well's own 300 cm service radius; only the last sampled stance is
inside both. These are measured distances, not interaction outcomes.

All three downward Visibility probes hit the saved zone ground at Z=0.
Unfiltered rays from the eye-height origins toward the service at Z=90
were clear. The existing initialized five-owner interaction approach
suite passed its ten terrain supports, thirty player-width rays, five
stance sightlines and positive fence control. Separate calls to the
existing well trace helpers passed six exact solid controls and three
shaft/decorative clears, without reloading the settled map. No Python
errors occurred in the review. Both maps and protected files remained
unchanged, and the editor returned to saved Causeway outside PIE.

The well is recognizable in these stills. The green ground visible in
the shaft is a potential depth/readability art study, not a collision
defect or a reason to change service behavior. The stills do not show the
gameplay marker, channel or healing bloom, or demonstrate moving camera
clearance. In a normal voluntary rest playtest, approach from the west
and note where the marker becomes legible, whether the well looks usable,
and whether the roof or nearby shelter interferes with the camera. Keep
the existing rest and presentation acceptance separate.

The [independent shaft depth study](FENWATCH_WELL_SHAFT_STUDY.md) compares
a low matte insert against green ground in Blender. It has not been
exported or adopted into Fenwatch.
