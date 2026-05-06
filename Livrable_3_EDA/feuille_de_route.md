# Feuille de route EDA — ImmoVision 360
## Livrable 3 : Exploration des données du quartier Élysée

**Table utilisée :** `elysee_tabular` (base PostgreSQL `immovision360`)  
**Contexte :** Répondre aux questions de la Maire de Paris sur l'impact d'Airbnb dans le quartier Élysée.

---

## Tableau : Question / Hypothèse → Variable(s) → Graphique envisagé

| # | Question / Hypothèse | Variable(s) retenue(s) + nature | Graphique envisagé (type, axes, filtres) |
|---|---|---|---|
| 1 | **Peu d'acteurs concentrent-ils l'offre ?** La Maire s'inquiète que le marché soit dominé par des professionnels. | `calculated_host_listings_count` → **quantitative** (proxy : concentration du marché entre peu d'hôtes) | Histogramme (x = nb d'annonces, y = fréquence) + courbe de fréquences cumulées. Pas de filtre. |
| 2 | **Les logements très disponibles sont-ils aussi les plus "catalogue" ?** Un logement dispo 365j/an ressemble-t-il à une offre hôtelière standardisée ? | `availability_365` → **quantitative** × `standardization_score` → **ordinal** (-1/0/1) (proxy : usage commercial vs personnel) | Boxplot : x = standardization_score (labels lisibles), y = availability_365. Exclure ou isoler les -1 dans un commentaire. |
| 3 | **La réactivité "service client" varie-t-elle selon le type de logement ?** Les hôtes de logements entiers répondent-ils plus vite, comme des professionnels ? | `host_response_time_code` → **ordinal** × `room_type_code` → **catégorielle nominale** (proxy : niveau de professionnalisation selon le type de bien) | Barres groupées (tableau de contingence en %) : x = room_type_code (labels), couleurs = host_response_time_code. Exclure les -1 des deux colonnes. |
| 4 | **Les hôtes multi-annonces ont-ils un meilleur taux de réponse ?** On suppose qu'un hôte professionnel (nombreuses annonces) est aussi plus réactif. | `calculated_host_listings_count` → **quantitative** × `host_response_rate_num` → **quantitative** (proxy : professionnalisme = beaucoup d'annonces + réponse rapide) | Nuage de points : x = calculated_host_listings_count, y = host_response_rate_num. Filtrer host_response_rate_num ≠ -1. Ajouter ligne de tendance. |
| 5 | **Vue d'ensemble : quelles variables varient ensemble ?** Existe-t-il des liaisons globales entre les indicateurs du fichier ? | Toutes les colonnes numériques hors `id` → **quantitatives / ordinales** | Matrice de corrélation de Pearson + heatmap. Toutes les 7 features. Commentaire sur les paires les plus fortes/faibles. |

---

## Variables du fichier — Rappel des natures

| Colonne | Nature | Description courte |
|---|---|---|
| `id` | Identifiant | Numéro unique de l'annonce — pas à analyser comme mesure |
| `calculated_host_listings_count` | Quantitative | Nb d'annonces du même hôte |
| `availability_365` | Quantitative | Jours de dispo sur l'année (0–365) |
| `host_response_rate_num` | Quantitative | Taux de réponse en % (0–100) |
| `room_type_code` | Catégorielle nominale | Type de logement (0=Shared, 1=Private, 2=Entire, 3=Hotel) |
| `host_response_time_code` | Ordinale | Délai de réponse (0=rapide → 3=lent) |
| `standardization_score` | Ordinal / Score synthèse | Image du logement (-1=Autre, 0=Personnel, 1=Industrialisé) |
| `neighborhood_impact_score` | Ordinal / Score synthèse | Profil du texte (-1=Autre, 0=Voisinage naturel, 1=Hôtélisé) |

> **Note :** Dans toute l'analyse, **-1 = information non disponible** (valeur manquante remplacée lors du chargement). À distinguer des 0 métier (ex : 0 jour de disponibilité).

---

*Feuille de route — Livrable 3 EDA — ImmoVision 360*
