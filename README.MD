# CTGREF Flood Wave Calculator (QGIS Plugin)

[🇩🇪 Deutsch](#deutsch) | [🇫🇷 Français](#français) | [🇮🇹 Italiano](#italiano) | [🇬🇧 English](#english)

---

## Deutsch

Vereinfachtes Verfahren («CTGREF») zur Berechnung einer Flutwelle mit primär eindimensionaler Ausbreitung – gemäss Anleitung des Bundesamtes für Energie (**BFE**, Publikation Nr. 7496 vom 26.06.2014).

Dieses QGIS-Plug-in dient als Hilfsmittel zur raschen Abschätzung einer Flutwelle im Falle eines Stauanlagenbruchs in der Schweiz.

> **⚠️ Haftungsausschluss (Disclaimer)**
> Die Benutzerin oder der Benutzer ist selbstständig für die Überprüfung der Ergebnisse verantwortlich und trägt die alleinige Verantwortung für allfällige Konsequenzen, die aus der Anwendung dieses Programms entstehen.

### Voraussetzungen & Datenvorbereitung

1. **Plug-in aktivieren:** Installieren und aktivieren Sie das Plug-in in QGIS über die Erweiterungsverwaltung.
2. **Projektordner anlegen:** Erstellen Sie ein neues Arbeitsverzeichnis, in das die benötigten Geodaten heruntergeladen werden.
3. **Benötigte Geodaten herunterladen:**
   * **Höhendaten (swisstopo):** GeoTIFF-Dateien von **swissALTI3D** oder **swissSURFACE3D** *(Empfehlung: in separaten Unterordnern ablegen)*.
   * **Gewässernetz (BAFU):** Datensatz *«Flussordnungszahl nach Strahler»* (`ch.bafu.flussordnungszahlen-strahler`).

### Eingebundene Hintergrundkarten (WMS)

Im Rahmen der Nutzung werden die folgenden zwei WMS-Layer von **swisstopo** eingebunden (Dienst: `https://wms.geo.admin.ch/`, Koordinatenbezugssystem: `EPSG:2056` / CH1903+ LV95):

| Layer-Bezeichnung | Technische Layer-ID |
| :--- | :--- |
| **Landeskarte (grau)** | `ch.swisstopo.pixelkarte-grau` |
| **swissALTI3D Reliefschattierung** | `ch.swisstopo.swissalti3d-reliefschattierung` |

---

## Français

Procédure simplifiée (« CTGREF ») pour le calcul d'une onde de submersion à propagation principalement unidimensionnelle – selon les directives de l'Office fédéral de l'énergie (**OFEN**, publication n° 7496 du 26.06.2014).

Ce plug-in QGIS sert d'outil pour estimer rapidement une onde de submersion en cas de rupture d'un ouvrage d'accumulation en Suisse.

> **⚠️ Clause de non-responsabilité (Disclaimer)**
> L'utilisatrice ou l'utilisateur est responsable de la vérification des résultats et assume l'entière responsabilité quant aux éventuelles conséquences découlant de l'utilisation de ce programme.

### Prérequis et préparation des données

1. **Activer le plug-in :** Installez et activez le plug-in dans QGIS via le gestionnaire d'extensions.
2. **Créer un dossier de projet :** Créez un nouveau répertoire de travail dans lequel les géodonnées requises seront téléchargées.
3. **Télécharger les géodonnées requises :**
   * **Données altimétriques (swisstopo) :** fichiers GeoTIFF de **swissALTI3D** ou **swissSURFACE3D** *(recommandation : enregistrer dans des sous-dossiers séparés)*.
   * **Réseau hydrographique (OFEV) :** jeu de données *« Numéro d'ordre des cours d'eau selon Strahler »* (`ch.bafu.flussordnungszahlen-strahler`).

### Couches d'arrière-plan intégrées (WMS)

Dans le cadre de l'utilisation, les deux couches WMS suivantes de **swisstopo** sont intégrées (service : `https://wms.geo.admin.ch/`, système de coordonnées : `EPSG:2056` / CH1903+ LV95) :

| Nom de la couche | Identifiant technique (Layer-ID) |
| :--- | :--- |
| **Carte nationale (grise)** | `ch.swisstopo.pixelkarte-grau` |
| **Ombrage du relief swissALTI3D** | `ch.swisstopo.swissalti3d-reliefschattierung` |

---

## Italiano

Procedura semplificata («CTGREF») per il calcolo di un'onda di piena a propagazione prevalentemente unidimensionale – secondo le direttive dell'Ufficio federale dell'energia (**UFE**, pubblicazione n. 7496 del 26.06.2014).

Questo plug-in QGIS funge da strumento ausiliario per la stima rapida di un'onda di piena in caso di rottura di un impianto di accumulazione in Svizzera.

> **⚠️ Esclusione di responsabilità (Disclaimer)**
> L'utente è responsabile della verifica dei risultati e si assume ogni responsabilità per eventuali conseguenze derivanti dall'utilizzo di questo programma.

### Prerequisiti e preparazione dei dati

1. **Attivare il plug-in:** Installare e attivare il plug-in in QGIS tramite il gestore delle estensioni.
2. **Creare una cartella di progetto:** Creare una nuova directory di lavoro in cui scaricare i geodati necessari.
3. **Scaricare i geodati necessari:**
   * **Dati altimetrici (swisstopo):** file GeoTIFF di **swissALTI3D** o **swissSURFACE3D** *(consiglio: salvare in sottocartelle separate)*.
   * **Rete idrografica (UFAM):** set di dati *«Numero d'ordine dei corsi d'acqua secondo Strahler»* (`ch.bafu.flussordnungszahlen-strahler`).

### Layer di sfondo integrati (WMS)

Durante l'utilizzo vengono integrati i seguenti due layer WMS di **swisstopo** (servizio: `https://wms.geo.admin.ch/`, sistema di riferimento: `EPSG:2056` / CH1903+ LV95):

| Nome del layer | ID tecnico del layer |
| :--- | :--- |
| **Carta nazionale (grigia)** | `ch.swisstopo.pixelkarte-grau` |
| **Ombreggiatura del rilievo swissALTI3D** | `ch.swisstopo.swissalti3d-reliefschattierung` |

---

## English

Simplified procedure ("CTGREF") for calculating a flood wave with primarily one-dimensional propagation – according to the guidelines of the Swiss Federal Office of Energy (**SFOE / BFE**, publication no. 7496 of June 26, 2014).

This QGIS plug-in serves as a tool for estimating a flood wave in the event of a dam breach in Switzerland.

> **⚠️ Disclaimer**
> The user is solely responsible for verifying the accuracy of the results and assumes all liability for any consequences arising from the use of this program.

### Prerequisites & Data Preparation

1. **Activate the Plug-in:** Install and enable the plug-in via the QGIS Plugin Manager.
2. **Create a Project Folder:** Create a new working directory to store the required geodata.
3. **Download Required Geodata:**
   * **Elevation Data (swisstopo):** GeoTIFF files from **swissALTI3D** or **swissSURFACE3D** *(recommended: store in separate subfolders)*.
   * **River Network (FOEN / BAFU):** Dataset *"Flussordnungszahl nach Strahler"* (`ch.bafu.flussordnungszahlen-strahler`).

### Integrated Background Layers (WMS)

The workflow integrates the following two **swisstopo** WMS layers (Service URL: `https://wms.geo.admin.ch/`, CRS: `EPSG:2056` / CH1903+ LV95):

| Layer Name | Technical Layer ID |
| :--- | :--- |
| **National Map (grey)** | `ch.swisstopo.pixelkarte-grau` |
| **swissALTI3D Hillshade** | `ch.swisstopo.swissalti3d-reliefschattierung` |
