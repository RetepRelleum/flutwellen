import json
import os
import urllib.parse
from qgis.core import (QgsVectorLayer, QgsVectorFileWriter, QgsFeature,
                       QgsField, QgsCoordinateReferenceSystem, QgsFields, QgsWkbTypes, QgsProject,
                       QgsBlockingNetworkRequest, QgsSpatialIndex, QgsPointXY, QgsGeometry, QgsRectangle)

from qgis.PyQt.QtCore import QMetaType, QUrl
from qgis.PyQt.QtNetwork import QNetworkRequest


class ImportJson:
    def __init__(self, dbPath):
        self.dbPath = dbPath+"/fluss_flutwelle.gpkg"
        self.options = QgsVectorFileWriter.SaveVectorOptions()
        self.options.driverName = "GPKG"
        self.options.layerName = 'Flusslaeufe'
        self.letzterPunkt = QgsPointXY(0, 0)

        if os.path.exists(self.dbPath):
            # Datei existiert -> Layer darin erstellen oder überschreiben
            self.options.actionOnExistingFile = QgsVectorFileWriter.CreateOrOverwriteLayer
        else:
            felder = QgsFields()
            felder.append(QgsField("arc_id", QMetaType.Type.Int))

            writer = QgsVectorFileWriter.create(
                self.dbPath,
                felder,
                QgsWkbTypes.LineString,
                QgsCoordinateReferenceSystem("EPSG:2056"),
                QgsProject.instance().transformContext(),
                self.options
            )
            self.options.actionOnExistingFile = QgsVectorFileWriter.CreateOrOverwriteLayer
            del writer
        self.target_layer = QgsVectorLayer(
            self.dbPath, self.options.layerName, "ogr")

    def getDataByBafu(self, x, y):
    #  x = int(round(x/1000, 0)*1000)
    #  y = int(round(y/1000, 0)*1000)
        if self.letzterPunkt.distance(QgsPointXY(x, y)) < 500:
            return
        else:
            self.letzterPunkt = QgsPointXY(x, y)
        bbox = f"{x - 750},{y - 750},{x + 750},{y + 750}"
        params = {
            "geometry": bbox,
            "geometryType": "esriGeometryEnvelope",
            "sr": "2056",
            "layers": "all:ch.bafu.flussordnungszahlen-strahler",
            "mapExtent": bbox,
            "imageDisplay": "1000,1000,96",
            "tolerance": "0",
            "returnGeometry": "true",
            "geometryFormat": "geojson",
        }
        api_url = f"https://api3.geo.admin.ch/rest/services/ech/MapServer/identify?{urllib.parse.urlencode(params)}"
        url = QUrl(api_url)
        request = QNetworkRequest(url)
        request.setHeader(QNetworkRequest.KnownHeaders.UserAgentHeader,
                          "PyQGIS-Flutwellen-Plugin (retep.relleum@bluewin.ch)")
        request.setRawHeader(b"Referer", b"https://map.geo.admin.ch/")
        request.setRawHeader(b"Accept", b"application/json")

        blocker = QgsBlockingNetworkRequest()
        err = blocker.get(request)

        if err == QgsBlockingNetworkRequest.NoError:
            raw_geojson = bytes(blocker.reply().content()).decode("utf-8")

        geojson_data = json.loads(raw_geojson)
        features = geojson_data.get("results", [])
        clean_features = []
        for feat in features:
            clean_features.append({
                "type": "Feature",
                "id": feat.get("featureId"),
                "geometry": feat.get("geometry"),
                "properties": feat.get("properties", {})
            })

        fc = {
            "type": "FeatureCollection",
            "crs": {
                "type": "name",
                "properties": {"name": "urn:ogc:def:crs:EPSG::2056"}
            },
            "features": clean_features,
        }

        temp_layer = QgsVectorLayer(json.dumps(fc), "fluss_temp", "ogr")
        if not temp_layer.isValid():
            return

        # Optional: Bereits vorhandene arc_ids abfragen, um Duplikate an Kachelgrenzen zu vermeiden
        existing_ids = {f["arc_id"]
                        for f in self.target_layer.getFeatures()}
        fields = self.target_layer.fields()

        new_features = []

        for newdata in temp_layer.getFeatures():

            if newdata["arc_id"] not in existing_ids:
                feat = QgsFeature(fields)
                feat.setGeometry(newdata.geometry())
                feat.setAttribute("arc_id", newdata["arc_id"])
                new_features.append(feat)
        if new_features:
            if len(new_features) > 0:
                success, added = self.target_layer.dataProvider().addFeatures(new_features)
                pass

    def flussInDerNaehe(self, x: float, y: float, distanz: float) -> tuple[bool, QgsGeometry]:
        index = QgsSpatialIndex(self.target_layer.getFeatures())
        nearest_ids = index.nearestNeighbor(
            QgsPointXY(x, y), neighbors=1)
        if not nearest_ids:
            self.getDataByBafu(x, y)
            index = QgsSpatialIndex(self.target_layer.getFeatures())
            nearest_ids = index.nearestNeighbor(QgsPointXY(x, y), neighbors=1)
        if nearest_ids:
            feature_id = nearest_ids[0]
            naechstes_feature = self.target_layer.getFeature(feature_id)
            geom = naechstes_feature.geometry()
            distance = geom.distance(
                QgsGeometry.fromPointXY(QgsPointXY(x, y)))
        if distance < distanz:
            return True, geom
        else:
            if distance > 500:
                self.getDataByBafu(x, y)
                return False, None
            else:
                return False, None

    def next(self, x: float, y: float) -> QgsGeometry:
        self.getDataByBafu(x, y)
        index = QgsSpatialIndex(self.target_layer.getFeatures())
        tolerance = 12

        search_rect = QgsRectangle(
            x - tolerance,
            y - tolerance,
            x + tolerance,
            y + tolerance,
        )
        candidate_ids = index.intersects(search_rect)
        for feat in self.target_layer.getFeatures(candidate_ids):
            geom = feat.geometry()
            if geom.isEmpty():
                continue

            start_vertex = geom.vertexAt(0)
            start_point = QgsPointXY(start_vertex.x(), start_vertex.y())

            if list(geom.vertices())[-1].x()!=x:
                if start_point.distance(QgsPointXY(x, y)) <= tolerance:
                    return geom

        return None
