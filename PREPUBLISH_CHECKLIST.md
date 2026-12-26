# Pre-publishing checklist

28/28 repository checks verified on 26 December 2026 with QGIS 3.44.14.

## 1. Repository organization

- [x] README.md is in the repository root.
- [x] `maps/` contains the final PNG and PDF.
- [x] `project/` contains the final QGIS project.
- [x] `data/` contains the GeoPackages, source park shapefile and municipal boundary.
- [x] Raw GTFS text, backups, verification scratch files and accidental terminal output are excluded from publication.

## 2. QGIS project functionality

- [x] The final parks layer contains 156 features.
- [x] All five required layers load successfully in QGIS.
- [x] No required layer is temporary or empty; the temporary Statistics table was removed.
- [x] Every local layer source resolves inside the repository; the online basemap requires internet access.
- [x] Project paths are Relative; machine-specific export/GPS paths were removed.
- [x] The layout, labels, colours and legend are preserved; the stale park legend reference was repaired and label callouts enabled.
- [x] A separate copy in a different directory opens and passes the same QGIS verification.

## 3. Final map quality

- [x] Title, subtitle and legend match the saved project and analysis.
- [x] The five highlighted park labels are anchored to their park features with callouts enabled.
- [x] Scale bar and north arrow are included.
- [x] Data sources, Henry Yuan, EPSG:26917 and straight-line methodology are included.
- [x] PNG and PDF were exported from the saved layout at 300 DPI; PNG resolution metadata was checked and the PDF was independently rendered for inspection.
- [x] The map reports 127 of 156 park features within 400 m (81.4%).

## 4. README and data sources

- [x] README image path resolves to the actual PNG filename.
- [x] README PDF link resolves to the included PDF.
- [x] All 156 distances were independently recalculated within 1 cm; mean, median, maximum, buffer classifications and saved within/beyond subsets agree.
- [x] Limitations explain straight-line distance, entrances, barriers, walking routes, service availability and feature counts.
- [x] Source links, licence links and provider attribution are included; OpenStreetMap attribution and its copyright URL also appear on the map.
- [x] Official City of Waterloo, Region of Waterloo and Kitchener licence terms permit redistribution of the supplied municipal datasets and their derivatives.

## 5. Git preparation

- [x] `.gitignore` excludes raw GTFS text and QGIS backups.
- [x] The publication file list was reviewed for accidental files, credentials and unrelated personal paths.
- [x] The publication includes README, map exports, QGIS project and permitted datasets.
- [x] `origin` is `https://github.com/HenryY842/Waterloo-Park-Transit-Proximity.git`, branch `main`.

Run `scripts/verify_project.py` with QGIS's Python to repeat the functional checks. The online basemap is separate from the local analysis data; the repository does not bundle map tiles. Source download dates and the original GTFS feed version were not recorded.

Some files in the original `data+processed/` directory may remain locked by an already-open QGIS session. That directory is ignored; the published project uses `data/`. Reopen the saved project before further editing so the older open session does not overwrite the prepared version.
