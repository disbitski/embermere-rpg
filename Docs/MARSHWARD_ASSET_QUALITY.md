# Marshward Asset Quality Audit

## Decision And Scope

The November 27 read-only audit found no source/import mismatch requiring an
asset repair. Retain the accepted kit, materials, collision and LOD setup.
No `.blend`, FBX, mesh, material or map was rebuilt or saved. The loaded map
remains at 53 placements, 20 installed imported mesh types and 21 imported
packages including the unplaced original greybox marker. The Engine Cube is
excluded from the original-source comparison, but included in map inventory.

## Source Evidence

`Scripts/audit_marshward_sources_blender.py` reads 18 retained `.blend` files
in an isolated factory-startup/headless Blender process, not the user's open
scene. Each file's metrics manifest selects its declared exports; retained
donor objects do not become duplicate asset owners. No source is saved.

All 21 exported meshes match their retained triangle/dimension metrics and
have applied identity transforms, one UV channel, finite UV coordinates in
the measured range 0..1, and zero edges whose face incidence differs from two.
The report records each source file's SHA256. Material membership matches the
existing manifests; actual source slot order is retained for import comparison.
Manifest material lists are not an ordered slot contract.

This is not a UV-island overlap, texel-density, self-intersection, winding,
normal-quality or texture-bake acceptance. No second lightmap channel is added
without a separate lighting requirement. The active Blender scene was inspected
as healthy before the isolated audit and was not edited.

## Reed UV Interiors

The December 26 follow-up tested the retained render UVs for the six
[original clumps](MARSHWARD_MARSH_TERRAIN.md) and two [tall eastern
variants](MARSHWARD_TALL_REEDS.md). These are **two independent meshes**:
sharing a coordinate between different assets or repeating an instance in
the world is not a self-overlap. No reed needs a UV repair for these results.

| Source mesh | Triangles | Islands | Smallest UV triangle area | Unit square covered | Positive-area pairs within / between islands |
| --- | ---: | ---: | ---: | ---: | ---: |
| `SM_MarshwardReedClump_01` | 616 | 126 | 0.000008566819 | 25.283% | 0 / 0 |
| `SM_MarshwardTallReeds_01` | 264 | 56 | 0.000015196378 | 32.300% | 0 / 0 |

Both builders use Smart UV Project **before** triangulation, with requested
island margins 0.02 and 0.025 respectively. Those parameters are not measured
gutter widths. The audit reads the final saved triangles, not an unwrap
recreated from the builders. No collapsed triangle, coincident stack or
partial interior overlap was present. Nothing had to be classified as
intentional reuse. Summing absolute triangle areas gives coverage here only
because the interiors are disjoint and all coordinates are inside the unit
square. The higher percentage does not by itself make the tall plant better.

### Method And Reproduction

Run [the reed audit](../Scripts/audit_marshward_reed_uvs.py) through Blender
MCP with headless transport and factory startup. Supply the repository root
as `project_root` in the argument dictionary:

```python
from pathlib import Path
import runpy
root = Path(args["project_root"])
audit = runpy.run_path(str(root / "Scripts/audit_marshward_reed_uvs.py"))
__result__ = audit["main"](root)
```

The script reads only the named clump in `MarshwardMarshAssets.blend` and
the named variant in `MarshwardTallReeds.blend`. The donor berm is excluded.
The existing metrics gate the face count and single channel. Each loop UV
is converted to its exact binary rational value on a shared integer grid.
Islands join only where the same mesh edge has matching endpoint UVs by
vertex ID. Both sides of a seam stay separate unless connected elsewhere.

For each mesh, compare every pair, including neighbors and different
materials. Reject zero-area faces before testing pairs. After a bounding-box
filter, test the supporting lines of both triangles in consistent winding.
Touching vertices and shared edges are allowed, but an interior fold across
a shared edge still fails. Error reports distinguish same-island folds from
cross-island overlap and give up to eight zero-based polygon pairs. Never
silently exempt coincident stacks.

### Independent Controls

A second isolated Blender 5.1.2 process loaded both sources again, used
Blender's own `mesh_linked_uv_islands` and clipped loop triangles against
one another using rational arithmetic. Of 189,420 and 34,716 possible pairs,
1,328 and 574 respectively had touching or intersecting bounds. None of the
clipped polygons had positive area. The independent island counts, summed
areas and minima agreed with the table. Neither process saved a scene.

A third isolated run changed only Python copies of polygon 2 in each mesh.
Reversing polygon 0's UVs onto that disconnected face produced one exact
cross-island stack; collapsing one edge instead produced a zero-area face.
All four faults still had finite in-range coordinates and the expected
triangle count. The new check rejected each and passed both original arrays
again. No Blender mesh data was edited for these controls.

Run `python3 -m unittest discover -s Scripts -p test_marshward_reed_uvs.py`
for nine host controls. They distinguish edge and point contact, disjoint
triangles with overlapping bounds and a UV seam from reversed stacks,
folded neighbors, crossing edges without contained corners, containment,
one floating-point step of overlap, collapsed faces and invalid coordinates.
All 130 selected host tests passed including these nine.

The settled Causeway editor returned the expected exact mesh paths, LOD0
counts, one UV channel and NoCollision on all eight placements. The route
suite passed 579 support and 1,104 clearance rays, six tall-reed basin checks,
13 reciprocal pawn responses and all existing controls without Python errors.
The editor stayed outside PIE with no dirty packages. All 76 tracked Causeway
art sources, both imported reed packages, both maps and the protected files
were byte-identical to their initial state.

This is **source UV evidence**. The loaded channel count does not prove
that Unreal's vertex buffers preserve every coordinate. Texture padding,
stretch, density, lightmap suitability, filtered mip bleed and readability
from the moving player camera remain separate checks. No export, import,
fresh package process, native automation, PIE or input test was performed.

### Do the reeds sample a texture?

No. On December 27 all eight loaded clumps used both
`M_MarshwardReedGreen` and `M_MarshwardReedSeed`. Each effective material
had exactly two expressions: a constant RGB feeding base color
(`0.30, 0.43, 0.16` and `0.26, 0.13, 0.07`, respectively) and constant
roughness 0.9. There is no sampled image to bleed between these islands
in either graph. Leave the UVs alone. Revisit gutters against actual
resolution and filtering if a texture or baked-lighting requirement appears.

## Imported Evidence

`Scripts/audit_marshward_asset_quality_unreal.py` checks the clean, loaded
Causeway outside PIE. It requires exactly the declared imported set plus the
retained marker, verifies source-file hashes, and compares every mesh's LOD0
triangle count, UV count, material-slot order, local bounds and authored simple
box/convex counts. Full material paths must resolve to the existing Marshward
or reused PrototypeVillage packages. No mesh uses complex-as-simple collision.

Classic FBX mirrors local Y. Comparing both bounding endpoints, rather than
dimensions alone, protects asymmetric pivots such as the shore. Most assets
have centered XY bounds and a local Z=0 base. Important intentional exceptions:

| Asset | Source local Z bounds, cm | Role |
| --- | ---: | --- |
| Span | -60..0 | Top-center route-deck pivot. |
| Ramp | -40..120 | Authored wedge/support convention. |
| Still pool | -3..0 | Top-plane visual surface. |
| Pool shore | -4..-0.4 | Asymmetric strip at the unchanged pool pivot; source XY bounds approximately -49.135..483.959 / -275.231..229.475. |

The 21 imported packages total 4,016 LOD0 triangles including the retained
36-triangle marker; individual meshes range from 12 to 616 triangles. Each
currently has one render LOD and Nanite disabled. The source/import simple
inventory is three boxes and fifteen convex hulls across these unique assets.
This counts shapes, not every collider vertex, contact, or cooked body property.
Existing marker/body and registered-world route controls remain separate.

The refreshed map budget remains 4,028 unique installed triangles including
Engine Cube, 9,558 placed triangles, 91 sections, 13 effective materials,
37 BlockAll / 16 NoCollision actors, and 20 placed boxes / 32 convex hulls.
These are inventories, not valid GPU or draw-call measurements. The earlier
unavailable RHI counters do not justify new LODs, merging or geometry reduction.

## Reproduction

First run through Blender MCP with headless transport and factory startup:

```python
import runpy
report = runpy.run_path('/Users/wizard/Documents/Unreal Game/Scripts/audit_marshward_sources_blender.py')['main']()
```

This generates `/tmp/embermere-marshward-source-quality.json`, not a source
asset or public baseline. Then use Unreal's cleared Python-mode Output Log on
the settled clean Causeway map, outside PIE:

```python
import runpy; runpy.run_path('/Users/wizard/Documents/Unreal Game/Scripts/audit_marshward_asset_quality_unreal.py', run_name='__main__')
```

Require `EMBERMERE_MARSHWARD_SOURCE_QUALITY_SUCCESS` for 18 files / 21 meshes
and `EMBERMERE_MARSHWARD_ASSET_QUALITY_SUCCESS` for 21 packages, with no errors
or dirty packages. Loading packages in an initialized editor is not fresh-process
persisted-package validation; the November 24 package proof remains separate.

## Verification And Limits

All 80 focused host checks passed, including three new comparison regressions:
mirrored asymmetric bounds match; shifted/nonfinite/truncated bounds reject;
and UV, material, triangle, shape-count or complex-collision drift rejects.
The final source audit, loaded-package audit, budget, lighting/ownership and
complete 579-support / 1,104-clearance suite passed with all existing controls.
No November 27 `LogPython: Error` was logged. Earlier headless audit assumptions
about donor-object ownership and manifest material ordering were corrected;
those rejected attempts are not source defects or accepted verification.

Normal floating PIE reached the Human Warrior picker and stopped. The current
640 x 394 Slate window did not provide a new confirmed-HUD or physical-walk
check. The editor returned to clean Causeway outside PIE. Both maps and the
protected save/keeper retained their recorded hashes. No import, engine build,
full native or Fenwatch rerun was required for these read-only scripts.
Physical two-direction walking, moving-camera clearance and first-visit
wayfinding remain open; native collision rays do not prove foliage visibility.
