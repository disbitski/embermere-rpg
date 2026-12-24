# Playtesting

This is the current smoke test for the Embermere prototype inside Unreal Editor.

## Marshward Causeway Greybox

The standalone second-level study is `/Game/Maps/L_MarshwardCauseway_Greybox`.
Open it explicitly; the startup map remains Fenwatch. Its exact route,
automated support/clearance gates, and physical traversal checklist are in
[the greybox brief](MARSHWARD_CAUSEWAY_GREYBOX.md). Use normal character
confirmation, do not load/save Chronicle, and do not infer connected travel
or gameplay progression from this map. The Fenwatch smoke test below remains
independent and unchanged.

Use the [traversal candidate checklist](MARSHWARD_TRAVERSAL_CANDIDATE.md)
for the current 53-placement map. Start with the uncoached prompt before
showing the intended loop; then check both directions, both ramp joins,
marker-side camera room and whether basin dressing reads as off-route.
The fresh package, live trace and HUD startup checks passed. They do not
certify those hands-on wayfinding or moving-camera checks.

The first Causeway terrain pass adds six low colliding berms and eight
non-colliding reed clumps. Check that the crossing and broad return path
remain visually open, not just collision-clear. The visible-bounds gate
protects full-width corridors plus 75 cm; six berm support controls supplement
the original loop rays. Physical walking/camera feel remain player checks.
See `MARSHWARD_MARSH_TERRAIN.md`.

Two outer banks now use an asymmetric shelf without any transform or count
change. Check its longer silhouette stays outside both walking corridors;
all six terrain support controls still run, including the two shelves. The
saved shelf contract remains unchanged. See `MARSHWARD_PEAT_SHELF.md`.

Four original rock clusters bring the static count to 40 without moving
earlier art. Review their grounding and route visibility from both directions.
Automated checks cover all twelve stones and underlying basin supports;
physical camera feel is still unverified. See `MARSHWARD_ROCK_CLUSTER.md`.

The basin now uses a separate mottled wet-peat material. Check that the pale
crossing and return route remain easy to distinguish from the darker basin
from both directions. The floor remains solid and dry in gameplay; do not
infer water, slippery movement or hazards from its surface. Material graph
and basin-only assignment checks do not prove physical camera contrast.
See `MARSHWARD_WET_PEAT.md`.

One low bank-edge apron softens the east shelf's base join, bringing the map
to 41 static actors/eight meshes without moving existing art. Review it from
the eastern return; it must remain beyond the full-width buffer and should
not suggest a new walking route. It is decorative/NoCollision, not support;
automated rays still hit only the basin and existing shelf beneath it.
Physical walking/camera feel remain open. See `MARSHWARD_BANK_EDGE.md`.

Arrival review retained the accepted composition without moving art. The
live suite now includes nine positive landmark sightlines and three arrival-
ground controls from center and +/-500 cm editor poses. These collision rays
cannot detect NoCollision art occlusion or prove painted readability. Walk
and turn the camera physically to accept the composition; see
`MARSHWARD_ARRIVAL_REVIEW.md` for the exact views and honest review evidence.

The integrated static review also covers the crossing, ruin reverse/east
ramp, both return directions and southern connector without changing art.
On a first-visit physical walk, check whether the same-color south/east
platforms make the turn direction understandable, then reverse the loop.
Also check camera room beside the original shoulder marker and moving ramp
joins. Static views do not close these gates. See `MARSHWARD_LOOP_REVIEW.md`.

## Foundation Courses

Two original foundation courses now occupy the northern ruin shoulders,
bringing Causeway to 43 static placements/nine meshes while preserving all
prior actors. Six block hits and six adjacent ruin-island supports augment
the complete loop/arrival gates. Check their grounding and unobstructed
approaches during a real walk. The November9 small floating picker did not
advance through synthetic confirmation; November10's1280x754 session did
reach Human Warrior HUD. Neither is physical traversal acceptance. See
`MARSHWARD_FOUNDATION_STONES.md`.

## Fallen Masonry

One two-fragment scatter on the west ruin shoulder brings the static count
to44/ten meshes. Check its grounded silhouette and camera room between the
marker and foundation without leaving the intended route merely to prove a
gate. The automatic full-width and fragment/adjacent-support checks passed;
physical two-direction walking, moving-camera clearance and south-turn
wayfinding remain open. See `MARSHWARD_FALLEN_MASONRY.md`.

## Sparse Reeds

Two eastern clumps now use a taller three-stem/six-leaf variant; six original
clumps remain, without adding actors. Check that the sparse silhouette and
return marker remain separate while turning/moving in both directions. All
visible bounds and six base-to-basin probes passed, but NoCollision physics
does not certify foliage readability. See `MARSHWARD_TALL_REEDS.md`.

## Low Marsh Scrub

One low broad-leaf clump on the outer east shoulder brings Causeway to45
static placements/twelve kit meshes without moving prior art. During a real
walk,check that it stays separate from the route,bank apron and markers while
turning the camera. Full-width visible bounds and three unfiltered original-
basin supports passed; NoCollision is not visual-occlusion proof. See
`MARSHWARD_LOW_SCRUB.md`. Two-direction walking and south-turn wayfinding
remain open; do not load the protected Chronicle slot to create a check.

## Carved Waymarkers

The three existing markers now use chamfered stone/paired-face relief,with
exact original bounds and body collision. During a physical loop check their
warm silhouette,relief readability and camera room from both directions.
No new marker or instruction was added; southern-turn wayfinding remains an
open question. Saved parity and six body/six decorative-clear rays passed,
but do not certify moving-camera feel. See `MARSHWARD_WAYMARKER.md`.

## Return Shoulders

The eastern-return static review retained terrain unchanged. New sampled
near-edge/platform and basin-height guards passed alongside the full loop
suite; they do not prove exhaustive width or moving-camera clearance. On a
real walk,check both directions,original route-edge depth,ramp joins and
first-visit southern-turn recognition. Do not infer an off-route climb or
walking surface from the decorative apron. Exact review poses and limits:
`MARSHWARD_RETURN_SHOULDERS.md`.

## Integrated Loop Follow-Up

The refreshed integrated review with carved markers and current foliage
retained all content. Eight static crossing/ruin/ramp/connector/arrival views
and the complete Causeway suite passed; the latest PIE attempt stopped at
the picker,not HUD. During a real loop,check the close return-marker camera
room,reverse ramp joins and uncoached southern-turn recognition. Neither
static views nor native collision samples close these gates. Exact evidence:
`MARSHWARD_LOOP_REVIEW.md`, integrated review dated2026-11-15.

## Distant Rocky Bank

One tapered rocky ridge now sits behind the western peat banks,leaving all
preceding actor properties and the walking loop intact. Check its backdrop
role from the crossing and arrival without treating it as another route or
a finished boundary. Automatic bounds,three crest/six adjacent-ground and
full route checks passed; physical walking/camera feel remain open. See
`MARSHWARD_ROCKY_BANK.md`. Causeway now has46 static placements/13 installed
imported types; Fenwatch counts remain separate.

## Fallen Timber

One small three-piece broken-timber scatter now occupies the inner basin,
NoCollision and well away from both paths. Check from both walking directions
that it reads as debris rather than another crossing. Saved bounds/material
and three unfiltered basin-support controls passed with the full route suite;
static views do not replace physical wayfinding/camera acceptance. See
`MARSHWARD_TIMBER_DEBRIS.md`. Causeway47 static placements/14 installed types;
Fenwatch and the protected Chronicle slot remain separate and unchanged.

## Mooring Posts

Look across the inner south basin from the crossing and east return. The two
freestanding posts should read as abandoned dressing, not a turn marker,
dock or interaction point. Neither post occupies the walking loop. Package
bounds checks and two basin-footing rays are not a moving-camera test.
See [Mooring Posts](MARSHWARD_MOORING_POSTS.md).

## Western Tree

From the raised crossing, look west between the peat banks. A single
leafless tree sits in front of the rocky ridge. Check it from both walking
directions while keeping the deck and ruin in view. It should read as
distant scenery rather than an obstacle or invitation to leave the deck.
See [Marshward Dead Tree](MARSHWARD_DEAD_TREE.md).

The small sedge clump on its crossing side should read as part of the peat,
not a trail marker. From the deck in both directions, check that it stays
low in the scene and that the tree and ruin still read separately. See
[Western Marsh Tussock](MARSHWARD_WEST_TUSSOCK.md).

## Detached Ruin Wall

On the north approach, check that the two pillars and broken lintel still
define the main ruin. The low stone fragment sits out on the northeast
basin. From the ruin and east return it should read as separate masonry,
not a gate or an invitation to leave the loop. See
[Marshward Ruin Wall](MARSHWARD_RUIN_WALL.md).

## Before Pressing Play

1. Open `/Game/Maps/L_Embermere_Prototype`.
2. If Codex has just changed C++ while the editor is open, restart Unreal so the editor loads the newest module.
3. Confirm the map shows a blue atmospheric sky, readable ambient light, the
   varied moss/earth road surface, 53 grounded upright `FabPass_` actors plus
   32 original-art placements from the waystone, ember-lamp, road-signpost,
   road-gate, boundary-fence, boundary-stone, supply-chest, Fenwatch shelter,
   Mara's keeper, the Fenwatch quartermaster and armsmaster, the vendor stall,
   practice dummy, first closed cottage, covered-porch north cottage,
   open-front training workshop,
   roadside notice board, west-cottage provision handcart, firewood rack, and
   hitching/feed trough, east-road gatewatch post, north-commons herb garden,
   north-road marshward shrine, ancient ruin relief,
   south-commons
   communal well, and four marsh-reed clusters, a
   navigable PlayerStart/Mara
   route, the dressed road, wilderness pocket, upgraded ruin, quest giver, and three original
   Marsh Prowlers.
4. Inspect `Embermere_EmberLamp_Mara_01` and `Embermere_EmberLamp_Road_01`: pale stone/moss base, dark iron cage, warm ember crystal, terrain contact, clear route placement, and simple collision that does not trap the player.
5. Inspect `Embermere_RoadSignpost_01`: warm timber, stone/moss footing,
   iron bands, three ember route marks, terrain contact, clear route placement,
   and base/post collision without blocking beneath the two sign arms.
6. Inspect `Embermere_RoadGate_01`: stone/moss footings, timber span, iron
   bands, ember crest, terrain contact, clear road framing, four solid support
   boxes, and an unobstructed 250 cm center opening beneath the overhead beam.
   From the village approach, the road and first Prowler should read through
   the opening. `FabPass_Road_Flowers_02` belongs on the south shoulder at
   `(500,0,0)`, yaw `-20`, scale `1.2`, with placed-component `NoCollision`,
   not in the gate lane or over the raw vendor asset's collision defaults.
   On an uncoached return from the wilderness, notice whether the tall span
   and road distinguish the opening from the low fences, especially from
   the partly screened south shoulder. The [east gate return review](FENWATCH_EAST_GATE_RETURN.md)
   covers static views and threshold rays, not moving-camera clearance.
7. Inspect `Embermere_BoundaryFence_GateSouth_01` and
   `Embermere_BoundaryFence_GateNorth_01`: low stone/moss supports, crossed
   timber rails, iron bands, ember diamonds, terrain contact, solid boundary
   collision, and no intrusion into the gate's three clear center lanes.
8. Inspect `Embermere_BoundaryStone_GateSouth_01` and
   `Embermere_BoundaryStone_GateNorth_01`: rune-topped timber/stone silhouettes,
   moss and iron accents, two solid authored boxes each, terrain contact, and
   clean fence termination. Confirm the relocated south-side trees preserve a
   foliage backdrop without masking the fence or gate opening.
9. Inspect `Embermere_SupplyChest_Vendor_01` beside the vendor table: the
   route-facing ember lock and timber planks should read from PlayerStart, all
   five shared materials should remain coherent, the feet should contact
   terrain, both authored body/lid boxes should be solid, and the chest should
   remain at its accepted `(-1740, -1180, 0)` transform. Straight `Q` autorun
   from spawn must pass the old contact point and leave the Mara route clear.
10. Inspect `Embermere_FenwatchShelter_Mara_01` behind Mara: all five shared
    materials should read as one family, four stone-footed timber supports
    should contact terrain and remain solid, and the open center and overhead
    roof should remain traversable. Mara's name and quest marker must read in
    front of it from PlayerStart, with the removed stone backdrop, market cover,
    and vendor/trainer cubes still absent.
11. Inspect Mara's rigged `Embermere_FenwatchKeeper_Mara_Presentation_01` from
    PlayerStart and at interaction distance. Her feet should contact the
    terrain; the moss cowl, timber-brown clothing, pale skirt, ember crest,
    staff, and satchel should form a readable Stylized Classic silhouette. The
    exact 3.6-second Idle should remain restrained with planted feet and staff.
    The wrapper should face the approach, own no collision or gameplay
    component, and leave the existing gold quest marker, name, `F` interaction,
    dialogue, and quest flow unobstructed on `Quest_Giver_Mara_Fenwatch`.
12. Inspect `Embermere_FenwatchQuartermaster_Vendor_01` beside the supply
    chest. The moss cap/wrap, beard, apron, ledger, pouches, keys, and ember
    accents should read as a stocky merchant silhouette distinct from Mara. Its
    feet must contact terrain; it must remain `NoCollision`, non-interactable,
    and clear of the spawn route, chest silhouette, Mara, and her marker/name.
    The saved actor uses `(-1530, -1190, 0)`, yaw `100`, unit scale, and the
    skeletal Idle lane of `AEmbermereNpcPresentationActor`; the reviewed
    static mesh remains its fallback.
13. Inspect `Embermere_FenwatchVendorStall_Quartermaster_01` behind the
    quartermaster at `(-1530, -1430, 0)`, yaw `180`. Its pale moss roof,
    timber frame, iron counter, stone feet, and ember crest should read as the
    same Fenwatch family. Confirm all four supports and the counter are solid,
    the customer-side service approach and east bypass remain clear, and the
    supply chest stays accessible. Press `F` at the unchanged quartermaster
    service and confirm Fenwatch Supplies opens. The replaced
    `FabPass_Village_Fence_01` must remain absent.
14. Inspect `Embermere_FenwatchArmsmaster_Trainer_01` near the quartermaster.
    The moss hood, timber tunic, pale guard tabard, ember crest, shield, and
    ember-tipped staff should form a distinct guard-trainer silhouette. Its
    feet must contact terrain; it must remain `NoCollision`, carry no
    interaction or progression component, and preserve the chest, Mara, and
    PlayerStart sightlines. The saved presentation and separate service use
    `(-1320, -920, 0)`, yaw `100`, and unit scale. The preferred visual lane
    uses `SK_EmbermereFenwatchArmsmaster_01` with the exact 3.2-second
    `A_EmbermereFenwatchArmsmaster_Idle`; the reviewed static mesh remains its
    fallback.
15. Inspect `Embermere_FenwatchPracticeDummy_TrainingYard_01` at
    `(-1120, -1120, 0)`, yaw `45`. Its timber target face should point toward
    the armsmaster, its stone/moss footing should contact terrain, and its iron
    bands plus ember bullseye should read from the training-yard approach. The
    authored base and torso/core must be solid, both outstretched arms must be
    clear, and the open village route must remain traversable. Confirm the
    generic `FabPass_Village_Crate_C` it replaced is absent. Confirm the
    colocated `Embermere_FenwatchPracticeTarget_Gameplay_01` is a separate
    native actor with no render mesh, collision, navigation, or trainer
    authority and remains fixed at the same transform.
16. Inspect `Embermere_FenwatchTrainingWorkshop_Armsmaster_01` at
    `(-690, -1030, 0)`, yaw `-100`. Its moss roof, stone-footed timber frame,
    iron braces, ember crest, rear tool wall, and workbench should read as a
    compact open-front training shed facing the practice dummy. Confirm both
    front supports, rear wall, and workbench are solid; the center and
    player-height bay remain clear; the roof, trim, crest, sword, spear, and
    tools add no collision; and both the armsmaster-to-dummy approach and
    road-side east bypass remain open. `FabPass_Village_Fence_03` must remain
    absent.
17. Inspect `Embermere_FenwatchCottage_West_01` at `(-2480, -260, 0)`, yaw
    `38`. The stone base, timber frame, moss roof, chimney, glowing windows,
    closed door, and ember crest should read as Fenwatch's first real dwelling
    without hiding Mara, her contextual greeting, the vendor approach, or the
    training yard. Confirm the full house body and doorstep are solid, roof and
    chimney details do not create invisible collision, the foundation is
    grounded, and both the direct PlayerStart-to-Mara route and west bypass
    remain clear. `FabPass_Village_Fence_02` must remain absent.
18. Inspect `Embermere_FenwatchCottage_North_01` at `(-2500, 680, 0)`, yaw
    `28`. Its smaller closed masonry body, sheltered porch, offset door, warm
    broad window, hanging herbs, moss gable, chimney, and ember crest should
    read as a second home rather than a duplicate of the west cottage. Confirm
    the body, porch deck, two steps, and two posts are solid; roof, chimney,
    herbs, trim, windows, and crest remain clear; the foundation and lower step
    are grounded; and the PlayerStart-to-Mara, cottage-pair, and village-road
    lanes remain open. It must stay a presentation-only `StaticMeshActor` with
    no quest, interaction, service, recovery, reward, vendor, trainer, or
    persistence authority.
19. Inspect `Embermere_FenwatchHandcart_CottageWest_01` at
    `(-3040, -920, 0)`, yaw `38`. The timber loading bed, iron-spoked wheels,
    cargo crates and sack, grounded stone/moss rests, and rear ember crest
    should read as one compact provision cart beside the west cottage. Confirm
    the bed, axle/wheel zone, and two rests are solid; handles, grips, cargo,
    wheel spokes/rims, and crest remain clear; and the PlayerStart-to-Mara,
    west-cottage-bypass, and village-to-road routes remain open. The handcart
    is presentation-only and must own no quest, interaction, service, reward,
    vendor, trainer, or persistence behavior.
20. Inspect `Embermere_FenwatchFirewoodRack_CottageWest_01` at
    `(-3050, -120, 0)`, yaw `38`. The moss-roofed timber frame, layered logs,
    stone feet, chopping block, planted axe, and ember crest should read as a
    compact working edge beside the west cottage. Confirm the broad stack, two
    structural sides, and chopping block are solid; individual logs, roof,
    axe, trim, and crest remain clear; and the PlayerStart-to-Mara,
    west-cottage-bypass, cottage-to-handcart work lane, and village-to-road
    routes remain open. The rack is presentation-only and must own no quest,
    interaction, service, reward, vendor, trainer, recovery, or persistence
    behavior.
21. Inspect `Embermere_FenwatchHitchingTrough_CottageWest_01` at
    `(-3550, -520, 0)`, yaw `38`. Its long timber trough, moss feed bed, stone
    feet, iron bands, elevated hitch rail, three rings, and ember crest should
    complete one readable working-yard cluster with the handcart and firewood
    rack. Confirm the broad trough body and hitching rail are solid; feed,
    feet, bands, rings, caps, braces, trim, and crest remain clear; and the
    PlayerStart-to-Mara, west-cottage-bypass, cottage-to-handcart,
    west-utility, and village-to-road lanes remain open. The trough is
    presentation-only and must own no quest, interaction, service, recovery,
    reward, vendor, trainer, or persistence behavior.
22. Inspect `Embermere_FenwatchGatewatchPost_EastRoad_01` at
    `(220, -650, 0)`, yaw `20`. Its raised timber platform, entry step, rear
    wall, four posts, moss roof, bell, route map, horn, spears, and ember crest
    should read as a compact village threshold from the normal east-road
    approach. Confirm the platform, step, wall, and four posts are solid; roof,
    bell, railings, map, horn, spears, trim, and crest remain clear; and the
    PlayerStart-to-Mara, village-to-road, east-road, and outer-bypass lanes
    remain open. The post is presentation-only and must own no quest,
    interaction, service, recovery, reward, vendor, trainer, or persistence
    behavior.
23. Inspect `Embermere_FenwatchHerbGarden_NorthCommons_01` at
    `(-1500, 1400, 0)`, yaw `-15`. Its paired stone-and-timber raised beds,
    varied herbs, rear trellis, plant signs, pail, and ember crest should read
    as a low cultivated commons feature from the village approach. Confirm the
    two beds and two trellis posts are solid; the central aisle, plants,
    trellis beam/leaves, signs, pail, trim, and crest remain clear; and the
    north-commons south/perimeter, north-cottage approach, and village-road
    routes remain open. The garden is presentation-only and must own no quest,
    interaction, service, recovery, reward, vendor, trainer, or persistence
    behavior.
    Also inspect `Embermere_FenwatchMarshwardShrine_NorthRoad_01` at
    `(300, 1450, 0)`, yaw `-90`, from the road-gate approach. Its hanging ward,
    offering bowl, paired posts, and low stone plinth should face the road and
    remain clear of the centerline. Confirm the plinth, backstone, and two posts
    are solid while roof, ward, bowl, talismans, trim, and crest are clear.
    The north-road centerline, west shoulder, and north-commons routes should
    remain open. The shrine is presentation-only and owns no interaction,
    quest, service, reward, vendor, trainer, or persistence behavior.
    On the first approach and return, note whether it reads as a roadside
    landmark without suggesting a use prompt or a route to another map. Call
    out camera obstruction or loss of the village reference. The
    [editor review](FUTURE_LEVELS_PLAN.md#fenwatch-north-road-shrine-review)
    checks still views and collision probes, not first-visit player movement.
    At the eastern ruin, also inspect
    `Embermere_AncientRuinRelief_WallA_01` behind the first Marsh Prowler.
    Its carved stone/moss seal must read from the road without hiding the
    creature, nameplate, cyan target circle, or ruin silhouette. The relief
    remains `NoCollision`, while the original wall stays solid and all three
    solo-pull lanes remain clear.
    On an uncoached walk through the gate, note where the first Prowler
    becomes identifiable and whether the rock or bright seal competes with
    the nameplate and target circle. The [editor approach review](RUIN_RELIEF_CONTRACT.md#eastern-approach-review)
    saw partial foreground occlusion before the first solo-pull stance;
    passing line traces did not certify the painted silhouette.
24. Inspect `Embermere_FenwatchNoticeBoard_Road_01` at
    `(-1560, -260, 0)`, yaw `-35`. Its grounded stone-footed timber frame,
    moss roof, iron trim, pinned notices, and ember crest should read from the
    normal village-road approach. Confirm both supports and the central panel
    are solid; roof, notices, pins, trim, and crest are clear; and the direct
    PlayerStart-to-Mara, village-to-road, quartermaster, and armsmaster routes
    remain open. The board must stay presentation-only with no quest marker,
    dialogue, interaction, reward, vendor, trainer, or persistence authority.
25. Inspect `Embermere_FenwatchCommunalWell_SouthCommons_01` at
    `(-950, -1600, 0)`, yaw `-135`. Its open stone-and-moss curb, timber
    uprights, pale roof, iron axle/crank, hanging rope and bucket, and ember
    crest should read as one grounded Fenwatch silhouette from the southern
    commons and service-lane approaches. Confirm the four curb sections and two
    uprights are solid; the open shaft, roof, axle, rope, bucket, crank, trim,
    and crest are clear; and PlayerStart-to-Mara, village-to-road,
    quartermaster, vendor east-bypass, armsmaster, and workshop circulation
    remain open. The static well mesh must stay presentation-only with no
    quest, marker, dialogue, interaction, recovery, reward, vendor, trainer,
    or persistence authority.
26. Confirm the separate art-free
    `Embermere_FenwatchCommunalWell_RestService_01` remains colocated with the
    well. Its marker and prompt may identify the service, but it must add no
    mesh, collision, navigation, quest, reward, vendor, trainer, or durable
    save state.
27. Inspect each marsh-reed cluster from the gameplay camera. Its low footprint
    should blend into the ground, reeds should add scale without hiding the
    route, and the whole cluster must remain `NoCollision`.
28. Confirm the suspended SoulCave canopy/pillar accents and three old enemy
    marker meshes have not returned. Foliage should use readable
    project-owned overrides rather than white/default rendering.

### Automated Fenwatch Interaction Approaches

On the initialized editor map, run
`Scripts/validate_fenwatch_interaction_approaches_unreal.py` or its sequential
`Scripts/validate_initialized_world_traces_unreal.py` aggregate. The focused
suite protects the five actual `F` owners, controller and well-data ranges,
nearest-owner choice, terrain-supported standing points, and player-width
clear approaches. Require
`EMBERMERE_FENWATCH_INTERACTION_APPROACHES_SUCCESS`. This does not prove the
physical `F` key, dialogue, panels, quest mutation, training, commerce, or
rest completion; retain the manual PIE steps for those behaviors.

## Finding Mara

Mara is the quest giver actor named `Quest_Giver_Mara_Fenwatch`.

From the village spawn, move mostly straight ahead and slightly right toward the center of the starter village. In world coordinates, the player starts around `(-2400, -1200)` and Mara is nearby at `(-2050, -850)`, in front of the open-sided Fenwatch shelter.

The [Mara arrival review](FENWATCH_MARA_ARRIVAL.md) includes initialized
checks from the actual saved start and a greeting-only midpoint before the
existing F stance. In an uncoached first visit, check whether Mara is
recognizable from the initial camera, her greeting appears before F range,
and the camera and gold marker remain readable when approaching. The
sampled range and collision checks do not establish those painted results.

In Play In Editor, Mara's project-owned rigged keeper is a colocated art-only
wrapper. The existing quest actor still owns the temporary gold `!`, name
marker, interaction, dialogue, quest state, and rewards.

The wrapper may also show a compact contextual greeting beneath that marker.
Verify it is hidden outside `420` cm, then shows the quest-owned gold `!`
available line, cyan `...` active line, green `?` ready line, and muted green
`+` completed line as the original quest changes state. The fixed `320x56`
panel must fit without hiding Mara's marker/name, shifting the HUD, or receiving
mouse input. Physical `F` must still open and mutate only the original
Blueprint-owned quest flow, and a second completed interaction must not replay
XP, copper, or the Recruit Pack.

Version `3` now supports parallel keyed quests. Exercise the exact-owner guard
whenever a second quest fixture is available: make Mara ready to turn in,
interact with the other giver, and confirm it cannot complete Mara or change her
XP/copper/reward state. Only Mara's matching interaction may complete her
record. Save and load twice, then confirm both histories remain independent and
neither giver can replay rewards. See
[MULTI_QUEST_CONTRACT.md](MULTI_QUEST_CONTRACT.md).

For a voluntary ready-Mara turn-in, try the existing F interaction with every
bag slot occupied. The ready greeting should be followed by `Make room in your
bags for the quest reward.`; the quest must remain ready and grant no XP,
copper, or Recruit Pack. Free one slot and return to Mara: the exact reward
should arrive once. This is a physical/painted acceptance check; the native
fixture does not substitute for it. Do not force quest progress or load the
protected Chronicle slot merely to stage this case.

## NPC Skeletal Idle Acceptance

Use this focused lane when accepting wrapper-based NPC art. The Fenwatch
armsmaster, quartermaster, and keeper are saved production fixtures with
distinct rigs, Idles, and reversible static fallbacks.

1. Start clean PIE on the current no-hot-reload module.
2. Confirm both skeletal lanes are visible, their static components are
   inactive, each exact mesh and Idle resolves, mode is `AnimationSingleNode`,
   and collision remains `NoCollision`.
3. Confirm runtime playback reports `playing=true` at the authored rate. Sample
   animation position twice far enough apart to prove it advances. Saved
   `AnimationData` by itself is not playback proof.
4. Inspect grounded feet, planted staff, ledger/merchant gestures, restrained
   torso/head/hand motion, material readability, service-marker clearance, and
   route spacing from the normal PlayerStart, vendor, and training-yard
   cameras.
5. Press `F` and complete vendor, trainer, and Mara dialogue/quest flows. The
   service and quest actors must still own their markers, data, transactions,
   dialogue, rewards, UI, and persistence handoffs; the wrappers must still own
   none of them.
6. Rerun all three fresh rig validators plus vendor/trainer and saved-map
   validators. Each wrapper must retain its exact rig/Idle and static soft-
   reference fallback.

The armsmaster acceptance measured `0.193888 -> 1.670905` seconds. The
quartermaster acceptance measured `0.853735 -> 2.195707` seconds. The fresh-
module keeper acceptance measured `0.333814 -> 1.525603` seconds. All remained
`playing=true` and `NoCollision`. All 52 tests, fresh package validators, and
initialized-world route traces passed. On 2026-08-14 a real `F` press opened
Mara's Blueprint-owned dialogue and accepted the quest, real Prowler combat
advanced it to `3/3`, and the same original interactable completed the return
for `125` XP, `20` copper, and one Recruit Pack while the rigged wrapper stayed
presentation-only.

On 2026-08-15 the contextual observer passed all four live states. The ready
and completed states were driven through the authoritative quest component,
physical `F` still completed the original interaction for the exact reward,
and a repeat `F` preserved `125` XP without reward replay.

## Character Creation Pre-Play Gate

1. Start clean PIE and confirm the normal HUD is hidden behind a centered
   `940x560` creation panel.
2. Confirm all eight races and all four starting classes remain visible.
3. Select Ranger, then Dwarf. Ranger must remain selected but visibly disabled;
   the exact invalid-combination message must appear and Confirm must stay
   disabled. Pressing Enter must not begin play.
4. Select Wizard, then Bullywug and repeat the same rejection proof. The UI
   must not silently replace Wizard with a legal class.
5. Select Elf Wizard and confirm with Enter. The modal must disappear, the HUD
   must return, and chat must report `Journey begun: Elf Wizard`.
6. Verify the accepted Elf Wizard starts at `80/80` health and `110/110` mana
   with Spark Bolt, Frost Root, Arcane Burst, and Meditate in the first four
   hotbar slots.
7. Confirm gameplay input and classic mouse capture return after acceptance.
   A second confirmation request must not reapply stats or reset the hotbar.
8. Run the focused regression in a fresh PIE world: confirm Dwarf Warrior,
   close the initially visible Inventory with `I`, and verify the cursor hides,
   `WASD` moves, and the first right-mouse press rotates immediately without a
   throwaway capture click. Movement and look must not remain ignored when both
   controller possession and begin-play lifecycle paths requested the modal.
9. Repeat with at least one other legal pair when changing rules data. The
   picker must consume the rules asset rather than maintain a second allow-list.

Save version `3` continues to persist a deliberately confirmed race/class pair through
stable IDs. Each fresh prototype world still presents the picker first; a
confirmed Chronicle load may then atomically replace that temporary choice with
the saved identity, class stats, starter hotbar, equipment, and progression.
Version `1` slots remain loadable through the documented current-rules Human
Warrior fallback without rewriting the old file.

## Small-Viewport HUD Gate

1. In a small floating PIE window, confirm a legal character and inspect the
   initially open Inventory. The full footer, list, details, and equipment
   controls should remain visible inside the top-right panel. Its authored
   `700x330` layout may scale down, but should never scale up on larger views.
2. Click outside Inventory and verify the transparent viewport-sized layout
   wrapper does not consume world input. Click the header X, distinct from
   Sort, and confirm only Inventory closes, the cursor hides, and movement
   and look return. Reopen with `I`, then close with `I` again. The October
   29 native test and Unreal-owned Slate click do not prove physical pointer
   feel or final painted alignment.
3. Open Chronicle with `M` or its bottom-right command. Read Current Journey
   and Saved Journey separately; check Close, Save Current, and Load Saved fit
   without covering summary text. Do **not** activate Save or Load against the
   user's protected `EmbermerePrototype` slot for this layout check.
4. Hand off between Chronicle and Inventory, then close both. Confirm the
   cursor/input mode returns to gameplay. Unreal-owned Slate can inspect
   widget structure and synthetic focus, but painted-edge and physical
   pointer/keyboard acceptance require the user's direct check.
5. With Inventory or Chronicle active, press Escape while a button inside
   the panel has keyboard focus. It should close only that panel and restore
   gameplay input; it must not sort, use an item, save, or load. Unreal Editor
   may claim Escape from an unfocused floating PIE viewport as Stop Play, so
   record whether this check used focused PIE or a standalone game. Do not
   use the protected Chronicle slot for Save/Load during this check.

## Derived Level Progression

1. Confirm Human Warrior and verify the authoritative status begins at level
   `1`, `0` XP, `100/100` health, `50/50` mana, `10` Attack Power, `10`
   Strength, `8` Spirit, `10` Agility, and `7` Intellect.
2. Complete one real Fenwatch Combat Drills transaction. Verify copper changes
   `40 -> 30`, XP changes `0 -> 25`, level remains `1`, and the Trainer does
   not calculate or own the level result.
3. Accept Mara's original quest through physical `F`, complete the three saved
   Prowler objective, and return through physical `F`. With the Trainer reward,
   total XP must become `150` and level must become `2` exactly once.
4. Verify level-2 Human Warrior resolves to `110/110` health, `53/53` mana,
   `12` Attack Power, `12` Strength, `9` Spirit, `11.25` Agility, and `7.75`
   Intellect while Strike, Taunt, Shield Slam, and Battle Shout remain intact.
5. Confirm chat retains exact XP and level-up feedback. A load must restore the
   same result silently without replaying either message or any quest reward.
6. Open Chronicle and confirm its read-only summary reports
   `Human Warrior | Level 2`, `50 copper`, `150 XP`, one bag stack, no equipped
   items, and the completed quest for this acceptance sequence.
7. Save, start a genuinely different legal identity, load twice, and verify
   race/class growth, derived level, base stats, hotbar, and equipment bonuses
   remain exact and do not drift.
8. Keep exact-threshold edges, multi-level grants, the level-5 cap, malformed
   rules, version-1 fallback, and candidate-level item requirements covered by
   automation rather than manufacturing those states in the main world.
9. Confirm the top-left status reads `Level 1   XP 0 / 100` and the fixed gold
   XP bar is empty without moving the health, mana, status, target, or quest
   layout.
10. Complete Combat Drills and verify `XP 25 / 100` with a quarter-filled bar
    and no level-up panel because the derived level remains 1.
11. Complete Mara's quest and verify the fixed top-center level-up panel shows
    `LEVEL 2` plus `150 XP | Next: 250 XP`, remains clear of loot, Chronicle,
    target/nameplate, chat, and hotbar presentation, then fades after 2.75
    seconds without moving neighboring HUD elements.
12. Save and load the same level-2 state. Confirm the steady XP surface restores
    immediately while the transient level-up panel does not replay.
13. In a fresh Human Warrior world, complete four real Combat Drills
    transactions to cross `100` XP. Confirm the live level transition also
    creates twelve orange-gold project-material segments around the player's
    feet without collision, navigation, HUD movement, or chat obstruction.
14. Look down from the normal first-person camera and verify the segments read
    as one restrained expanding ground circle rather than floating bars. Close
    the initially visible Inventory with `I` while the effect is active and
    retain the normal cursor/game-input handoff.
15. Let the effect expire after `1.6` seconds, then load a saved level-2 state.
    The steady level/XP presentation must restore, but neither the world circle
    nor the top-center level-up panel may replay.

## Current Play Loop

1. Press Play.
   From the saved PlayerStart before approaching any NPC or service, press
   `F` once. Chat should say `No one close enough to interact with.` without
   opening dialogue or changing quest, wallet, XP, or inventory. Rapid extra
   presses should not flood chat. Within a real service range, F should still
   use that owner normally.
2. Use `WASD` to move.
3. Hold right mouse to rotate the camera and character facing together.
4. Hold left mouse to rotate the camera only.
5. Hold both mouse buttons to move forward.
6. Mouse Y starts inverted by default; press `Ctrl+M` to toggle normal/inverted.
7. Press `Q` to toggle autorun. The fixed amber `Q  AUTORUN` cue beneath player
   vitals should appear when enabled and disappear when Q turns it off.
8. Press and hold `W` or `S` while autorunning to stop autorun; the cue should
   disappear without shifting the status, target, chat, or hotbar layout.
9. Confirm the visible inventory opens in cursor-aware game/UI mode, then press
   `I` to hide/show it. Closing the inventory must hide the cursor, restore
   classic game-only mouse control, and allow the first right-mouse press to
   rotate immediately instead of consuming it only for viewport capture.
10. Inspect the icon pass before and after earning items: all ten empty
    equipment slots show distinct fixed symbols; Recruit Pack and Marsh Tonic
    show project-owned art in their `18x18` rows, selected `42x42` detail header,
    and occupied slot where applicable. Confirm the exact `Recruit Pack` label
    fits its row and detail heading without clipping or crowding `Equipment`,
    labels/tooltips remain readable, no panel geometry shifts, and a test item
    without direct art uses a category fallback rather than an empty box.
11. After earning Mara's Recruit Pack reward, select it and confirm it identifies as level-1 Back armor with `+5 HP, +1 Armor`. Confirm its detail pane compares it with the empty Back slot, then hover its row and verify the tooltip includes quantity, armor/slot/level, effects, comparison, and description.
12. Drag Recruit Pack onto Back; confirm the matching slot highlights gold, the item leaves the bag, aggregate bonuses update, HP becomes `105/105`, and chat reports the action. Dragging over a wrong slot should show a restrained red state and dropping there must change nothing.
13. Confirm the drag visual is a fixed fantasy token rather than a plain text
    label: a fixed `44x44` Recruit Pack illustration, warm item name,
    `Back | Level 1` context, and no overlap with the inventory footer or
    hotbar. Repeat with Marsh Tonic and confirm its illustration/effect context
    remains readable. An item without resolved art should retain the compact
    category-sigil fallback in the same cell.
14. Drag the occupied Back slot onto the bag list; confirm the item returns once and stats/slot state reset without a fake loot popup. Repeat the equip/unequip flow with row click/action button and slot click to confirm the non-drag fallback remains intact.
15. With every bag slot occupied, confirm clicking or dragging an equipped slot toward the bag refuses to unequip and posts an inventory-full message without losing or duplicating the item.
16. Walk near Mara Fenwatch in the village and press `F`.
17. Watch for the temporary quest/dialogue message.
18. Move toward the ruin and enemy pocket, passing cleanly through the road gate between the two matching boundary fences and their rune-topped end stones.
19. Press `Tab` to target a nearby hostile.
    If it is the only eligible target, press `Tab` again: it should remain
    selected without repeating the same targeting chat line. With two
    eligible targets, subsequent Tabs should advance and wrap. Turning away
    so the forward cone is empty should still clear the target and report it.
    Near solid ruin cover, Tab should skip a hidden hostile for a visible
    alternate; moving to a clear line should restore the hidden hostile to
    normal cycling. This physical key and target-ring check remains open.
20. Watch for the selected enemy's UMG nameplate, selected marker, HP text, HP
    bar, complete cyan-blue emissive ground circle, and the HUD target panel
    range state. The 48-segment circle should size from the target's visual
    bounds, sit visually flush above the supporting surface, and leave the paws
    clear. Its effective `16` cm collision-hit clearance compensates for the
    prototype moss surface rendering above the traceable ground.
21. Inspect the Marsh Prowler at normal camera distance: peat/charcoal/moss/mud,
    bone, and amber accents should separate cleanly; all four paws should meet
    terrain; the capsule, target ring, and nameplate must remain readable.
22. Watch Idle before aggro, Walk or Run during movement, Attack during
    retaliation, Hit when damaged, and Death when defeated. The hidden/dead
    interval and respawn must return to a clean living locomotion state.
23. Inspect the starter hotbar before combat. The first four slots should show
    fixed `32x32` Warrior illustrations inside the unchanged `92x64` cells,
    with readable key/name text and no movement of empty or Interact slots.
    Hover each active slot and confirm its tooltip includes description, power,
    mana, meter-based range or Self, and cooldown. Repeat after selecting each
    starter class so all sixteen project-owned illustrations receive a viewport
    check.
24. Before selecting a target, press `1` and confirm chat says `Select a target
    for Strike.` without spending mana or starting a cooldown. With a living
    target selected but beyond Strike's range, it should say `Strike is out of
    range.`; if mana is naturally exhausted at a valid range, it should say
    `Not enough mana for Strike.` These are rejection explanations, not combat
    results or `MISS` events. Then approach a valid target and press `1` to
    use the first starter ability normally.
25. Press `1` again before the cooldown finishes and confirm the bottom-left log reports the ability ready time.
26. Confirm the cooling hotbar icon and text dim together while the live countdown remains in the fixed two-line label area.
27. As Warrior, press `4` for Battle Shout and confirm chat reports `+8 Attack
    Power` for 10 seconds. Confirm one beneficial status cell appears beneath
    player mana with the saved Battle Shout icon, name, live countdown, and
    hover description. Reapply it after cooldown and confirm the same cell
    refreshes instead of duplicating. After it expires, the cell should clear
    and damage should return to baseline. Eight restrained orange-gold world
    segments should appear around the player while the effect is active, then
    hide with the same authoritative status state. If death occurs while it
    is active, the +8 Attack Power bonus, status cell, and aura should clear
    during the death hold and stay clear after respawn. This physical timing
    remains unverified; the native regression covers Stats/HUD state only.
28. As Cleric, press `3` for Ward and confirm chat reports `+10 Armor` for 10
    seconds; incoming damage should be reduced during the ward and its
    beneficial status cell plus blue-white world segments should clear when the
    effect expires.
29. As Ranger, press `2` for Snare and confirm it deals light damage, halves
    the target's movement for 6 seconds, and then restores normal movement.
    The selected-target panel should show the Snare icon, name, harmful color,
    live countdown, and hover description beneath target HP. Eight marsh-green
    inner segments should sit around the Prowler's grounded footprint without
    hiding its paws, nameplate, or outer cyan target circle. The accepted mesh
    and scale resolve to a `94.352` cm radius at `21` cm above the support hit.
30. As Ranger, press `4` for Nature's Focus and confirm the same shared timed
    Attack Power, player-status, and orange-gold world-aura contract as Battle
    Shout.
31. As Wizard, press `2` for Frost Root and confirm it deals light damage,
    stops target movement for 4 seconds, shows the same generic target-status
    treatment with Frost Root data plus a lighter ice-white cyan inner aura,
    clearly distinct from the calmer outer target circle, and then releases the
    target.
32. As Wizard at full mana, press `4` for Meditate: expect `Mana is already
    full.`, no mana change, and no cooldown. Then spend at least 18 mana,
    press `4` again, and confirm exactly 18 missing mana is restored without
    exceeding maximum mana and the normal cooldown begins. Because it is
    instantaneous, Meditate should not create a timed-status cell or world
    aura.
33. Confirm combat, target, quest, XP, inventory, mouse, cooldown, utility
    effect, and death/recovery messages remain clipped as single-line rows
    inside the bottom-left chat/combat log.
34. Expect one nearby enemy to chase and melee you when you enter its 525 cm aggro radius. The other two Prowlers should remain at their separated homes.
35. Confirm the selected enemy can cross the visual-only combat-pocket band
    without sticking. Pull it farther away and confirm it eventually leashes
    back toward its spawn instead of chasing indefinitely into the village.
36. Confirm an enemy respawn clears any old Snare or Frost Root state instead
    of preserving reduced movement into its next life.
37. Defeat a Marsh Prowler and confirm the chat reports one Marsh Tonic looted and inventory gains a stack. Repeated drops should increase the same stack up to its limit. Saved Blueprint/default and all three placed-actor drop data are package-validated. Started-world native tests prove the death event delivers one tonic and a committed combat ability advances only Mara's exact defeat objective, not Still Waters; the practice dummy gives neither credit nor loot. Actual normal-route hotbar kill, painted chat/quest credit, pickup, and tonic use still need direct playtest acceptance.
38. After taking damage, select Marsh Tonic and click `Use`; confirm it restores up to 25 health and 10 mana and consumes one tonic. At full health/mana, `Use` must be disabled and preserve the stack.
39. Defeat three starter enemies.
40. Return to Mara and press `F` to complete the quest. Confirm the temporary
    reward popup shows the Recruit Pack art in a fixed `32x32` cell beside
    readable reward text without changing the popup bounds.
41. With both Recruit Pack and Marsh Tonic in the bag, select one and click `Sort`; confirm armor appears before consumables, names sort alphabetically within a category, the same item stays selected, and chat reports `Inventory sorted`.
42. Begin dragging a bag row and confirm the Sort control becomes unavailable and the bag order stays fixed until the drag ends. Recheck one valid and one invalid equipment drop afterward.
43. Inspect the equipment column with empty slots and again with Recruit Pack
    equipped. Confirm the project-owned armored-adventurer backdrop stays
    centered behind the unchanged ten-slot grid, remains decorative and
    noninteractive, does not obscure slot icons or labels, and does not move
    the Equipment title, bonus text, footer, or hotbar.
44. For a bounded finite-world recovery check, move below the prototype
    foundation or use a PIE-only transform below `Z=-1000` while autorun is
    active. Confirm `You have fallen` appears, autorun stops, movement freezes,
    and pressing `Q` during the death hold does not reactivate autorun.
    Confirm the player returns to the village after five seconds at full
    health with walking restored, zero residual velocity, and three seconds
    of damage protection. No movement should begin until a fresh input. In a
    separate real Prowler encounter, keep a live enemy selected as the player
    dies: its target frame and cyan ring must clear during the death hold and
    stay clear at village respawn until a fresh Tab selection. During the
    hold, press Tab again near a living target: it must not reacquire the
    target or post targeting chat. After recovery, a fresh Tab may select it.
    Native regressions cover controller state, not physical keyboard routing
    or this combat presentation.
45. During a voluntary death/recovery loop, keep Inventory open as death
    occurs. It should close during the death hold, release the cursor and UI
    click routing, and return to immediate normal camera/game input on village
    recovery. If a vendor or trainer panel was open instead, it should close
    and Enter after respawn must not buy or train remotely. The isolated native
    regression covers the controller callbacks and stale actions, not the
    physical cursor or painted death transition.
46. With a Marsh Tonic in the bag and mana missing, reopen Inventory during a
    voluntary death hold if normal input permits. `Use` should be disabled;
    a direct action must not restore mana, consume the item, or claim success
    in chat. After village recovery, spend mana and confirm the retained tonic
    can be used normally. Native automation covers the state rule, not this
    physical input or painted button acceptance.
47. During a voluntary death hold, press `F` away from an interaction owner
    and again near one if normal movement/state permits. Neither press should
    post empty-range feedback, reopen a service/quest panel, or change wallet,
    XP, items, or quests. After village recovery, `F` should work normally.
    Native automation covers the controller gate, not physical death input.

### Automated Solo-Pull Clearance

In an initialized editor world on `L_Embermere_Prototype`, run
`Scripts/validate_marsh_prowler_pull_lanes_unreal.py` or the sequential
`Scripts/validate_initialized_world_traces_unreal.py` aggregate. The focused
suite protects each saved Prowler's home and 525 cm aggro radius, one local
solo stance per enemy, underlying ground support, full player-width staging
and pull sightlines at 95 and 155 cm, and a positive solid-collision control.
Require `EMBERMERE_PROWLER_RING_SUPPORT_SUCCESS` and the existing
`EMBERMERE_MARSH_PROWLER_PULL_LANES_SUCCESS`. The [target-circle check](COMBAT_FEEDBACK_CONTRACT.md#prowler-target-circle-support)
compares all three saved homes' traced and fallback heights with the
visual-only cylinder. In a normal voluntary encounter, look for a break in
the cyan circle by the bush behind Prowler 02 and across the ground edge
at 03. Note the camera angle and whether the break persists as it pulses.
These traces do not prove live AI pursuit, retaliation, leash, or physical
camera handling; keep step 34's normal PIE check for those behaviors.

## Fenwatch Communal-Well Rest Loop

The [well approach review](FENWATCH_WELL_APPROACH.md) records the west
staging view, vendor bypass and the in-range stance, with ground and
sightline checks. Use those positions to compare first-visit visual
readability; the editor evidence does not accept the physical rest loop.

1. Start clean PIE, confirm a legal character, hide Inventory with `I`, and
   approach the south-commons well from a protected village route.
2. Take real damage and spend mana. Press `F` within `300` cm and confirm the
   fixed well prompt plus `Resting at Fenwatch Communal Well. Remain still.`
   appear without opening a modal or moving the HUD. Confirm exactly twelve
   restrained cyan segments rotate inside the open shaft, remain below the
   roof and marker, and add no collision or navigation obstruction.
3. Remain within `35` cm of the starting point for `1.5` seconds. Confirm
   Health and Mana restore together to their current maxima and chat reports
   the exact amounts. The accepted reference restored `30 Health` and
   `20 Mana`, from `70/100` and `30/50` to full. Only after that authoritative
   commit, confirm the cyan channel becomes a mint bloom that expands from
   `52` to at most `120` cm, remains clear of the HUD and approach, and expires
   after exactly `1.1` seconds.
4. Press `F` again at full resources. Confirm
   `Health and mana are already full.` and zero mutation.
5. Damage or spend resources again during the `12` second cooldown. Confirm a
   cooldown result with zero mutation. The cooldown is session-only and must
   not enter Chronicle/save version `2`.
6. Start another eligible rest, move more than `35` cm before completion, and
   confirm `Rest interrupted.` with neither resource changed. Repeat while a
   real Marsh Prowler is engaged and confirm combat rejection. Merely selecting
   the stationary practice target must not count as active combat. The cyan
   observer must clear immediately, and neither rejection may produce the mint
   completion bloom.
7. Retain the art/service/presentation split: all six purposeful well surfaces
   remain solid, its shaft and decoration remain clear, the non-colliding
   art-free service exclusively owns interaction, timing, preflight,
   transaction, and outcomes, and the observer owns only transient geometry.
   Death, unbinding, teardown, and fresh/load worlds must begin with no stale
   segments or replayed completion.

The full authority and rollback contracts are in
[REST_SERVICE_CONTRACT.md](REST_SERVICE_CONTRACT.md) and
[REST_PRESENTATION_CONTRACT.md](REST_PRESENTATION_CONTRACT.md).

## Fenwatch Practice Target Loop

1. Start clean PIE, hide Inventory with `I`, and approach the visible practice
   dummy from the armsmaster side.
2. Press `Tab`. Confirm `Fenwatch Practice Target` appears in the HUD and
   native world nameplate with `150/150`, while the complete cyan target circle
   wraps the dummy without touching its supports or replacing its art.
3. Confirm the gameplay target remains at `(-1120, -1120, 0)` with zero
   gravity and `MOVE_None`. It must not move, aggro, retaliate, leash, block the
   player, or add navigation collision.
4. Use real hotbar abilities. Strike should update both health presentations
   and chat while retaining the ordinary cooldown contract. Root, Snare, and
   other class effects may be accepted for normal combat consistency, but they
   must not give the target AI or locomotion.
   For targeted abilities, a solid world wall between the player and selected
   target should instead post `Target is out of sight.` without spending mana,
   starting a cooldown, changing target HP, or awarding credit. Step into a
   clear line and retry. The native wall test does not prove physical aiming
   or final painted feedback.
5. Defeat it. Confirm selection, nameplate, and cyan circle clear immediately;
   the separate visible dummy remains in place; and no loot, XP, copper,
   inventory stack, Mara objective progress, or trainer/service state changes.
6. Wait three seconds. Confirm the native target returns at `150/150` at the
   exact authored transform, then press `Tab` and reacquire it for another
   round.
7. Retain the accepted baseline proof: six Strikes dealt
   `28, 28, 28, 28, 28, 10`; player health stayed `100`, XP stayed `0`, bag
   stacks stayed `0`, and quest progress stayed `0` before and after reset.

The authority and reset contract is in
[PRACTICE_TARGET_CONTRACT.md](PRACTICE_TARGET_CONTRACT.md).

## Prowler Aggro Sightline Check

During a voluntary normal-route approach to the first Marsh Prowler, remain
inside its 525 cm aggro radius with the solid ruin pillar between you and
the Prowler. It should not acquire or begin moving through unseen cover.
Step into a clear sightline and confirm normal pursuit begins. Returning
behind the pillar after acquisition should not erase the engagement, though
the separate melee-cover rule still prevents a hit through solid geometry.
The started-world test and saved-map traces protect these decisions, not a
physical fight, animation blend, or camera feel. See
[ENEMY_AGGRO_SIGHTLINE_CONTRACT.md](ENEMY_AGGRO_SIGHTLINE_CONTRACT.md).

## Prowler Melee Cover Check

In a voluntary normal-route Prowler fight near the solid ruin wall, remain
inside melee range with the wall between enemy and player. Confirm the enemy
can stay engaged but does not hit through solid cover. Move into a clear line
and confirm ordinary melee damage resumes without a cooldown from the blocked
attempt. Inspect animation and camera feel at normal distance. The native
started-world test covers the AI eligibility rule; it does not prove physical
movement or the final visual read. No quest progress or protected save load
is needed solely to stage this check. See
[ENEMY_MELEE_COVER_CONTRACT.md](ENEMY_MELEE_COVER_CONTRACT.md).

## Blocked Prowler Pursuit Visual Check

In a voluntary normal-route Prowler encounter, let solid ruin collision
stop its approach without forcing quest or save state. Once the capsule
settles, the visible Prowler should return to Idle instead of walking in
place. Step into a clear lane and confirm the same pursuit resumes Walk.
The started-world regression covers actual displacement and saved Idle/Walk
selection, not physical pathing or final painted animation feel. See
[ENEMY_BLOCKED_PURSUIT_VISUAL_CONTRACT.md](ENEMY_BLOCKED_PURSUIT_VISUAL_CONTRACT.md).

## Incoming Hit Cue Check

In a voluntary normal-route Prowler fight, take one nonlethal hit and watch
the existing top-left health bar brighten briefly, then return to its
original red within 0.5 seconds. The HP number and chat line remain the
durable result, and target, quest, Inventory, and hotbar geometry must not
move. Another hit renews the cue. Healing, immunity, death/recovery, and a
fresh load must not replay stale damage. The native regression proves
event/expiry/teardown behavior, not physical contrast or camera feel. See
[INCOMING_DAMAGE_CUE_CONTRACT.md](INCOMING_DAMAGE_CUE_CONTRACT.md).

## Floating Combat Feedback Loop

1. In clean PIE, target the Fenwatch Practice Target and strike it from the
   normal training-yard camera. Confirm the exact applied damage appears in a
   fixed `112x32` cell beside, rather than over, the native nameplate.
2. Strike rapidly and confirm newest results remain readable without growing
   the layout beyond three cells; a fourth result evicts the oldest.
3. Confirm each result rises slightly, fades, and expires after `1.25` seconds
   while target HP and the bottom-left chat retain the durable combat facts.
4. Defeat the target. Confirm the number, nameplate, and cyan circle clear
   immediately, the visible dummy remains, and no stale number returns during
   the three-second reset or after reacquisition.
5. Repeat on a real Marsh Prowler from normal camera distance. Confirm the
   number coexists with the Prowler nameplate, cyan target circle, and status
   aura, then switch or clear targets and confirm immediate removal.
6. Retain the accepted reference geometry: the practice-target proof showed a
   `104x30` floating result with a `16` pixel nameplate gap; the Prowler proof
   showed the same fixed geometry while HP changed and chat remained intact.

The outcome/presentation authority boundary is in
[COMBAT_FEEDBACK_CONTRACT.md](COMBAT_FEEDBACK_CONTRACT.md).

## Fenwatch Vendor Loop

From a voluntary normal-route approach with a solid wall separating the
player from an otherwise in-range F owner, pressing `F` should leave its
panel/dialogue closed and report `Move around the obstacle to interact.`
A clear approach to that owner should work as before. Do not move saved
services, force commerce or quests, or infer physical input from the native
wall fixture and saved-world sightline regression.

1. Start a fresh PIE session, hide Inventory with `I`, approach the
   quartermaster beside the supply chest, and press `F`.
2. Confirm `Fenwatch Supplies` opens with `Purse: 40 copper`, Marsh Tonic at
   `8 copper`, Recruit Pack at `30 copper | 1 left`, resolved icons, selected
   item details, Buy, Sell selected, latest Buyback, close, and no overlapping
   Inventory panel.
3. Buy Marsh Tonic. Confirm the purse becomes `32 copper`, Inventory gains one
   tonic, and identical readable success copy appears inside the fixed vendor
   result cell and bottom-left chat.
4. Sell the selected tonic. Confirm the purse becomes `35 copper`, the exact
   tonic leaves Inventory, and Buyback offers `Marsh Tonic x1 | 3 copper`.
5. Buy it back. Confirm the purse returns to `32 copper`, the same item identity
   returns to Inventory, and Buyback becomes empty.
6. Select and buy Recruit Pack. Confirm the purse becomes `2 copper`, Inventory
   gains the pack, its row reports `0 left`, and the row is disabled.
7. Select Marsh Tonic again. Confirm Buy is disabled and the fixed result cell
   reads `You do not have enough copper.` without crossing the footer.
8. Complete Mara's quest. Confirm the chat reports `Reward: 20 copper`, the
   purse becomes `22 copper`, XP and Recruit Pack rewards still arrive, and a
   repeated completion cannot pay again.
9. Click `X`. Confirm the panel disappears, normal game-only mouse input is
   restored, and movement/camera controls still work.
10. Retain the visual/service split: the visible quartermaster is non-colliding
   art; the co-located interaction marker and stock come from the invisible
   service actor. Neither should obstruct Mara, the chest, or traversal.
11. If normal input allows the panel to remain open while leaving the
    quartermaster's 350 cm service radius, try Buy, Sell, and Buyback while
    distant. Each must leave copper, items, stock, and buyback unchanged and
    report `Move closer to the vendor.` Returning in range should permit the
    original transaction. The native isolated-service test covers the rule,
    not physical movement or final painted panel behavior.

The full ownership and rollback contract is in
[VENDOR_SERVICE_CONTRACT.md](VENDOR_SERVICE_CONTRACT.md).

## Fenwatch Trainer Loop

1. Start a fresh PIE session, hide Inventory with `I`, approach the armsmaster
   near the quartermaster, and press `F`.
2. Confirm `Fenwatch Training` opens with `Purse: 40 copper`, readable
   `Combat Drills` and `Advanced Combat Drills` rows, and no overlapping
   Inventory, Vendor, Chronicle, hotbar, or chat panel. Combat Drills must show
   level 1, `10 copper`, and `+25 XP`; Advanced must remain selectable for
   inspection while showing `LOCKED`, level 2, `20 copper`, and `+50 XP`.
3. Select Advanced at level 1. Confirm Train is disabled, the exact service
   copy reads `Advanced Combat Drills requires level 2.`, and a direct action
   attempt changes neither copper nor XP.
4. Select Combat Drills and train once. Confirm the purse becomes `30 copper`,
   player XP becomes `25`, the fixed status cell refreshes to the current
   eligibility/XP state, and exact completion feedback appears in bottom-left
   chat.
5. Reach level 2 through authoritative XP while the panel remains open or
   reopen it afterward. Confirm Advanced changes to `READY`, Train enables,
   and no stale level-1 rejection remains. With `50` copper and `100` XP, train
   once and prove the exact `30` copper / `150` XP result and matching chat.
6. Repeat a lesson according to its authored repeatability until the purse
   cannot cover the selected cost. Confirm the action disables, the panel
   reports insufficient copper, and no extra XP or negative currency appears.
7. With a training panel opened nearby, leave the armsmaster's 350 cm service
   radius if normal game input permits. A distant Train request must report
   `Move closer to the trainer.` without changing copper or XP. Return nearby
   and confirm the same Combat Drills transaction is allowed. The isolated
   service regression covers the rule, not physical movement or painted UI.
8. Press `I` while the trainer is open. Confirm the trainer closes and Inventory
   opens in its place. Reopen the trainer and click Chronicle; confirm the same
   exclusive handoff.
9. Close the trainer with `X`. Confirm the panel disappears, game-only input
   returns, and movement/camera controls still work.
10. Retain the visual/service split: the armsmaster remains non-colliding art;
   the separate service actor owns the marker, `F` interaction, offering data,
   and transaction authority.
11. For the baseline trainer persistence lane, begin again at `40` copper and `0` XP,
    train once to `30`/`25`, and save deliberately through Chronicle. Stop PIE,
    start a fresh world, confirm the normal `40`/`0` baseline, then load through
    Chronicle twice. Both loads must resolve to exactly `30`/`25` with no items,
    equipment, quest, vendor-stock, buyback, reward, or schema mutation.
12. For the richer Advanced lane, confirm Elf Wizard, complete Mara's quest,
    train once through Advanced, equip the quest Recruit Pack, and save through
    Chronicle at exact level `2`, `175` XP, and `40` copper. Stop PIE, confirm
    Dwarf Warrior in a fresh world at level `1`, `0` XP, and `40` copper, then
    load twice. Both loads must restore the exact Elf Wizard base/equipment
    stats, Wizard hotbar, completed quest, untouched finite stock, wallet, and
    XP without trainer-specific state, reward replay, duplication, or drift.

The full ownership and rollback contract is in
[TRAINER_SERVICE_CONTRACT.md](TRAINER_SERVICE_CONTRACT.md).

## Version 3 Multi-Quest And Still Waters

The [board-to-well route review](FENWATCH_STILL_WATERS_ROUTE.md) adds a
sampled connection guard to the existing initialized interaction approach
suite. In a voluntary first-visit playtest, accept Still Waters normally
and find the well without coaching. Note whether the practice dummy
obscures the landmark, whether the camera clears the commons gap, and
where the rest marker becomes legible. Static route probes do not establish
these player-facing results.

1. Build with `-NoHotReloadFromIDE`, restart Unreal, force automation
   rediscovery, and confirm exactly `95` Embermere tests are available.
2. Run `Embermere.Quests.MultiQuestRuntime` and verify two valid quests coexist,
   exact objective progress affects only its quest, an unrelated giver cannot
   turn in Mara, a failed reward preflight preserves ready state, and each
   successful completion pays once.
3. Run `Embermere.Persistence.MultiQuestRoundTrip` and verify empty and
   two-record version-3 ledgers serialize through Unreal's SaveGame archive,
   restore atomically, and remain exact on a second load without reward replay.
4. Run `Embermere.Persistence.LegacyQuestCompatibility` and verify version `1`
   and `2` singular records adapt to one live ledger record without changing the
   source save version or singular bytes.
5. Run `Embermere.Persistence.MultiQuestValidationRollback` and verify duplicate
   IDs, missing assets, mismatched quest/objective IDs, invalid progress,
   contradictory completion, over-capacity ledgers, and mixed legacy/native
   version-3 state reject without changing live quest, wallet, XP, inventory,
   equipment, or vendor owners.
6. In clean PIE, confirm Human Warrior and close Inventory. Refresh the Slate
   snapshot and click the viewport before each measured key. Verify Q changes
   player transform and W cancels at the resulting transform.
7. Enter Mara's real interaction radius and press physical `F`. Confirm the
   original dialogue/acceptance path still shows `First Signs at the Ruin 0/3`.
8. Inspect the possessed character's `QuestLog`: `questStates` must contain one
   `FirstSignsAtTheRuin` record at progress zero, `focusedQuestId` must match,
   and `activeQuest` must be the same read-only compatibility projection.
9. Approach `Embermere_FenwatchNoticeBoard_Road_01` and press physical `F`.
   Confirm the separate art-free owner accepts `Still Waters` at `0/1` while
   the board mesh remains presentation-only. Then accept Mara physically and
   confirm both records coexist as Still Waters `0/1` and Mara `0/3`.
10. Damage Health and spend Mana, start a real well rest with `F`, then move at
    least `75` cm during the pending channel. Confirm the service reports
    interruption and Still Waters remains `0/1` with no partial recovery.
11. Start another real rest and remain still. Confirm atomic recovery commits,
    the external router advances only Still Waters to `1/1`, and Mara remains
    `0/3`.
12. Return to the notice board and press physical `F`. Confirm exact `50` XP
    and `10` copper, completed copy, and no item. Press `F` again and verify no
    reward or progress replay.
13. Do not overwrite the player's Chronicle slot for this acceptance. Use the
    isolated `EmbermereStillWatersLiveProbe` lane to capture completed Still
    Waters plus active Mara, deliberately diverge live state, load twice, and
    prove exact two-record, XP, and copper restoration. The probe must delete
    its own slot and restore `EmbermerePrototype` as the real Chronicle target.
14. Run `Embermere.UI.QuestLedgerPresentation` and
    `Embermere.UI.QuestLedgerFocusLifecycle`. Verify empty, one-, two-, and
    eight-record fixed layouts; exact `ACTIVE`, `READY`, and `COMPLETED` rows;
    wrapped selection; explicit focus; duplicate-focus safety; peer-panel
    handoff; teardown; nonserialized focus; and zero quest/reward mutation.
15. In clean PIE, leave Mara active at `0/3` and complete Still Waters at
    `1/1`. Press `J` and confirm both records fit the fixed `620x550` panel in
    `596x30` rows, with the separate `140x38` Quest Ledger command at least
    eight painted pixels above Chronicle and clear of chat, hotbar, target,
    and the compact tracker. Physically click both commands to confirm
    distinct hit targets and panel handoff at the small floating PIE size.
16. Use Up/Down to select each record and Enter to focus it. Confirm selection
    alone does not change the tracker; explicit focus switches the compact HUD
    between Mara and completed Still Waters; XP, copper, progress, completion,
    and rewards remain exact. Open Inventory and Chronicle from the ledger,
    then reopen it with `J`, proving mutually exclusive panel and cursor/input
    ownership.
17. Run `Embermere.UI.QuestLedgerDetailsPresentation` and
    `Embermere.UI.QuestLedgerDetailLifecycle`. Confirm the ledger remains a
    fixed `620x550`, all eight rows remain `596x30`, and the selected quest uses
    one fixed `596x120` detail region. Long description and state copy must wrap
    and clip inside their cells rather than resize the panel.
18. In the same two-record PIE state, select completed Still Waters and confirm
    its quest-owned description and completed copy plus exact `50 XP`, `10
    copper`, and `No item reward`. Select active Mara and confirm her full
    description and active copy plus exact `125 XP`, `20 copper`, and `Recruit
    Pack`. Selection alone must leave the compact tracker on the prior quest.
19. Press Enter to focus Mara, then use `I` to replace the ledger with
    Inventory. Confirm the tracker changes only after Enter, all detail text
    stays inside the panel, peer handoff is exclusive, and neither quest,
    reward, wallet, XP, nor inventory changes while inspecting details.
20. Run `Embermere.UI.QuestObjectiveDisplayPresentation`. Confirm Mara owns
    exact `Defeat 3 Marsh Prowlers.` copy, Still Waters owns exact `Complete a
    rest at the communal well.` copy, blank/missing data uses `Objective details
    unavailable.`, and active, ready, and completed records retain the same
    descriptive instruction.
21. In clean PIE, accept Mara and Still Waters through their physical `F`
    owners. Confirm the focused compact tracker uses fixed `260x68` bounds and
    shows title, exact progress, and the authored instruction without moving
    neighboring HUD. Long copy must clip rather than resize the panel.
    Run `Embermere.UI.QuestTrackerTextFit`: real saved Mara and Still Waters
    copy must measure at most 260x68, with explicit 260-pixel wrapping, fixed
    13-point text, no redundant heading, and a non-fill column slot. Select
    the longer Fenwatch Practice Target and confirm the tracker itself stays
    260 pixels wide even when the target column grows. Slate checks are not
    final HUD pixel approval.
22. Open the ledger, leave Still Waters focused, and use physical Up to select
    Mara. Confirm Mara's detail shows `Objective progress   0 / 3   |   Defeat
    3 Marsh Prowlers.` while the compact tracker remains on Still Waters. Then
    inspect Still Waters' exact objective line and verify no quest, reward,
    wallet, XP, inventory, or focus mutation occurred from selection alone.

The complete contract is in
[MULTI_QUEST_CONTRACT.md](MULTI_QUEST_CONTRACT.md).

### September 27 Ledger Keyboard Focus

Run `Embermere.UI.QuestLedgerKeyboard.Controller` and
`Embermere.UI.QuestLedgerKeyboard.FocusedButtons` alongside the full 102-test
suite. The controller test drives detached input; the other registers a
virtual Slate window with real native focus on Focus Quest and Close. From
either button, Up/Down must wrap the selected row and detail without changing
the compact tracker. Held repeat must do nothing, Escape must close, and
Enter/Space must retain the focused button's native action. After close or
Inventory handoff, a stale focused action must not change tracker focus.
Quest progress, rewards, wallet, XP, and inventory remain unchanged.

The test-first run reproduced failed focused navigation and Escape; a second
run exposed stale activation after close. Both are repaired. All 102 tests,
31 fresh package validators, 16 initialized-world suites, and clean PIE
start/stop passed. This proves editor-owned Slate behavior, not physical
keyboard/pointer input or final HUD pixel approval. Keep the user's Chronicle
slot untouched during follow-up playtests.

The September 28 saved-quest integration regression is
`Embermere.UI.QuestLedgerKeyboard.SavedQuests`. It loads the actual Mara and
Still Waters data assets in a disposable virtual-Slate world: completed
Still Waters begins tracked, Up/Down selects saved objective detail without
retargeting, Enter/Space explicitly change focus, and native Close rejects
a stale action. It leaves both quest states, wallet, XP, and inventory exact.
The accepted suite is now 103/103. Floating PIE exposed the empty Ledger,
but F was not used merely to create quest records for inspection; real
two-quest and physical-input acceptance still need a voluntary playtest.

### September 15 Setup And Ledger Follow-Up (Historical)

First run `zsh Scripts/check_unreal_setup.sh`. A license diagnostic needs the
user's review/acceptance, not an automatic Metal download. The checker now
returns nonzero for required failures. Its independent regressions run with
`python3 -B Scripts/test_unreal_setup.py -v` using a working Python runtime.
Do not equate passing running-editor tests with fresh compiler/package checks.

The resumed run resolved the license and missing Metal component but exposed
Xcode 27.0 outside the installed engine's 15.2.0-26.9.0 range. Epic and the
installed engine recommend 26.1.1. Do not edit engine SDK metadata to force
acceptance. With that version available, pass its full Contents/Developer path
as DEVELOPER_DIR consistently to setup and Build.sh; the checker respects
this process-local override without changing global xcode-select. The 21
setup tests use disposable fixtures. Fresh baseline automation (100 tests),
all 23 package checks, and six restarted-editor trace suites passed despite
the new compile gate; they do not validate uncompiled C++.

In that clean world, original F accepted Mara and Still Waters independently.
J opened two records. With the real Focus Quest button explicitly focused,
Slate Down failed to change selection; controller Down changed the selected
detail without changing tracked focus. Native Focus Quest Enter and Close
Enter retained their distinct correct actions. Wallet, XP, inventory,
progress, completion and rewards must not change. Keep the original save
untouched. The later September 27 test-first repair covers Up/Down wrapping,
repeat suppression, Escape, native Enter/Space, selection/focus separation,
and teardown. The original probe did not certify physical input, HUD pixels,
or organic Tab traversal.

### September 14 Focused Service Navigation

Run the full 100-test suite, including `Embermere.UI.ServiceKeyboard.VendorFocus`
and `.TrainerFocus`, plus 23 fresh package and six initialized-world trace
suites. Focus regressions use native HUD buttons in a virtual Slate window,
not a detached PlayerInput-only simulation or direct transaction call.

In clean PIE, focus Train or Buy, then press unmodified Down/Up. Selection must
wrap through unavailable and available rows without spending. Escape must close
and restore input. Enter/Space on a focused button retains that button's
meaning: Train, Buy, Sell, Buyback, or Close. Enter on Close must never become
a purchase. Held navigation must not repeat or grow the selection layout.
Keep controller fallback, brackets, I/J/M and existing mouse paths intact.

The September 14 engine-owned focus probe passed those navigation and native
action checks on real F-opened services. It used explicit button focus after
refreshing/right-clicking the current Unreal viewport. Physical focus traversal,
clicks, held mouse, and final HUD pixels remain user checks. This does not solve
the September 12 MCP pointer-delivery issue. Do not save/load the protected slot.

### September 13 Service Keyboard Fallback

Run `Embermere.UI.ServiceKeyboard.Vendor` and `.Trainer` with the full 98-test
suite, 23 fresh package validators, and six initialized-world trace suites.
Read `SERVICE_KEYBOARD_INPUT_CONTRACT.md` before changing focus or shortcuts.

In a fresh Warrior, use F at the trainer. Down selects locked Advanced; Enter
must reject without spending. Up/Enter on Combat Drills should produce 30
copper and 25 XP. Escape closes. At the vendor, Down/Enter buys the finite
pack for the remaining 30 copper; repeat rejects without duplication. In a
separate fresh world, buy tonic then pack for 40 -> 32 -> 2. Brackets select
bag identities while arrows select stock; I hands off cleanly to Inventory.
Do not save or load the protected journey. Physical button focus, keys, mouse,
held-input and HUD pixels remain user gates despite MCP/controller proof.

For MCP probes, refresh and click the viewport before each measured key, but
inspect where that click lands. At the current size its center overlaps a
trainer row; left-click focus changed the measured selection. Qualified
right-click focus plus one-tick discrete keys passed without calling owner
methods or button delegates. This is not a pointer-hit-test fix. Clean up all
forced keys/callbacks before StopPIE and preserve normal time dilation.

### September 12 Service Input Evidence

Build, 96/96 tests with zero test warnings, all 23 fresh package validators,
six initialized-world collision suites, and fresh discovery passed. The
local setup checker and app thread inspection confirm the correct project,
toolchain, plugins, and ACTIVE 8 AM Eastern task. Blender was not queried.

Native button-event observers saw no Train/Buy events from MCP Click, despite
true returns. Explicit Unreal button focus plus Slate SpaceBar produced real
events and exact Train 40 -> 30 copper / 0 -> 25 XP, then tonic buy/sell/buyback
30 -> 22 -> 25 -> 22 with matching bag/chat state. Fresh editor restart
reproduced Train's pointer failure and focused-keyboard success. This does not
prove physical clicking, complete keyboard navigation, or a layout defect.
Stock rows are intentionally non-focusable; trainer T is not a binding and
X denotes its close button. Read `DAILY_BUILD_2026-09-12.md` for qualifications.

User gate: in a fresh Warrior world, physically click Train once for 30 copper
and 25 XP, then physically buy a tonic for 22 copper and one tonic. Do not save
or load the protected journey for this check. Keep the existing HUD, held-mouse,
drag/drop and camera checks separate. Never use desktop automation to fill
these gaps. Temporary callbacks/delegates/keys must be cleared before StopPIE.

### September 11 Material Evidence

Run `validate_fenwatch_skeletal_materials_unreal.py` in a fresh NullRHI
process, or run the expanded 23-package aggregate. Require its explicit
`EMBERMERE_FENWATCH_SKELETAL_MATERIAL_VALIDATION_SUCCESS` marker and no Python
errors. Do not use rendering-editor flags as proof of saved usage: that path
can automatically repair flags without saving. Retain the exact eight
materials/eighteen slots and the iron instance's untouched engine parent.

All three NPC Idles changed playback position and retained NoCollision in PIE.
Viewport-only captures resolved their materials; those captures omit the HUD
and may render the editor world even during PIE. They are not a substitute for
physical normal-camera/HUD inspection or a cooked build. The targeted startup
warnings were absent after restart. Build, 96 tests, 23 package validators,
and six live trace suites passed; see `DAILY_BUILD_2026-09-11.md`.

Mara F accepted her quest. Normal F opened trainer and vendor panels after a
diagonal walking exit from a crate/lamp contact. Their Buy/Train Slate clicks
returned true without currency/XP/item changes. Treat that as unverified input
delivery, not a successful transaction or established gameplay bug. Inspect
Unreal-owned hit testing/focus and ask for physical clicks if needed. No
desktop-control workaround is permitted. Original save and unrelated local
keeper material bytes remain untouched.

### September 10 Animation Evidence

Run the new `validate_marsh_prowler_instances_unreal.py` in a fresh commandlet,
or the expanded 22-module saved-package aggregate. It must prove exact native
mesh/six-role references on all three placed actors as well as CDO/component
state. The prior validator gap is repaired, not just hidden by default Idle.
Normal-time PIE sampled advancing Idle/Walk/Run/Attack/Hit/Death on every saved
Prowler through actual combat, return, defeat/hide, and full-health respawn.
Three distinct kills yielded three tonics and Mara 3/3; original F paid exactly
125 XP/20 copper/one Recruit Pack once. Real well recovery and read-only
Chronicle/panel handoffs passed. Build, 96/96 tests, all 22 package checks,
and six live trace suites passed. Full evidence and failed probe approaches
are in `Docs/DAILY_BUILD_2026-09-10.md`.

The user should still review normal-camera gait, pose transitions, paw contact,
nameplate/ring clearance, final HUD pixels, and physical held input. Dedicated
MCP telemetry is not a substitute for those checks. Keep the original save
untouched; Chronicle should reject its absent version stamp with Load disabled.

### September 9 Route Evidence

The normal-time Human Warrior defeated distinct saved Prowlers 02, 01, and 03,
received three tonics and Mara 3/3, and returned for exactly 125 XP, 20 copper,
and one Recruit Pack once. Repeat F did not mutate state. A two-enemy pull and
death happened between kills; recovery retained progress and loot. This is not
a clean solo-pull or physical camera approval.

Run `Embermere.Enemy.ReturnPastGate` for the reproduced capsule/footing stall.
The return-only collision slide passed the exact-contact regression and a fresh
normal-route pull/retreat returned 02 home, leaving neighbors and progression
untouched. J -> M -> I -> I restored cursor-hidden unsuppressed input. Final
96/96 tests, 21 package checks, six live traces, and fresh discovery passed.

That run exposed empty native animation references despite valid CDO/component
defaults; September 10's correction above resolves this data gap. Physical
input and final HUD/animation pixels remain user checks. Full qualifications
are in `Docs/DAILY_BUILD_2026-09-09.md`; the original save is unchanged.

### September 8 Route Evidence

The normal-time Human Warrior replay completed Mara through three natural
lives of saved Prowler 01, with three tonic drops and no early XP/copper.
Real F at Mara committed 125 XP, 20 copper (40 -> 60), one Recruit Pack, and
completed 3/3; repeated F changed nothing. Level 2 kept 30 missing health at
80/110, with 53/53 mana. This is not an all-three-enemy sweep. Earlier approaches
caused real deaths/recovery; do not call the entire run a clean solo-pull proof.

Ledger showed COMPLETED; read-only Chronicle showed current Human Warrior
Level 2 separately from the rejected unstamped original save. Inventory and
vendor/trainer handoffs returned cursor-hidden, unsuppressed input, and both
trainer offerings read READY. No shop/trainer mutation or save/load was used.
See `Docs/DAILY_BUILD_2026-09-08.md` for exact evidence and probe limitations.
Physical held input and final HUD pixels remain user gates.

### September 7 Route Evidence

Two separate fresh worlds exercised real owners without progress fixtures.
The Human Warrior killed saved Prowler 02 with 28/40/28/4 hotbar damage,
received one Marsh Tonic, and advanced Mara to 1/3 with 0 XP. Prowlers 01/03
stayed untouched. Subsequent re-engagement caused death and village recovery
at (-2400,-1200,90.150099), with 100 health, 50 mana, zero velocity, both quest
records and the tonic retained, and all Prowlers respawned/home. Combat was
measured at transient 0.1 time dilation, restored to 1.0 before teardown;
normal-speed combat feel and full Mara 3/3/turn-in remain open.

The fresh Human Wizard route ran at normal time: accept both quests, Spark
Bolt the practice target for 32 damage and 10 mana, walk to the well near
(-1105,-1485), F stationary rest, then return to the board near (-1604,-310).
Rest restored 100 to 110 mana and advanced only Still Waters to 1/1. Board F
committed 50 XP, 10 copper (40 to 50), no item, and completed Still Waters;
repeated F paid nothing. Mara stayed 0/3. J showed both exact states; M opened
read-only Chronicle with Load disabled for the original unstamped slot;
I -> I returned cursor-hidden, unsuppressed move/look input. No save/load,
teleport, health injection, map edit, or desktop control was used.

Physical W/S, held right-mouse/Ctrl+M, final dialogue/tracker pixels, and the
remaining full Mara replay are still user/live-route acceptance gates.

## Quest Update Observer

The September 4 implementation has one fixed 420x108 top-right surface, a
48x48 Blender journal emblem, and a three-second latest-wins lifetime. It
observes live committed quest facts; it owns no progress or rewards.

1. In a fresh world confirm an identity and close Inventory. Walk to Mara and
   use F. Inspect QUEST ACCEPTED, exact title, and `0 / 3` instructions. The
   unlocked September 4 run passed this from fresh PlayerStart using Q, W
   cancellation, and F, with movement proved by actor transforms.
2. Defeat a real Prowler while Mara's quest is active. Inspect exact progress;
   the third credited kill should show READY TO RETURN once, not two queued
   messages. Preserve target/nameplate, chat, reward, and hotbar readability.
3. Turn in through Mara's existing F interaction. Inspect QUEST COMPLETED
   alongside the existing reward/level presentation. Repeating F must not
   repeat rewards or the notification.
4. Repeat the acceptance/ready/completion surface for Still Waters using the
   real notice-board owner and successful well rest. The new detail wraps in
   fixed bounds; the older compact tracker can clip its longer instruction.
5. Open Inventory, Chronicle, Trainer, Vendor, or Quest Ledger during an
   update. It must clear and stay cleared when the panel closes. Verify
   physical mouse/camera handoff and no shifted neighboring HUD elements.
6. Verify normal expiry, death cleanup, and a deliberate load without replay.
   Use an isolated test slot, never overwrite the user's Chronicle save.

Automated full persistence apply twice, geometry, rapid replacement, duplicate
sequence, teardown, reward state, and mutation-reentrancy checks pass. After
local unlock, acceptance passed via the normal approach. A labeled temporary
objective fixture showed 1/3 progress and 3/3 ready; real F then produced
completion with exactly 125 XP, 20 copper, and one Recruit Pack. The completion,
reward, and level-up panels did not overlap each other. Inventory cleared the
notice and closing it did not replay it. Captures paused the world briefly to
inspect transient states. These are not a full real-combat or Still Waters
replay. Those routes, remaining peer panels, and held mouse/Ctrl+M remain open.
The inherited bottom dialogue can overlap the hotbar; the new observer did
not change that geometry. September 5 corrected the original diagnosis: the
user's slot has no version tag, not a proven v3 contradiction. It remains
byte-for-byte unchanged and cannot be restored without explicit-version recovery.

## Bounded Dialogue

- Run `Embermere.UI.DialoguePresentation` with all 94 tests. It checks the real
  initialized widget tree, measured authored-text fit, fixed bounds, clipping,
  hit-test invisibility, payload replacement, and unchanged serialized owners.
- In fresh PIE confirm a character, close Inventory, approach Mara normally,
  and press F. The speaker and full opening text should fit separate `596x28`
  and `596x72` regions inside the bottom-centered `620x120` panel. The panel
  bottom is 116 pixels above the viewport bottom, leaving a 16-pixel hotbar gap.
  The 92x64 hotbar slots and 32x32 art must not move or resize.
- Keep the original seven-second lifetime and latest-dialogue replacement.
  Verify expiry without losing the chat fallback or changing quest progress.
  Long words/newlines must never paint over neighboring controls.
- September 6 clean Human Warrior PIE reached Mara via Q at
  `(-1793.188459,-831.381985,90.150099)`, toggled Q off, and real F accepted
  First Signs at 0/3. Slate showed exact speaker/body text and bounds, then
  their absence after expiration. J -> M -> I -> I completed panel handoffs
  with no save/load, ending cursor-hidden and move/look unsuppressed.
- Final pixel approval at the user's normal HUD scale, held right-mouse,
  independent physical W/S and Ctrl+M, full Prowler/Still Waters routes, and
  vendor/trainer handoffs remain open. Earlier synthetic W left autorun true;
  zero velocity at the existing table was not cancellation proof. Use only
  allowed MCP, never desktop control or broad editor capture for these gates.

## Save Version Stamp Regression

- Run `Embermere.Persistence.VersionStampRoundTrip` and
  `Embermere.Persistence.MissingVersionRollback` with all 94 tests. The former
  writes actual stamped 1/2/3 archives and loads under a different CDO default;
  the latter reproduces historical tag omission and proves rejection rollback.
- Keep the native default at Unrecorded (0), capture at Current (3), and all
  explicit legacy adapters intact. Do not infer schema from quest shape or date.
- Inspect an unstamped slot read-only: Current Journey must still show the live
  identity, Load Saved must be disabled, and the exact missing-version message
  must fit without overlapping action buttons. Do not overwrite the user's slot
  to run a test. Compare original file hashes before and after inspection.
- September 5 clean Dwarf Warrior PIE passed the Slate text/disabled-state gate,
  M close into cursor-hidden game input, Q/W measured traversal, and Mara F
  acceptance. S did not register reliably in the synthetic check. Leave S,
  held mouse/Ctrl+M, remaining routes/panels, and HUD pixel inspection open.
- Use only allowed Unreal MCP Slate and viewport capture. The latter excludes
  UMG in this engine path; CaptureEditorImage was blocked as too broad. Do not
  obtain a desktop screenshot to fill that verification gap.

## Prototype Save And Load

1. Complete the Fenwatch vendor sequence through the `22` copper quest state.
2. Equip one Recruit Pack in Back, leaving the quest reward pack and Marsh
   Tonic in the bag.
3. Before overwriting, use a deliberately different live identity from the
   existing slot when available, such as current Dwarf Warrior with saved Elf
   Wizard. Press `M` or click `Chronicle`. Confirm the centered fixed `500x320`
   panel opens with cursor input, `Current Journey` reports the live possessed
   character, and the separate `Saved Journey | Local slot` section reports
   the inspected slot identity plus derived level, copper, XP, bag, equipment,
   and quest summary without implying that it is current state.
4. Confirm the complete bottom summary line remains inside the fixed summary
   region with visible space before the action row. Choose `Save Current`.
   Because the acceptance slot already exists, confirm
   that `Confirm Overwrite` and Cancel appear; cancel once and verify no state
   changes, then confirm the save and its success feedback.
5. Close Chronicle with `M` or `X`. Confirm game-only input returns. Opening
   Inventory or Vendor must hide Chronicle, and opening Chronicle must hide
   either of those panels.
6. Stop PIE and start a second fresh PIE session. Confirm a different legal
   race/class and verify its class stats and hotbar, then confirm live objects
   begin at the normal 40-copper, empty-bag, stock-one baseline before loading.
7. Open Chronicle, choose `Load Saved`, and verify `Confirm Load` appears before
   any mutation. Confirm it and verify exact restoration: `22` copper, `125` XP,
   derived level `2`,
   the saved race/class, its class base stats and starter hotbar, one tonic, one
   bagged Recruit Pack, one Recruit Pack equipped in Back, correctly derived
   equipped HP/Armor, completed quest progress, and Recruit Pack vendor stock
   at zero.
8. Confirm buyback history is empty after load and the completed quest cannot
   award XP, copper, or another item again.
9. Load through Chronicle a second time. Confirm identity, class stats, hotbar,
   quantities, XP, copper, and equipment bonuses remain unchanged rather than
   drifting or doubling.
10. Confirm an empty or rejected slot disables Load and displays readable
    missing, malformed, missing-asset, or unsupported-version feedback without
    partially changing the current session.
11. `EmbermereSave` and `EmbermereLoad` remain equivalent console fallbacks for
    debug and automated acceptance.
12. For the tracked two-session acceptance lane, run `prepare_and_save()` and
   `load_and_validate()` from `Scripts/validate_persistence_live_unreal.py` as
   documented in [SAVE_GAME_CONTRACT.md](SAVE_GAME_CONTRACT.md).
13. For the trainer-only lane, use
    `prepare_trainer_progression_for_chronicle()`, begin a fresh PIE world,
    verify it with `validate_fresh_trainer_session_before_chronicle_load()`,
    then validate each confirmed Chronicle load with
    `validate_trainer_chronicle_load()`.
14. For the Advanced lane, use
    `prepare_advanced_trainer_progression_for_chronicle()`, save through the
    real Chronicle control, verify the slot with
    `validate_advanced_chronicle_slot_created()`, begin a fresh Dwarf Warrior
    world, run `validate_fresh_advanced_session_before_chronicle_load()`, and
    validate both confirmed loads with `validate_advanced_chronicle_load()`.

## Expected Temporary Feedback

- A styled first-pass HUD overlay shows player HP, mana, XP, current target,
  target HP, range state, all hotbar slots, and one fixed three-line quest
  tracker with quest-owned objective instructions.
- A 700x330 structured inventory/equipment window appears in the top-right with `Slots X / 24`, an explicit category/name Sort control, clickable/draggable highlighted item rows, fixed project-owned item/slot icons and fantasy drag token, selected-item effects and net equipment comparison, row/occupied-slot tooltips, ten stable clickable/drop-target paper-doll slots layered over a restrained illustrated adventurer, gold/red drag feedback, equipment-to-bag return, aggregate bonuses, description, empty/reward state, `[`/`]` cycling, `I` close/show behavior, and Equip or Use actions when supported.
- Opening the inventory shows the cursor and permits UI clicks; closing it hides the cursor and restores classic game-only mouse input.
- The larger `140x38` Chronicle command remains anchored to the bottom-right
  with a `24`-pixel edge margin and stays clear of the top-right Inventory,
  bottom hotbar, and bottom-left chat.
- Interacting with Mara shows a temporary bottom-screen dialogue panel.
- Interacting with the Fenwatch quartermaster shows a fixed native stock panel
  with purse, wares, prices, finite stock, details, Buy, Sell selected, latest
  Buyback, transaction state, and chat feedback.
- Interacting with the Fenwatch armsmaster shows a fixed native training panel
  with purse, data-driven offerings, requirements, costs, XP rewards, Train,
  rejection state, and clean peer-panel handoff.
- Pressing `M` or the bottom-right Chronicle command opens the fixed `500x320`
  one-slot panel with separately labeled live `Current Journey` and read-only
  `Saved Journey` identity/progression state, a fixed summary region above
  explicit `Save Current` and `Load Saved` controls, deliberate confirmations,
  readable rejection feedback, and clean cursor/input handoff.
- Mara has a temporary gold quest marker above her in PIE.
- `Q` toggles autorun, and manual `W`/`S` forward/back input cancels it.
- `Ctrl+M` toggles mouse Y inversion and posts a bottom-left chat/combat log message.
- Accepting the quest posts a bottom-left quest accepted message.
- The road notice board offers `Still Waters` through its colocated art-free
  owner. One committed well rest advances it to `1/1`; its exact available,
  active, ready, and completed dialogue changes without giving the board mesh
  or well service quest authority.
- Tab targeting shows the selected target name, HP, first-ability range state,
  a temporary screen-space UMG nameplate, HP-aware accent/health bar coloring,
  and a restrained cyan-blue emissive ground circle around the target's
  footprint.
- Ability use posts a bottom-left hit message clipped inside the shaded chat panel.
- After more than six chat/combat messages, PageUp should show the preceding
  six-row page and PageDown should return toward the latest events. New
  messages should not dislodge an older page while reading it. The panel must
  remain six rows tall, clipped, and clear of the hotbar; history is transient
  and must not change quest, combat, inventory, or Chronicle state. Physical
  keys and final painted readability still need user acceptance.
- Successful damage also publishes one immutable post-commit result to a
  hit-test-invisible, fixed three-entry floating observer. Exact damage appears
  briefly beside the selected target nameplate, never replaces chat or target
  HP, and clears on expiry, target switch, defeat, reset, or teardown.
- Reusing an ability before its cooldown finishes posts a bottom-left ready-time message; the hotbar slot itself dims and counts down while cooling.
- Battle Shout and Nature's Focus post timed Attack Power feedback; Ward posts
  timed Armor feedback; Snare and Frost Root post movement-control feedback;
  Meditate reports actual mana restored.
- Timed buffs appear in fixed cells beneath player mana, while Snare and Frost
  Root appear in fixed cells beneath selected-target health. Each cell reuses
  saved ability art and data for its name, countdown, and hover description;
  duplicate applications refresh, and expiration/respawn/target clearing
  removes stale presentation without moving neighboring HUD panels.
- Timed effects also drive eight fixed non-colliding world segments from the
  same read-only snapshots: Attack Power is orange-gold, Armor blue-white,
  Snare marsh green, and Frost Root ice-white cyan. Harmful effects scale from
  the transformed creature footprint, trace the supporting surface, take visual
  priority, and hide on empty/dead/cleared state without changing gameplay.
- Enemies show red bottom-left combat log messages clipped inside the shaded chat panel when they melee the player.
- Marsh Prowlers use the project-owned skeletal mesh and route Idle, Walk, Run,
  Attack, Hit, and Death animations from generic enemy state. The same combat
  capsule, loot, leash, target, quest, and respawn rules remain authoritative.
- Enemies leash and return home if pulled too far from their spawn area.
- If the player dies or crosses the `Z=-1000` recovery plane, autorun turns
  off, a bottom-left death message appears, movement freezes, and the player
  respawns after a short delay with zero residual velocity and a brief
  damage-protection message.
- Defeating starter enemies advances `StarterEnemyDefeated`.
- Defeating a Marsh Prowler grants one stackable Marsh Tonic and reports it in chat.
- With every bag slot full and no room in an existing tonic stack, a real
  Prowler defeat must show `No room for Marsh Tonic x1.` in chat without
  granting a tonic or changing wallet, XP, or quest progress beyond the
  separately owned defeat credit. Free a slot and defeat another Prowler;
  normal `Received` and `Looted` feedback and tonic use must still work.
  Native automation proves the capacity transaction, not this physical route.
- Defeated enemies hide and respawn after a short prototype delay.
- Completing the quest shows bottom-left completion/XP and `20` copper reward
  messages, a temporary loot/reward popup with fixed item art, and the reward
  item in the inventory panel. Repeated completion must not pay twice.
- Completing `Still Waters` at its notice-board owner posts exact `50` XP and
  `10` copper feedback with no item; Mara's record remains independent and a
  repeated turn-in pays nothing.

## Known Prototype Gaps

- The UI has native first-pass HUD panels, but styling is still programmer-art and needs a proper fantasy skin.
- The hotbar has sixteen project-owned starter-ability illustrations, fixed
  art cells, synchronized cooldown dimming, accessible data-driven tooltips,
  and functional first-pass timed root, snare, buff, and mana-recovery rules.
  Timed buffs and selected-target controls now have data-driven first-pass
  status cells with live countdowns and hover descriptions. The player and
  target rows passed clean-PIE visual acceptance on 2026-07-27, and the first
  presentation-only eight-segment world aura passed beneficial and harmful
  visual checks by 2026-07-31. Harmful auras now scale from transformed creature
  bounds and trace the support surface; the accepted Prowler result is a
  `94.352` cm inner radius at `21` cm above the hit, distinct from the outer
  target circle. Final fantasy styling, authored Niagara/class-specific effects,
  and audio remain open.
- Enemy movement and attacks are deliberately simple prototype behavior. The
  first solo-pull pass now uses three WorldStatic-cleared homes, a 525 cm aggro
  radius, visual-only pocket/marker collision, 6 damage, and a 2 second attack
  cadence; leash and respawn feel still need normal-route playtesting.
- Player respawn is a simple prototype reset to the spawn point with short
  damage protection, not a full corpse run or revive system. It now also owns
  the finite-world recovery contract: crossing below `Z=-1000` forces death,
  cancels autorun, and restores walking with cleared velocity.
- Save version `3` and the live quest log own a bounded keyed quest ledger.
  Versions `1` and `2` remain loadable through singular-record adapters.
  `Still Waters` is accepted as the first real second quest with physical
  independent acceptance, committed-rest routing, exact turn-in, replay guard,
  and an isolated two-load proof. The fixed native multi-quest ledger now shows
  up to eight active/ready/completed records, changes only transient focus, and
  exposes one fixed selected-record detail with quest-owned narrative/state
  copy, objective instruction, and exact XP, copper, and optional item rewards.
  The compact tracker consumes the same descriptive field inside fixed bounds;
  no objective copy is serialized and no persistence schema changed.
- Inventory presentation now has clickable and draggable rows, fixed
  project-owned item/equipment icons and fantasy drag token, category/missing-art
  fallbacks, stable identity-preserving category/name sorting, keyboard
  selection, tooltips, net equipment comparison, clickable/drop-target slots,
  atomic transfers, rollback-safe replacement, stat application, armor
  mitigation, safe consumable depletion, and a real Marsh Tonic loot source. It
  now reuses resolved item art in drag and reward feedback and layers a
  project-owned paper-doll illustration beneath the unchanged slot controls.
  The empty-state composition passed clean PIE on 2026-07-26 and occupied
  Recruit Pack contrast passed on 2026-07-27; the populated drag token in
  motion remains a manual check. The next phases are documented in
  `Docs/INVENTORY_INTERACTION_PLAN.md`.
- The first vendor supports exact one-at-a-time buying, finite/unlimited stock,
  data-driven one-at-a-time selling, bounded latest-item buyback, full-bag/
  affordability/wallet rollback, and native feedback. Mara's first quest now
  awards copper. Versioned prototype persistence now keeps confirmed race/class,
  copper, XP, exact bag/equipment identity, quest progression, and finite stock
  across sessions; version `1` remains loadable as Human Warrior and buyback
  remains session-only by policy. Chronicle now supplies the deliberate
  one-slot lifecycle and confirmations; quantity entry, reputation pricing,
  autosave, deletion, profiles, and migrations remain open. See
  `Docs/VENDOR_SERVICE_CONTRACT.md` and `Docs/SAVE_GAME_CONTRACT.md`.
- Nameplates use a native UMG widget component and target highlighting uses a
  dedicated emissive material on a non-colliding 48-segment circle. Runtime
  bounds sizing and a downward surface trace keep it clear of both paws and
  raised ground; a future texture treatment can add restrained runes or softer
  edges without changing targeting rules.
- The bottom-left chat/combat log is clipped inside its shaded panel, keeps
  30 transient messages, and shows six single-line rows with PageUp/PageDown
  scrollback. Fantasy styling and physical-key acceptance remain open.
- If Codex changed C++ during the same editor session, restart Unreal before validating interface-heavy tests or new target-presentation behavior.
- The first local Fab/Epic environment pass is grounded and spawn-safe after
  removing three oversized sci-fi shells, unsupported ruin accents, and
  redundant enemy markers. Its atmosphere, moss/earth path, project-owned
  foliage overrides, and sparse reeds are accepted as a prototype baseline,
  but style cohesion and real fantasy village architecture still need work.
- Some KiteDemo source meshes retain missing internal vendor
  material/texture references in fresh commandlet logs. The visible component
  overrides are intentional temporary presentation; they are not a repaired
  vendor dependency graph.
- The original gate/fence/end-stone family is collision-validated and keeps the
  road opening clear. The two former masking trees now sit farther into the
  south foliage band, and exact validator assertions preserve that accepted
  composition without moving the boundary geometry.
- The original supply chest replaces one temporary vendor crate stack and is
  saved with two authored collision boxes. Its route-facing presentation and
  clear Mara path passed the first editor inspection; retain that orientation
  when the village composition changes.
- Raw Fab/Epic asset folders are local-only and ignored by Git, so missing local imports will make the art layer show missing references.
## Small PIE Character Creation

In a clean 640x394 floating PIE preview, the pre-play picker must keep all
eight races, all four classes, the selected-path detail, and Enter Embermere
reachable. It scales the authored 940x560 panel down rather than clipping
choices or enlarging it on normal viewports. Check an invalid pair stays
disabled, then confirm a valid pair and verify the regular HUD/input handoff.
Unreal-owned Slate input proves the UI route, not physical keyboard or mouse
behavior.
