# Guide Power BI : Tableau de Bord Apprentissage

Ce guide reproduit dans Power BI Desktop, à l'identique, la version web du tableau de bord apprentissage. Même données, mêmes indicateurs, mêmes graphiques, même mise en page.

Données utilisées : `data/apprentissage.csv` (déjà dans ce dossier). Colonnes : contrat_id, annee, niveau, formation, region, opco, genre, age, rqth, statut, rompu, npec. La colonne `rompu` vaut 1 si le contrat a été rompu, 0 sinon.

## 1. Importer les données

1. Accueil > Obtenir les données > Texte/CSV, choisis `apprentissage.csv`, puis Transformer les données.
2. Types : annee en Nombre entier, age en Nombre entier, rompu en Nombre entier, npec en Nombre décimal, le reste en Texte.
3. Fermer et appliquer. La table s'appelle `apprentissage`.

## 2. Mesures

Le point clé de ce tableau : le taux de rupture se calcule sur les totaux (somme des ruptures divisée par le nombre de contrats), jamais en moyenne de taux. La formule ci-dessous le fait correctement.

Modélisation > Nouvelle mesure, une par une :

```DAX
Nb contrats = COUNTROWS(apprentissage)
```

```DAX
Taux de rupture = DIVIDE(SUM(apprentissage[rompu]), [Nb contrats])
```

```DAX
Feminisation = DIVIDE(
    CALCULATE([Nb contrats], apprentissage[genre] = "Femme"),
    [Nb contrats]
)
```

```DAX
Age moyen = AVERAGE(apprentissage[age])
```

```DAX
NPEC moyen = AVERAGE(apprentissage[npec])
```

Formate `Taux de rupture` et `Feminisation` en Pourcentage, 1 décimale (Outils de mesure > Format). `Age moyen` en Nombre décimal, 1 décimale. `NPEC moyen` en Nombre entier.

## 3. Appliquer le thème

Affichage > Thèmes > Rechercher des thèmes, choisis `theme-dashboards-mell.json` (racine du dossier dashboard-powerbi).

## 4. Bandeau de titre

- Zone de texte : `Tableau de Bord Apprentissage` en gras, taille 24.
- Ligne grise dessous : `Suivi des contrats : rupture, feminisation, age et prise en charge (2022-2025)`.
- Rectangle fin #6C5CE7 à gauche du titre.

## 5. Les filtres (slicers)

Quatre segments, tous en Liste déroulante :

- `annee`
- `region`
- `opco`
- `niveau`

## 6. Les quatre cartes KPI

Visuel Carte pour chacune :

- Carte 1 : `Nb contrats`.
- Carte 2 : `Taux de rupture`.
- Carte 3 : `Feminisation`.
- Carte 4 : `Age moyen`.

## 7. Contrats par année (barres)

- Visuel Histogramme groupé.
- Axe X : `annee`. Axe Y : `Nb contrats`.
- Titre : `Contrats par annee`.
- Si l'axe n'est pas dans l'ordre, trie par `annee` croissant (les trois points > Trier l'axe).

## 8. Répartition par niveau (donut)

- Visuel Graphique en anneau.
- Légende : `niveau`. Valeurs : `Nb contrats`.
- Titre : `Repartition par niveau`.

## 9. Taux de rupture par OPCO (barres horizontales)

- Visuel Graphique à barres groupées.
- Axe Y : `opco`. Axe X : `Taux de rupture`.
- Titre : `Taux de rupture par OPCO`.
- Trie par `Taux de rupture` décroissant.

## 10. Détail par niveau (tableau)

- Visuel Table.
- Colonnes : `niveau`, puis `Nb contrats`, `Taux de rupture`, `Feminisation`, `Age moyen`, `NPEC moyen`.
- Titre : `Detail par niveau de formation`.
- Format > Total : activé. La ligne de total affichera le bon taux de rupture global, car la mesure se recalcule sur l'ensemble.

## 11. Mise en page

Comme la version web : titre, quatre segments, quatre cartes KPI, puis barres + donut + barres horizontales, et le tableau en bas sur toute la largeur.

## 12. Enregistrer pour GitHub

Fichier > Enregistrer sous > `apprentissage.pbix`, dans ce dossier (`dashboard-powerbi/apprentissage/`). Puis `git add .`, `git commit`, `git push` depuis `dashboard-powerbi`.
