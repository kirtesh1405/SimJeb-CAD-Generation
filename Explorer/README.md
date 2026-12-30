# SimJEB Plotly Dash

In Windows Command Prompt run

    cd /d D:\SimJeb_CAD_Generations\Explorer
    StartExplorer.cmd

The browser opens http://127.0.0.1:8058/ automatically after the Dash layout responds. Leave Command Prompt open while using the application. Stop with Ctrl+C.

The launcher uses the local .venv and Python 3.11. Manual launch from this folder is .venv\Scripts\python.exe app.py. If you extract a fresh copy of the package, run StartExplorer.cmd in that folder to install the bundled wheels for Windows x64 Python 3.11. Run .venv\Scripts\python.exe test_app.py to test the server callbacks, filtering and previews.

## V3 explorer

The app reads ../V3/scores.csv and ../V3/variance.json and loads the selected OBJ or STL on demand. Keep V1, V2, V3 and Explorer together. Original OBJ files are read from D:/Sim_Jeb_Data. The files scores.csv and variance.json inside Explorer are retained for the earlier 621-part analysis.

Select a marker or search by ID. Rotate the model by dragging, zoom with the wheel or choose an orthographic preset. V3 provides an SVG, construction sequence, JSON plan and downloads. V2 has final plan images. Original and V1 have only reference images. Geometry is shown using actual triangles with face shading.

The default PCA uses all 1,821 rows. To see novelty relative to the source set, select Original only (381) under Fit PCA on. Visibility filters do not refit PCA. Crosses represent V3, diamonds V2, squares V1 and circles original designs. The family selector uses design intent, not learned cluster assignments. Restart the app to pick up changes to scores or code.
