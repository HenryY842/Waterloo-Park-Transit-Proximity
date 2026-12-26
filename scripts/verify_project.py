"""Verify the portable project, geometry, distances and published map metadata.

Run with QGIS's Python, for example:
  python-qgis-ltr.bat scripts/verify_project.py
"""
import math
import os
from pathlib import Path
import re
import statistics
import struct
import sys
import xml.etree.ElementTree as ET
import zipfile

os.environ.setdefault("QT_QPA_PLATFORM", "windows" if os.name == "nt" else "offscreen")
from qgis.core import QgsApplication, QgsProject, QgsSpatialIndex, QgsVectorLayer


def verify(root):
    project_path = root / "project/Waterloo Park Transit Proximity.qgz"
    project = QgsProject.instance()
    assert project.read(str(project_path)), "Project failed to open"
    with zipfile.ZipFile(project_path) as archive:
        xml = ET.fromstring(archive.read(next(n for n in archive.namelist() if n.endswith(".qgs"))))
    assert xml.findtext("properties/Paths/Absolute") == "false", "Paths must be relative"
    assert not re.search(r"(?<![A-Za-z])[A-Za-z]:[/\\]", ET.tostring(xml, encoding="unicode")), "Machine-specific path found"
    for item in xml.findall("projectlayers/maplayer"):
        source = item.findtext("datasource")
        assert item.findtext("provider") != "memory", "Temporary layer found"
        if item.findtext("provider") == "ogr":
            local = source.split("|", 1)[0]
            assert not Path(local).is_absolute(), local
            resolved = (project_path.parent / local).resolve()
            assert resolved.is_relative_to(root), local
            assert resolved.is_file(), local
    for layer in project.mapLayers().values():
        assert layer.isValid(), f"Invalid layer: {layer.name()}"
        if isinstance(layer, QgsVectorLayer):
            assert layer.featureCount() > 0, f"Empty layer: {layer.name()}"
            for feature in layer.getFeatures():
                geometry = feature.geometry()
                assert not geometry.isEmpty(), f"Empty geometry in {layer.name()}"
                assert geometry.isGeosValid(), f"Invalid geometry in {layer.name()}"
        print(f"PASS layer {layer.name()}")

    parks = project.mapLayersByName("parks_nearest_transit_final")[0]
    stops = project.mapLayersByName("bus_stops")[0]
    buffers = project.mapLayersByName("bus_stop_buffers")[0]
    assert parks.crs().authid() == stops.crs().authid() == buffers.crs().authid() == "EPSG:26917"
    features = list(parks.getFeatures())
    assert len(features) == 156
    index = QgsSpatialIndex(stops.getFeatures(), flags=QgsSpatialIndex.FlagStoreFeatureGeometries)
    buffer_geometry = next(buffers.getFeatures()).geometry()
    distances = []
    buffer_count = 0
    for park in features:
        distance = park["distance"]
        assert distance is not None and math.isfinite(distance) and distance >= 0
        nearest = index.nearestNeighbor(park.geometry(), 1)
        calculated = min(park.geometry().distance(index.geometry(fid)) for fid in nearest)
        assert abs(calculated - distance) < 0.01, f"Distance mismatch: {park['PARK_NAME']}"
        intersects = park.geometry().intersects(buffer_geometry)
        buffer_count += int(intersects)
        assert intersects == (distance <= 400), f"Buffer mismatch: {park['PARK_NAME']}"
        distances.append(distance)
    assert buffer_count == sum(d <= 400 for d in distances) == 127
    assert round(statistics.mean(distances), 1) == 261.4
    assert round(statistics.median(distances), 1) == 154.5
    assert round(max(distances), 1) == 1968.4
    expected = {"parks_within_400m.gpkg": [f for f in features if f["distance"] <= 400],
                "parks_beyond_400m.gpkg": [f for f in features if f["distance"] > 400]}
    for filename, remaining in expected.items():
        subset = QgsVectorLayer(str(root / "data" / filename), filename, "ogr")
        assert subset.isValid() and subset.featureCount() == len(remaining), filename
        for feature in subset.getFeatures():
            # Exported polygons may have a different ring/vertex ordering.
            match = next((i for i, other in enumerate(remaining)
                          if feature["PARK_NAME"] == other["PARK_NAME"]
                          and feature.geometry().isGeosEqual(other.geometry())), None)
            assert match is not None, f"Subset geometry mismatch: {filename} {feature['PARK_NAME']}"
            remaining.pop(match)
        assert not remaining, filename
    print("PASS 156 parks; 127 within 400 m (81.4%); 29 beyond (18.6%)")
    print("PASS all stored distances independently match nearest-stop geometry within 1 cm")
    print("PASS dissolved buffers and saved subsets match the distance classifications")
    print("PASS mean 261.4 m; median 154.5 m; maximum 1,968.4 m")

    layouts = project.layoutManager().layouts()
    assert len(layouts) == 1 and layouts[0].renderContext().dpi() == 300
    assert parks.labelsEnabled() and parks.labeling().settings().callout().enabled()
    for node in xml.findall(".//LayoutItem[@type='65642']/layer-tree-group/layer-tree-layer"):
        assert node.get("id") in project.mapLayers(), "Legend refers to a missing layer"
    with (root / "maps/Waterloo Park Transit Proximity.png").open("rb") as png:
        assert png.read(8) == b"\x89PNG\r\n\x1a\n"
        dpi = None
        while header := png.read(8):
            length, kind = struct.unpack(">I4s", header)
            data = png.read(length)
            png.read(4)
            if kind == b"pHYs":
                x, y, unit = struct.unpack(">IIB", data)
                assert unit == 1 and abs(x * 0.0254 - 300) < 0.1 and x == y
                dpi = x * 0.0254
            if kind == b"IEND":
                break
        assert dpi, "PNG is missing DPI metadata"
    assert (root / "maps/Waterloo Park Transit Proximity.pdf").read_bytes().startswith(b"%PDF-")
    print("PASS relative paths, saved layout, label callouts, 300 DPI PNG and PDF")
    project.clear()


if __name__ == "__main__":
    app = QgsApplication([], False)
    app.initQgis()
    verify(Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1])
