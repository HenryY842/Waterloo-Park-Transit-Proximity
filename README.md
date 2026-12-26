# Waterloo Park Transit Proximity

A spatial analysis of recreational park proximity to Grand River Transit bus stops in Waterloo, Ontario, using QGIS and municipal open data.

## Final Map

![Waterloo Park Transit Proximity](maps/Waterloo%20Park%20Transit%20Proximity.png)

[View the full-resolution PDF map](maps/Waterloo%20Park%20Transit%20Proximity.pdf)

## Project Objective

This project investigates the geographic proximity of recreational parks to bus stops in Waterloo and identifies park features with greater distances to nearby transit infrastructure.

## Key Findings

| Metric | Result |
|---|---:|
| Recreational park features analyzed | 156 |
| Within 400 metres of a bus stop | 127 (81.4%) |
| Beyond 400 metres | 29 (18.6%) |
| Mean nearest-stop distance | 261.4 m |
| Median nearest-stop distance | 154.5 m |
| Maximum nearest-stop distance | 1,968.4 m |

Several of the park features with the greatest distances to bus stops were concentrated near Waterloo's western municipal boundary.

### Five Most Distant Park Features

| Park | Nearest bus stop distance |
|---|---:|
| Rideau River Park | 1,968 m |
| Wasaga Park | 1,759 m |
| Pinery Trail Park | 1,418 m |
| Wild Rye Park | 1,247 m |
| Autumn Willow Park | 1,147 m |

## Methodology

1. Acquired municipal park boundaries and Grand River Transit GTFS data.
2. Selected 156 recreational park features in the Neighbourhood Parks, Community Parks, Major Park and Culturally Significant Parks categories.
3. Converted transit stop coordinates into geographic point features.
4. Reprojected spatial data to NAD83 / UTM Zone 17N (EPSG:26917).
5. Repaired invalid park geometries.
6. Generated dissolved 400-metre bus stop buffers.
7. Identified park polygons intersecting the buffer coverage; a park qualifies when any part of its polygon lies within 400 metres of a stop.
8. Calculated the minimum planar distance from each park polygon to the nearest of the 2,346 supplied stop points, in metres. A stop inside a polygon has distance zero.
9. Validated all stored distances independently against the stop geometries, and checked that buffer intersections and the saved within/beyond subsets agree with the distance classifications.
10. Calculated descriptive statistics and produced a thematic map.

## Tools and Skills

- QGIS 3.44
- Spatial joins and buffer analysis
- SQL attribute filtering
- Geometry validation and repair
- Coordinate reference systems
- Geospatial data preprocessing
- Descriptive statistics
- Cartographic design

## Limitations

Distances represent straight-line proximity between park polygons and bus stops, rather than actual pedestrian travel distances.

The analysis does not account for park entrances, walking routes, physical barriers, transit service frequency or accessibility requirements.

Counts refer to polygon features, which may include multiple records for a named park. The analysis uses the supplied stop snapshot without filtering stops by active service date. The map is dated December 2026; exact source download dates and the GTFS feed version were not recorded.

## Repository and QGIS project

- `maps/`: final PNG and PDF, exported from the saved layout at 300 DPI.
- `project/`: final QGIS project with relative paths.
- `data/`: park data, processed GeoPackages and municipal boundaries.
- `scripts/verify_project.py`: QGIS validation of layers, geometry, nearest distances, classifications and export metadata.

Download or clone the entire repository, then open [the QGIS project](project/Waterloo%20Park%20Transit%20Proximity.qgz) in QGIS 3.44 or later. Local analysis layers are included. The OpenStreetMap basemap requires an internet connection; its tiles are not bundled. The print layout is named **Waterloo Park Transit Proximity**.

To repeat the checks, run `scripts/verify_project.py` with QGIS's Python (on Windows, `python-qgis-ltr.bat scripts/verify_project.py`). The validation script also accepts the path to a separate repository copy as its first argument.

## Data Sources and Attribution

| Source | Included material | Licence |
|---|---|---|
| [City of Waterloo - Parks](https://data.waterloo.ca/datasets/City-of-Waterloo::parks/about) | Source park shapefile and derived park GeoPackages | [Waterloo Open Data User Licence](https://data.waterloo.ca/pages/open-data-licence) |
| [Grand River Transit - Open Data](https://www.grt.ca/about-grt/open-data/) | Stop points, derived 400 m buffers and nearest-stop attributes | [Region of Waterloo Open Data Licence](https://regionofwaterloo-018-ca.govstack.com/government-and-council/transparency-and-accountability/open-data/#Open-Data-Licence) |
| [Kitchener GeoHub - Municipal Boundary](https://open-kitchenergis.opendata.arcgis.com/datasets/KitchenerGIS::municipal-boundary/about) | Municipal boundary GeoJSON; the project filters to Waterloo | [Open Government Licence - The Corporation of the City of Kitchener](https://www.kitchener.ca/council-and-city-administration/data-and-maps/open-data-licence) |
| [OpenStreetMap](https://www.openstreetmap.org/copyright) | Online basemap visible in map exports | [OpenStreetMap copyright and licence terms](https://www.openstreetmap.org/copyright) |

Contains information provided by the City of Waterloo under licence.

Contains information provided by the Regional Municipality of Waterloo under licence.

Contains information licensed under the Open Government Licence - The Corporation of the City of Kitchener.

Basemap: © OpenStreetMap contributors. OpenStreetMap data is available under the [Open Database Licence](https://www.openstreetmap.org/copyright).

The municipal licences permit copying, adaptation and redistribution under their linked terms. Derived data has been filtered, reprojected, repaired, buffered or joined as described above. These sources do not endorse this project. Third-party rights remain with the respective providers; no blanket software licence is applied to these datasets. Raw GTFS text files are excluded from Git.

## Author

Henry Yuan

Geospatial Data Science (Co-op)<br>
University of Waterloo

December 2026
