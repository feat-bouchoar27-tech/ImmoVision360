 # ImmoVision 360 – Data Lake Bronze

## Mission
Créer la zone Raw Data du Data Lake ImmoVision 360
pour étudier la gentrification du quartier Élysée (Paris 8e).

## Structure du répertoire

/ImmoVision360_DataLake
├── /data/raw
│   ├── /tabular
│   │   ├── listings.csv
│   │   └── reviews.csv
│   ├── /images
│   └── /texts
├── /scripts
│   ├── 01_ingestion_images.py
│   ├── 02_ingestion_textes.py
│   └── 03_sanity_check.py
└── README.md

## Notice d'exécution

1. Installer : pip install pandas requests Pillow
2. Script images : python scripts/01_ingestion_images.py
3. Script textes : python scripts/02_ingestion_textes.py
4. Audit : python scripts/03_sanity_check.py

## Audit des Données

Total annonces CSV     : 81 853
Images téléchargées    : 2 453
Taux images            : 3.0%
Fichiers texte créés   : 63 893
Taux textes            : 78.1%

## Analyse des Pertes

Les images couvrent uniquement le quartier Élysée.
Le taux de 3% reflète le filtre géographique volontaire.
Les 17 960 textes manquants sont des annonces sans commentaires.
