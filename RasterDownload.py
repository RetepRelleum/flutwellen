import os
import requests
from collections import defaultdict
from pathlib import Path
import re
import json
from qgis.PyQt.QtCore import QUrl
from qgis.PyQt.QtNetwork import QNetworkRequest
import urllib.parse
from qgis.core import QgsBlockingNetworkRequest


class RasterDownloader:
    def __init__(self, path):
        self.path = path
        os.makedirs(self.path, exist_ok=True)
        # Zusammengesetzt, damit die URL beim Kopieren nicht abgeschnitten wird:
        host = "https://data.geo.admin.ch"
        endpoint = "/api/stac/v1/collections/ch.swisstopo.swissalti3d/items"
        self.items_url = host + endpoint

    def getData(self, x, y):
        ordner = Path(self.path)
        xx = int(x/1000)
        yy = int(y/1000)

        for datei in ordner.glob(f"*{xx}-{yy}.tif"):
            return

        xmi, ymi = self.lv95_to_wgs84(x - 100, y - 100)
        xma, yma = self.lv95_to_wgs84(x + 100, y + 100)

        bbox_str = f"{xmi},{ymi},{xma},{yma}"
        params = {
            "bbox": bbox_str,
            "limit": 100
        }

        url = QUrl(self.items_url + "?"+f"{urllib.parse.urlencode(params)}")
        request = QNetworkRequest(url)
        request.setHeader(QNetworkRequest.KnownHeaders.UserAgentHeader,
                          "PyQGIS-Flutwellen-Plugin (retep.relleum@bluewin.ch)")
        blocker = QgsBlockingNetworkRequest()
        err = blocker.get(request)

        if err == QgsBlockingNetworkRequest.NoError:
            raw_geojson = bytes(blocker.reply().content()).decode("utf-8")

        geojson_data = json.loads(raw_geojson)
        features = geojson_data.get("features", [])
        jahr = 1000

        for feature in features:
            assets = feature.get("assets", {})

            for asset in assets.values():
                is_tif = asset.get(
                    "type") == "image/tiff; application=geotiff; profile=cloud-optimized"
                gsd = asset.get("gsd")
                epsg = asset.get("proj:epsg", 2056)
                fn = os.path.basename(asset["href"])
                if is_tif and gsd == 0.5 and epsg == 2056 and jahr < int(fn[12:16]):
                    download_url = asset["href"]
                    filename = os.path.basename(download_url)
                    filename = filename[17:26]+".tif"
                    filepath = os.path.join(self.path, filename)
                    jahr = int(fn[12:16])

            if not os.path.exists(filepath):
                with requests.get(download_url, stream=True, timeout=60) as r:
                    r.raise_for_status()
                    with open(filepath, "wb") as f:
                        for chunk in r.iter_content(chunk_size=8192):
                            f.write(chunk)

    def lv95_to_wgs84(self, e: float, n: float) -> tuple[float, float]:
        y = (e - 2_600_000.0) / 1_000_000.0
        x = (n - 1_200_000.0) / 1_000_000.0

        lon_sec = (
            2.6779094
            + 4.728982 * y
            + 0.791484 * y * x
            + 0.1306 * y * (x ** 2)
            - 0.0436 * (y ** 3)
        )

        lat_sec = (
            16.9023892
            + 3.238272 * x
            - 0.270978 * (y ** 2)
            - 0.002528 * (x ** 2)
            - 0.0447 * (y ** 2) * x
            - 0.0140 * (x ** 3)
        )

        lon = lon_sec * 100.0 / 36.0
        lat = lat_sec * 100.0 / 36.0

        return lon, lat

    def loescheAlte(self):
        kacheln = defaultdict(list)
        ordner = Path(self.path)

        # Alle .tif-Dateien im Ordner durchgehen und nach Kachelnummer gruppieren
        for datei in ordner.glob("*.tif"):
            match = re.match(r"^(\d{4})_(\d{4}-\d{4})\.tif$", datei.name)
            if match:
                jahr = int(match.group(1))
                kachel_id = match.group(2)
                kacheln[kachel_id].append((jahr, datei))

        # Pro Kachel nach Jahr sortieren und alles außer der neuesten Datei löschen
        for kachel_id, versionen in kacheln.items():
            if len(versionen) > 1:
                # Nach Jahr aufsteigend sortieren
                versionen.sort(key=lambda x: x[0])

                # Alle älteren Versionen (ohne das letzte/neueste Element)
                for jahr, datei in versionen[:-1]:
                    os.remove(self.path+"/"+datei.name)
