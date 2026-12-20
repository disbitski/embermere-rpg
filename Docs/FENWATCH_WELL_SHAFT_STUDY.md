# Fenwatch Well Shaft Depth Study

## Asset Brief

The [well approach review](FENWATCH_WELL_APPROACH.md) shows green zone
ground through the open shaft. Study a dark bottom treatment that suggests
depth while keeping the existing well, bucket, curb and roof readable.
The aim is an art comparison, not a new well asset or a gameplay change.

- Independent source scene: a copy of the accepted well for context and
  a separately named, centered visual insert. Do not overwrite the original
  mesh, source, preview, shared materials, FBX or Unreal package.
- The insert is a closed 24-sided low disc, radius 68 cm, entirely within
  the 69 cm inner edges of the four authored curb collision boxes. Its
  bottom is at local Z=0.5 cm and its top stays at or below Z=2 cm. Keep the
  base-center origin, the existing six colliders and the Z=55 cm observer
  plane clear. No collision object, water shader, emission, animation,
  overlap, navigation, service or quest behavior is authored for the insert.
- Compare the donor well with and without the insert under matched preview
  lighting and camera from the reviewed west-side approach. Use restrained
  neutral dark stone colors, rather than bright water or simulated depth
  geometry. Keep the original materials unchanged.
- This is a source-only option. No FBX import or placement is authorized
  by this study; an eventual adopted insert must independently pass visual
  contrast, NoCollision, observer and gameplay acceptance.

## Preview And Verification

The [baseline](../ArtSource/Blender/Environment/FenwatchWellShaftStudy/baseline.png)
and [candidate](../ArtSource/Blender/Environment/FenwatchWellShaftStudy/candidate.png)
use matched Blender preview lighting, an illustrative green ground, and the
reviewed rest stance transformed into the well's authored local axes. The
camera is (162.635, 162.635, 185) cm at pitch -20 and horizontal FOV 90;
the lower aim is for shaft inspection, not a proposed player-camera change.

The candidate covers the green ground with a low, dark faceted bottom,
leaving the curb, bucket and inner wall readable. It suggests a shaded
bottom rather than an actual deep shaft or visible water. The treatment is
not evaluated in Unreal light, with the cyan/mint effects or from the
moving player camera. Those reviews precede any integration decision.

The [independent Blender source](../ArtSource/Blender/Environment/FenwatchWellShaftStudy/FenwatchWellShaftStudy.blend)
contains a donor well for comparison and one study insert. Its
[builder](../Scripts/blender/study_fenwatch_well_shaft.py) ran through
Blender MCP's isolated headless transport on December 20, with the
accepted well as `blend_file` and `project_root` in the script arguments.
The saved study reopened in a second headless run using `verify_only=true`.
The [metrics](../ArtSource/Blender/Environment/FenwatchWellShaftStudy/study_metrics.json)
confirm 136 x 136 x 1.5 cm, 144 triangles, one UV channel, zero non-manifold
edges, a centered origin, no authored insert collision, and the exact
6,760-triangle donor and six original collision boxes. All four accepted
well source files remained byte-for-byte unchanged. The active Blender
scene was not replaced. Both Unreal maps and protected files remained
unchanged, with Causeway clean outside PIE. No export, import, placement
or runtime test was performed for the source study.
