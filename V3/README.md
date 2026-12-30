# V3 bracket designs

The release contains 1,200 generated parts in six design families. Each family has 200 ordered combinations of two wing layouts. V3 extends the V2 sketch vocabulary with ten additional motifs per family, shifted control points, variations of the central cheeks and, where applicable, raised pads or arch ribs. The 1,200 parts are distinct geometries. They share design rules and are not 1,200 independent topology inventions.

## Trace a design

Search for V3_arch_001 in the Dash explorer. Its JSON in Plans gives the actual polygon coordinates, openings, pin support profile and rib sections. The corresponding SVG in Sketches shows the deck and one cheek in profile. Orange denotes the cheeks and the dark shapes describe the extra material. The SVG is a dimensionless illustration of the source parameters. The JSON drives the FreeCAD operations. Profiles are drawn at separate scales.

1. Pair left and right patterns and modify their control points. Join them to the four fixed mounting pads and central deck. Reject disconnected or invalid decks.
2. Select 200 layouts per family by repeatedly choosing the candidate with the largest minimum Jaccard distance from the selected deck masks at roughly 2 mm sampling. The first selected plan has no predecessor. The plan_novelty column records this greedy selection distance.
3. Extrude the base with the four bores to 7.8486 mm, add any upper sections or arches, and fuse the two drilled pin cheeks. Apply the reference 0 coordinate transform. Export each design as STEP and binary STL.
4. Check both the original and reimported shape for a valid single solid, nominal bearing surfaces and bolt bores. Check STEP volume agreement within 1 ppm, STL closure, one mesh component, self-intersections and mesh volume within 0.5 percent.
5. Compare all 1,440 generated designs on a common 2 mm occupancy grid. Among the 1,200 V3 designs, median nearest overlap is 78.50 percent and the highest is 89.98 percent. Similarity is grid-dependent. No V3 mask matches any of the other 1,820 entries on the separate 64 cubed PCA grid. Eight repeated masks predate V3 on that coarse grid.

## Files

- dataset contains STEP, STL and JSON files by family. manifest.csv links each model, sketch and source plan.
- audit.csv gives the nearest generated design, overlap and checksums. The geometric checks do not establish strength, fatigue life, wall thickness, production feasibility or solver readiness.
- sdf contains 1,200 local float32 grids. The archive excludes these rebuildable arrays. The grid and negative-inside convention match the original data, using a 3.773 mm pitch. Thin features may disappear.
- scores.csv and variance.json give PCA projections and explained variance percentages. The fit populations are 381 originals, 501 originals plus V2, 621 pre-V3, 1,581 originals plus V3, and all 1,821. Each basis uses centered signed distances without per-axis scaling. The first three PCs of the full basis explain 75.64 percent. For ML evaluation refit on training data only.
- review includes a sample contact sheet and a live Dash screenshot. The dashboard code resides in the sibling Explorer folder. Use StartExplorer.cmd there. Restart previous sessions on port 8058.

## Rebuild in the project

Use the FreeCAD 1.1.3 Python interpreter. Scripts/plans.py selects layouts and Scripts/batch.py 7 processes them with seven workers. Existing JSON markers skip completed models. Regenerate in a clean working copy with the same subdirectories to avoid mixing plans and old solids. Run Scripts/fields.py, Scripts/project.py and Scripts/compare.py after all 1,200 models succeed. These require the sibling Explorer, V1 and V2 folders, the original SimJEB data, and the existing 240 cached grids. Do not run fields.py or compare.py on a partial dataset as they wait for completion.
