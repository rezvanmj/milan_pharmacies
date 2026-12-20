<<<<<<< HEAD
# data_management_pharmacy
 Pharmacy accessibility in Milan's neighbourhoods 
=======

# Pharmacy accessibility and walkability in Milan

Individual project for the course **Data Management and Visualization**, Master's degree in Data Science, Università di Milano-Bicocca (academic year 2026/27).

- **Data Management (DM):** Prof. Andrea Maurino
- **Data Visualization (DV):** Prof. Andrea Nelson Mauro

Author: [YOUR NAME] · Contact: [YOUR UNIVERSITY EMAIL]

## Research questions

1. How do the three available pharmacy lists for Milan (OpenStreetMap, Comune di Milano, Ministero della Salute) differ in coverage and quality?
2. How accessible are pharmacies across Milan's neighbourhoods?
3. **Walkability:** what is the walking distance along the street network (OpenStreetMap) from each area of the city to the nearest pharmacy?


## Which part belongs to which module

| Module | What it covers | Where |
|---|---|---|
| Data Management | Acquisition, integration and quality of the three sources; PostgreSQL + PostGIS database; walkability computation | `dm/`|
| Data Visualization | Charts and maps for the DV project work; the DV project PDF | `dv/` |
| Shared | Raw data, download scripts | `data/`, `scripts/` |

The DV charts are different from any chart used in the DM project. The DV project PDF states what comes from the DM project and links to it.

## Repository structure

```
.
├── data/
│   ├── raw/            # data as downloaded, never edited
│   └── processed/      # cleaned / integrated data
├── src/                # download and transformation scripts (Python, SQL)
├── dm/                 # Data Management deliverables
├── dv/                 # Data Visualization charts, maps and project PDF
├── exercises/          # DV exercises (one folder per exercise)
├── LICENSES/           # full licence texts
├── LICENSE             # MIT licence (code)
└── README.md
```



## Data sources

| # | Dataset | Publisher | Licence | Terms of use checked |
|---|---|---|---|---|
| 1 | [Farmacie nel Comune di Milano](https://dati.comune.milano.it/en/dataset/ds501_farmacie-nel-comune-di-milano) (DS501) | Comune di Milano | [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/) | [Comune di Milano – Legal notices](https://www.comune.milano.it/en/policy/note-legali) |
| 2 | [Farmacie](https://www.dati.salute.gov.it/it/dataset/farmacie/) | Ministero della Salute | [Italian Open Data License v2.0 (IODL 2.0)](https://dati.gov.it/content/italian-open-data-license-v20) | [Ministero della Salute – Note legali](https://www.salute.gov.it/new/it/altro/note-legali-2/) |
| 3 | OpenStreetMap: pharmacies (`amenity=pharmacy`) and street network | OpenStreetMap contributors | [Open Database License 1.0 (ODbL)](https://opendatacommons.org/licenses/odbl/1.0/) | [OpenStreetMap – Copyright and License](https://www.openstreetmap.org/copyright) |

Download date of each file: [TODO: add dates, e.g. "downloaded on 2026-12-xx"].
How the OSM data were extracted: [TODO: Overpass API / Geofabrik / OSMnx, with the query used].

### Notes from the licence check

- **Comune di Milano (DS501).** The dataset resource is released under CC0 1.0 (public domain dedication): it can be reused, modified and republished without conditions. The rest of the portal's content is under CC BY 4.0. The source is credited anyway.
- **Ministero della Salute – Farmacie.** Released under IODL 2.0, which allows reuse, including commercial reuse, and derived works, on condition that the source and the publisher are credited. The dataset page states that some of the published geographic coordinates were taken from OpenStreetMap ("© OpenStreetMap contributors"), so the OSM credit also applies to this dataset.
- **OpenStreetMap.** ODbL requires credit to OpenStreetMap and its contributors and a statement that the data are available under the ODbL. A database derived from OSM data (for example the walking-distance tables in `data/processed/`) may be redistributed only under the ODbL. Charts and maps produced from the data ("Produced Works") must carry the OSM attribution.

### Required attributions

- Contains data from the Comune di Milano – Open Data (DS501), CC0 1.0.
- Source: Ministero della Salute – Open Data, dataset "Farmacie", IODL 2.0.
- Map data © OpenStreetMap contributors, available under the Open Database License: https://www.openstreetmap.org/copyright

Every map and chart built on OSM data shows "© OpenStreetMap contributors".

## Licences of this repository

This repository contains different kinds of material, under different licences:

| Material | Licence |
|---|---|
| Source code (`scripts/`, SQL, notebooks) | [MIT](LICENSE) |
| Charts, maps, texts and project PDFs (`dv/`, `dm/` documents) | [Creative Commons Attribution-ShareAlike 4.0 (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/) |
| Derived databases built from OpenStreetMap data (`data/processed/` files that contain OSM data) | [Open Database License 1.0 (ODbL)](https://opendatacommons.org/licenses/odbl/1.0/) |
| Raw data (`data/raw/`) | The original licence of each source (see the table above) |

### Why these licences are compatible with the data

- **CC0** (Comune di Milano) places no conditions on reuse: any licence is compatible.
- **IODL 2.0** (Ministero della Salute) requires attribution only: compatible with CC BY-SA 4.0 as long as the source is credited.
- **ODbL** (OpenStreetMap) is a share-alike licence: derived databases stay under the ODbL; produced works (charts, maps) carry the OSM attribution. A share-alike licence (CC BY-SA 4.0) is used for the visual work, and no "No Derivatives" (ND) licence is used.

## Use of generative AI

The use of generative AI tools in this project is declared in the Generative AI Usage appendix of each project PDF, according to the course Learning Agreement.

---

*Last updated: 20 Dec*
>>>>>>> ca60ac5de4bc740ad7132fcafcd6e793b34f62fd
