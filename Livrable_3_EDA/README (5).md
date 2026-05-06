# Livrable 3 — EDA : Analyse Exploratoire des Données

## 📌 Contexte

Ce livrable s'inscrit dans le projet **ImmoVision 360**, une analyse de l'impact d'Airbnb dans le quartier **Élysée (Paris)**. L'objectif est de répondre aux questions de la Maire de Paris sur la concentration du marché et l'airbnbisation du quartier.

---

## 📁 Contenu du dossier

| Fichier | Description |
|---|---|
| `EDA.ipynb` | Notebook Jupyter complet — Blocs B (univarié) + C (croisements) |
| `feuille_de_route.md` | Tableau des 5 questions métier avec variables et graphiques planifiés (Bloc A) |
| `README.md` | Ce fichier |

---

## 🗄️ Connexion à la base de données

Les données sont chargées depuis **PostgreSQL** :

```python
conn = psycopg2.connect(
    host='localhost',
    port=5433,
    database='immovision360',
    user='postgres',
    password='****'
)
df = pd.read_sql('SELECT * FROM elysee_tabular;', conn)
```

---

## 🧹 Traitement des valeurs manquantes

Toutes les valeurs manquantes sont remplacées par **-1**, qui signifie **"information non disponible"**. Ce code est distinct des 0 métier (ex : 0 jour de disponibilité).

```python
df = df.fillna(-1)
```

---

## 📊 Structure du Notebook EDA.ipynb

### Bloc B — Description univariée
Chaque variable est analysée individuellement :
- `id` — Identifiant unique
- `calculated_host_listings_count` — Nb annonces par hôte
- `availability_365` — Disponibilité annuelle
- `host_response_rate_num` — Taux de réponse
- `room_type_code` — Type de logement
- `host_response_time_code` — Délai de réponse
- `standardization_score` — Score vision (simulé)
- `neighborhood_impact_score` — Score NLP (simulé)

### Bloc C — Croisements entre variables (5 analyses)
1. Concentration de l'offre (courbe cumulée)
2. Disponibilité × Score standardisation (boxplot)
3. Type de logement × Délai de réponse (barres groupées)
4. Nb annonces × Taux de réponse (nuage de points)
5. Matrice de corrélation globale (heatmap)

---

## ⚠️ Limites de l'analyse

- `standardization_score` et `neighborhood_impact_score` sont des **valeurs aléatoires** (-1, 0, 1) conformément aux consignes du Livrable 2. Les croisements impliquant ces colonnes sont illustratifs du pipeline, pas des conclusions métier définitives.
- Corrélation ≠ causalité — toutes les interprétations sont formulées avec prudence.

---

## 🛠️ Librairies utilisées

```bash
pip install pandas psycopg2 matplotlib seaborn jupyter ipykernel
```

---

*Livrable 3 EDA — ImmoVision 360*
