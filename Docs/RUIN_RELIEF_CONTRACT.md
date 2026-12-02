# Ancient Ruin Relief Contract

The broad west-facing surface of `FabPass_Ruin_Wall_A` is visually blank from
the first Marsh Prowler approach. A small project-owned carved relief may give
the ruin a distinct identity without adding another freestanding obstacle in
the combat pocket.

## Ownership

- `SM_EmbermereAncientRuinRelief_01` is decorative world art only. It owns no
  collision, navigation, targeting, AI, quest, interaction, reward, loot,
  service, or persistence behavior.
- `FabPass_Ruin_Wall_A` remains the structural wall and retains its existing
  transform and collision. The relief is a separate, removable actor; do not
  resave or modify the raw vendor package.
- The relief uses shared project-owned stone, moss, iron, and restrained ember
  materials. It should read as old carved masonry, not a quest marker or a
  second cyan target circle.

## Placement And Acceptance

- Mount the asset on the wall's west face at `(2302, 350, 0)`, yaw `90`, at
  unit scale. Its ground-level pivot and shallow depth keep it close to the
  wall without protruding into the first Prowler's combat space.
- The accepted authored render mesh is `206 x 55.805 x 216` cm, 2,900
  triangles, one UV channel, zero non-manifold edges, and four shared
  stone/moss/iron/ember materials. The faint ember shard is a carved ruin
  accent, not a marker, prompt, or target indicator.
- Author with a deterministic reviewed Blender script, applied transforms,
  one UV channel, manifold render topology, and an explicit triangle budget.
  Import through classic `FbxFactory`, remap to project-owned materials, save
  the mesh package, and validate it in a fresh commandlet.
- It has **zero authored simple colliders** and the placed component uses
  `NoCollision`. Verify both the saved package and initialized editor actor;
  the existing wall must still give a positive collision hit.
- Inspect from the normal road approach and from the first solo-pull stance.
  The first Prowler, its nameplate and cyan circle, the ruin silhouette, and
  all three accepted solo-pull lanes must remain readable and clear.
- Preserve the existing saved map, 53 Fab actors, all other original art,
  daylight, terrain, services, and player routes. No new gameplay data or save
  fields are permitted in this slice.

## Eastern Approach Review

Four settled editor viewport stills from the saved map on December 2 use
Z=185 cm, pitch -5, roll 0 and FOV 90. These are fixed observations, not a
walk, a player-camera replay, or a test of targeting.

| View | X, Y (cm) | Yaw | Observation |
| --- | --- | --- | --- |
| Village side of the gate | 800, 438 | 20 | The gate frames the road and ruin. A distant creature is visible farther right, but the first Prowler is not identifiable in this still. |
| Just beyond the gate | 1170, 550 | -17 | The carved panel reads on the wall; a foreground rock obscures most of the first Prowler. |
| First-pocket road staging | 1350, 0 | 27 | The relief and first Prowler can be distinguished, though the foreground rock still covers part of the creature. |
| First solo-pull stance | 1530, -50 | 40 | The near Prowler's head, shoulders and body read separately from the wall seal; the seal remains a bright background detail. |

Two unfiltered Visibility rays from each camera to the saved first Prowler's
XY at Z=95 and 185 first hit `Embermere_RoadGate_01` on the village side.
Both rays returned no hit in each of the other three views. These point
samples do not contradict partial rendered occlusion, and the gate hits
do not mean the center opening is obstructed. Neither result measures
screen-space visibility across the whole character silhouette.

The initialized relief suite passed three clear relief rays and three solid
wall hits. The separate pull-lane suite passed six player-width segments at
two heights, three clear aggro sightlines, grounded pillar cover, and the
positive fence control. The relief did not warrant a content change. On a
hands-on walk, note where the first Prowler becomes recognizable, and whether
the rock or bright seal makes it hard to read once the nameplate and target
circle appear. Normal moving-camera, targeting and combat behavior were not
tested here. No PIE, package checks, or native suite were rerun.
