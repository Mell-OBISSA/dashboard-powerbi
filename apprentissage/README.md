# Tableau de bord de l'apprentissage (Power BI)

Tableau de bord de suivi de contrats d'apprentissage, monté sous Power BI Desktop. Il suit le volume de contrats, le taux de rupture, la féminisation, l'âge et la prise en charge, avec une lecture par niveau de diplôme, région et OPCO.

Ce projet vient de mon domaine : je travaille sur la donnée de l'apprentissage. Les indicateurs suivis ici (taux de rupture, taux de féminisation, part RQTH, NPEC) sont ceux qu'on regarde vraiment dans ce secteur.

## Les données

Jeu de données entièrement synthétique (généré par `src/generer_apprentissage.py`). Aucune donnée réelle d'un organisme de formation. Les données reproduisent la forme d'un suivi de contrats : répartition réaliste par niveau de diplôme, taux de rupture plus élevé aux niveaux bas et chez les plus jeunes, féminisation très variable selon la filière (forte en gestion, faible en informatique).

5 000 contrats, de 2022 à 2025. Colonnes : identifiant, année, niveau, formation, région, OPCO, genre, âge, RQTH, statut, rupture (0/1), NPEC (montant de prise en charge).

Pour régénérer les données :

```bash
pip install pandas numpy
python src/generer_apprentissage.py
```

## Le point technique important : le taux de rupture

Le taux de rupture se calcule **sur les totaux** : somme des ruptures divisée par somme des contrats, jamais en moyenne de taux par ligne. Faire la moyenne de taux donnerait un résultat faux dès qu'on agrège plusieurs groupes de tailles différentes. La mesure DAX est écrite avec `DIVIDE` sur deux totaux recalculés dans le contexte du filtre, ce qui garde le chiffre juste à tous les niveaux. Le détail est dans `GUIDE_POWERBI.md`.

## Le tableau de bord

Deux pages :

- **Vue d'ensemble** : cartes (nombre de contrats, taux de rupture, taux de féminisation, âge moyen), contrats par année, taux de rupture par niveau, répartition par niveau et par genre.
- **Rupture et profils** : taux de rupture par région, distribution des âges, tableau par formation (volume, rupture, féminisation, NPEC), part RQTH.

## Contenu du dossier

- `src/generer_apprentissage.py` : le générateur de données.
- `data/apprentissage.csv` : le jeu de données.
- `GUIDE_POWERBI.md` : le guide de construction.
- `dashboard-apprentissage.pbix` : le fichier Power BI (à ajouter).
- `captures/` : captures d'écran du rendu (à ajouter).

## Stack technique

Power BI Desktop, DAX, Python (pandas, NumPy) pour la préparation des données.
