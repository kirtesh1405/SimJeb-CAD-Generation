# SimJEB CAD Generation (V3)

1,200 generated bracket designs in six clusters (arch, beam, block, butterfly, flat, other), 200 per cluster.

## Start here

Open [`reports/SimJEB_V3_1200_Concepts.xlsx`](reports/SimJEB_V3_1200_Concepts.xlsx). It has one row per design with the cluster name, 2D sketch, isometric, front, top and side views, and the geometry values. GitHub cannot preview it, so download it first (**Download raw file**).

## Contents

| Path | What is in it |
|---|---|
| `V3/dataset/<cluster>/` | STEP, STL and JSON for each design |
| `V3/Images/{sketch2d,isometric,front,top,side}/` | PNG images, named by design ID |
| `V3/Sketches/` | Source 2D sketches (SVG) |
| `V3/Plans/` | Generation parameters for each design (JSON) |
| `V3/manifest.csv` | Index linking model, sketch and plan |
| `V3/audit.csv` | Nearest design, overlap, checksums, CAD check |
| `V3/scores.csv`, `V3/variance.json` | PCA coordinates and explained variance |
| `V3/Scripts/` | Generation code (FreeCAD 1.1 Python) |
| `V3/review/` | Sample contact sheet and dashboard screenshot |
| `Explorer/` | Plotly Dash viewer |
| `reports/` | Excel catalogue, and the earlier **V2** report (DOCX and PDF) |

See [`V3/README.md`](V3/README.md) for the method and its limits. The geometric checks do not establish strength, fatigue life, wall thickness or manufacturability.

## Get the files

    git clone https://github.com/kirtesh1405/SimJeb-CAD-Generation.git

Or use **Code > Download ZIP**.

## Run the viewer (Windows, Python 3.11)

    cd Explorer
    StartExplorer.cmd

The first run installs Dash and Plotly from the internet. The plot also shows points for the original, V1 and V2 brackets, but their models are not in this repository, so only V3 designs open. `Explorer/README.md` describes the author's full local setup, and `test_app.py` and the `verify_*.py` scripts need that setup.

## Not included

- `V3/sdf/` (about 1.2 GB of signed-distance grids). Rebuilding them, the PCA scores or the audit also needs the original SimJEB data and V1/V2, which are not here.
- The ZIP archive of V3, which duplicates these files.
- Original SimJEB meshes, V1 and V2.
