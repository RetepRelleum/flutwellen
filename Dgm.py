import os
import glob
from qgis.core import QgsPolygon, QgsLineString, QgsGeometry
from .Layer import DgmL


class Dgm:
    def __init__(self, path, iface):
        # Sicheres Zusammenfügen des Suchpfads
        search_pattern = os.path.join(path, '*.tif')
        tif_files = glob.glob(search_pattern)

        if not tif_files:
            return

        polygons = []
        for filepath in tif_files:
            # Nur den Dateinamen ohne Ordnerpfad verwenden
            filename = os.path.basename(filepath)
            parts = filename.replace(".tif", "")

            # Koordinaten auslesen (z.B. '2600-1200' -> x=2600000, y=1200000)
            coords = parts.split('-')
            x = int(coords[0]) * 1000
            y = int(coords[1]) * 1000

            # Polygon für die 1x1 km Kachel erstellen (inkl. geschlossenem Ring)
            xa = [x, x + 1000, x + 1000, x, x]
            ya = [y, y, y + 1000, y + 1000, y]

            line = QgsLineString(xa, ya)
            pol = QgsPolygon(line)
            polygons.append(QgsGeometry(pol))

        # Alle Kacheln auf einmal verschmelzen (deutlich schneller als combine in der Schleife)
        perimeter_geom = QgsGeometry.unaryUnion(polygons)

        if perimeter_geom.isEmpty():
            return

        # Layer befüllen und auf den Perimeter zoomen
        dgm = DgmL('Perimeter')
        dgm.insertData(perimeter_geom)

        # Direkt auf den Layer-Extent zoomen (spart das Selektieren/Deselektieren)
        dgm.dgm.updateExtents()
        canvas = iface.mapCanvas()
        canvas.setExtent(dgm.dgm.extent())
        canvas.refresh()
