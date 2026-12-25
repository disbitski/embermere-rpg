# Embermere Combat Feedback Contract

Floating combat feedback is a short-lived view of an outcome that combat has
already committed. It is never a second hit resolver and never a replacement
for the target frame or bottom-left combat log.

## Authority Boundary

`UEmbermereCombatComponent` remains the only owner of ability validation and
application. After an effect succeeds, it publishes an immutable
`FEmbermereCombatResult` containing the source, target, ability identifier,
result kind, exact applied amount, and defeated state. The result reports the
post-armor damage or actual recovered resource, not the requested power.

The combat-result event does not:

- apply health, mana, buffs, control, or death;
- choose or clear targets;
- drive AI, retaliation, leash, loot, XP, quests, rewards, or persistence;
- invent a miss when the rules have not resolved one;
- replace the existing `OnAbilityUsed` cooldown notification.

`Miss` is a supported result kind so a future hit-resolution rule can publish
one through the same contract. The current deterministic ability rules do not
generate misses.

## Presentation Contract

`UEmbermereCombatFeedbackWidget` is a hit-test-invisible, full-screen native
UMG observer. It accepts only damage and miss results for floating display.
Other result kinds remain available to future presentation consumers without
creating redundant text beside the existing status rows and resource bars.

The widget keeps exactly three fixed `112 x 32` slots. New outcomes appear
first, older outcomes move down, and a fourth rapid result evicts the oldest.
Each entry has a deterministic 1.25-second lifetime, restrained upward drift,
and a short terminal fade. Damage uses the exact rounded applied amount; misses
use `MISS`. Target projection is derived from the targetable presentation
anchor, with a validated native fallback for older saved Blueprints, so neither
the Prowler nor the practice target owns floating-text placement. Screen-space
nameplates are deliberately excluded from that anchor calculation because they
can inflate generic actor bounds far beyond the visible creature.

Entries clear when their target becomes invalid, the selected target changes,
the target dies and selection clears, the practice target enters reset, the
widget is destructed, or the world tears down. The target frame, native
nameplate, cyan target circle, status auras, and clipped chat log remain the
durable readability fallbacks.

## Acceptance Gates

1. Combat automation proves one exact result per committed primary outcome,
   post-mitigation amounts, source/target identity, and lethal state without
   changing the established ability-used event.
2. UI automation proves damage and future-miss formatting, a three-entry cap,
   newest-first ordering, fixed dimensions, deterministic expiry, target
   clearing, and no gameplay components or mutation authority.
3. Clean PIE proves rapid real hotbar strikes are readable from the normal
   camera on both Marsh Prowlers and the art-free practice target without
   obscuring nameplates, the cyan circle, status auras, target HP, or chat.

The rule is simple: combat decides what happened once; presentation may only
show that fact briefly.

## Prowler Target Circle Support

At their saved homes, Marsh Prowlers trace the **solid ground**, not the top
of the decorative combat pocket. The two surfaces are different. A clear
Visibility ray through `NoCollision` art does not tell us where that art draws.
The [village rim comparison](FENWATCH_VILLAGE_RIM_STUDY.md) records the
matching visual-only treatment in the village; no replacement is installed.

### Initialized Check

Run `Scripts/validate_marsh_prowler_pull_lanes_unreal.py` on the settled
Fenwatch editor map, outside PIE. The existing 16-suite entry point includes
it. Require both `EMBERMERE_PROWLER_RING_SUPPORT_SUCCESS` and the original
`EMBERMERE_MARSH_PROWLER_PULL_LANES_SUCCESS` after the positive fence and
pillar controls.

The live guard mirrors `AEmbermereEnemyCharacter::ResolveTargetRingHeightOffset`
at each saved home. It does not select an enemy or move the hidden planes.
It requires an upright unit-scale actor, surface tracing enabled, 48
non-colliding segments, and a visual-only `Combat_Pocket_Ring`. Bounds
include non-colliding geometry. The simple Visibility trace goes from the
actor origin +64 cm to -640 cm, ignoring just that enemy. The first hit
must be `Zone_Ground_Embermere_Glen` at Z=0 within 0.01 cm. No foliage
retry or alternate support is allowed at the home center.

For the saved flat planes, compare **both** height calculations with the top
of the pocket's loaded bounds. Keep at least 4 cm of separation with a
0.01 cm numerical tolerance. This preserves the current presentation margin;
it is not a new gameplay height or a change to the native trace.

| Readback at all three homes | World height or distance (cm) |
| --- | ---: |
| Pocket cylinder, Z bounds | 4 to 12 |
| First zone-ground hit | 0.0001 |
| Effective clearance above hit | 16 |
| Predicted traced plane / gap over cylinder | 16.0001 / 4.0001 |
| Predicted fallback: home Z=95 plus offset -79 / gap | 16 / 4 |

The fallback calculation is checked without forcing a miss. Other native
selection, lifecycle and practice-target rules remain independent; the
practice target deliberately uses a fixed offset instead.

### Perimeter Review

The December 24 diagnostic sampled all 48 nominal segment centers at both
pulse extremes, using the saved resolved radius 152.789 cm, pulse amount
0.035, zero rotation speed and yaw 0. These downward Visibility rays ran
from 1 cm above the predicted plane to Z=-40, ignoring only the owning
enemy. They are additional observations, **not** the runtime center trace
or an assertion that an entire arc is clear.

| Home XY (cm) | First ground hits, minimum / maximum pulse | Inside nominal 750 cm pocket radius, minimum / maximum |
| --- | --- | --- |
| 01 (1900,300) | 48 / 48 | 48 / 48 |
| 02 (1700,1100) | 47 / 47 | 48 / 48 |
| 03 (2500,1300) | 48 / 48 | 35 / 35 |

At 02, zero-based segment 13 (97.5 degrees) first hit `FabPass_Wild_Bush_01`
near (1680.06,1251.48) and (1679.36,1256.78) at the two extremes. Both
short rays started in the blocking volume; independent downward controls
from Z=500 first hit the same bush at Z=325. This is a potential foliage
readability issue, not proof of painted occlusion or a reason to hide or
move the bush. At 03, 13 sampled centers extend past the nominal radius at
each extreme. That radial classification is not a polygon or pixel test.

The previous lane validator accepted host-injected missing, foreign and
lower center support, a raised visual top, disabled tracing and insufficient
fallback clearance. Seven new host tests now cover the segment endpoints,
those faults, loaded-instance overrides and invalid visual/transform cases.
All 121 selected host tests and all 16 initialized suites passed, with no
Python errors during the accepted suite. No C++ build, package change,
native rerun, forced selection, PIE or physical combat was involved.
Both maps and protected user files were unchanged; the editor returned to
clean Causeway outside PIE.

In a voluntary normal-route playtest, check the cyan circle's far side by
the bush at 02 and across the pocket edge at 03 through a full pulse. Check
the first home as a comparison. Moving targets, depth/contrast and the
actual player camera remain separate checks. The probes do not certify them.

The [open understory comparison](FENWATCH_UNDERSTORY_STUDY.md) distinguishes
the registered tree's narrow collision from its visible branches at 02.
The isolated source candidate clears the sampled circle in two comparison
views. It is not a replacement for the existing blocking actor or a runtime
visibility pass.

## Rejected Ability Requests

Preflight rejection is not a committed combat outcome and must not create a
floating damage or `MISS` result. `UEmbermereCombatComponent` exposes a
read-only reason for the same ordered target, range, life, and mana checks
used by ability execution. The player controller presents that reason in the
existing clipped chat panel after a failed hotbar action. Cooldown remains a
hotbar/controller concern and keeps its existing ready-time line. Rejection
copy owns no targeting, health, mana, cooldown, quest, loot, or save mutation.

Pure Heal at full health and pure RestoreMana at full projected mana are
rejected before spending mana, starting cooldown, or publishing a result.
For self-target mana recovery, preflight accounts for any cast cost before
testing the target's capacity. A valid movement-control effect is not rejected
merely because its paired recovery is full. The controller displays exact
`Health is already full.` or `Mana is already full.`; the saved Wizard
Meditate still restores 18 missing mana when recovery is possible.
