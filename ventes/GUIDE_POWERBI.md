# Guide Power BI : Tableau de Bord Ventes

Ce guide reproduit dans Power BI Desktop, à l'identique, la version web du tableau de bord ventes. Même données, mêmes indicateurs, mêmes graphiques, même mise en page.

Données utilisées : `data/ventes.csv` (déjà dans ce dossier). Colonnes : commande_id, date_commande, region, segment, categorie, sous_categorie, produit, quantite, remise, ventes, cout, marge.

## 1. Importer les données

1. Power BI Desktop > Accueil > Obtenir les données > Texte/CSV.
2. Choisis `ventes.csv`, puis Transformer les données.
3. Vérifie les types : date_commande en Date, ventes/cout/marge/remise en Nombre décimal, quantite en Nombre entier, le reste en Texte.
4. Accueil > Fermer et appliquer. La table s'appelle `ventes`.

## 2. Colonnes de date

Vue Données, table `ventes`, Modélisation > Nouvelle colonne, trois colonnes :

```DAX
Annee = YEAR(ventes[date_commande])
```

```DAX
MoisNum = MONTH(ventes[date_commande])
```

```DAX
Mois = FORMAT(ventes[date_commande], "MMMM")
```

Puis sélectionne la colonne `Mois` > Outils de colonne > Trier par colonne > `MoisNum`. Les mois seront dans l'ordre du calendrier.

## 3. Mesures

Modélisation > Nouvelle mesure, une par une :

```DAX
CA Total = SUM(ventes[ventes])
```

```DAX
Cout Total = SUM(ventes[cout])
```

```DAX
Marge Totale = SUM(ventes[marge])
```

```DAX
Taux de marge = DIVIDE([Marge Totale], [CA Total])
```

Sélectionne `Taux de marge` > Outils de mesure > Format > Pourcentage, 1 décimale. Il affichera 27,0 %.

## 4. Appliquer le thème

Affichage > Thèmes > Rechercher des thèmes, choisis `theme-dashboards-mell.json` (à la racine du dossier dashboard-powerbi). Fond clair, cartes arrondies, palette violet, teal, ambre.

## 5. Bandeau de titre

- Insérer > Zone de texte : `Tableau de Bord Ventes` en gras, taille 24.
- Dessous, ligne grise plus petite : `Chiffre d'affaires, marge et repartition par categorie, produit et region (2023-2025)`.
- Insérer > Formes > Rectangle fin et haut, couleur #6C5CE7, à gauche du titre.

## 6. Les filtres (slicers)

Quatre segments alignés sous le titre. Pour chacun : zone vide > visuel Segment > glisser le champ.

- `Annee` : style Liste déroulante. Ouvre-le et sélectionne 2025 par défaut (comme la version web).
- `region` : Liste déroulante.
- `categorie` : Liste déroulante.
- `segment` : Liste déroulante.

## 7. Les trois cartes KPI

Visuel Carte pour chacune :

- Carte 1 : mesure `CA Total`.
- Carte 2 : mesure `Marge Totale`.
- Carte 3 : mesure `Taux de marge`.

Pour l'affichage des grands nombres : Carte > Format > Valeur d'appel > Unités d'affichage. Mets Milliers pour obtenir le rendu 714,6 K, ou Aucune pour le nombre complet. Le `Taux de marge` reste en pourcentage.

## 8. CA par mois (courbe)

- Visuel Graphique en courbes.
- Axe X : `Mois`. Axe Y : `CA Total`.
- Titre : `CA par mois`.

## 9. Répartition du CA par catégorie (donut)

- Visuel Graphique en anneau.
- Légende : `categorie`. Valeurs : `CA Total`.
- Titre : `Repartition du CA par categorie`.
- Format > Étiquettes de détail : affiche la valeur et le pourcentage.

## 10. CA et marge par produit (barres horizontales)

- Visuel Graphique à barres groupées.
- Axe Y : `produit`.
- Axe X : glisse `CA Total` puis `Marge Totale` (deux séries).
- Titre : `CA et marge par produit`.
- Les trois points du visuel > Trier l'axe > par `CA Total`, décroissant.
- Pour n'afficher que les premiers produits comme la version web, tu peux ajouter un filtre de type N premiers (volet Filtres > produit > Filtrage N premiers > Haut 8 par CA Total).

## 11. Détail par produit (tableau)

- Visuel Table.
- Colonnes dans cet ordre : `produit`, `categorie`, puis les mesures `CA Total`, `Cout Total`, `Marge Totale`, `Taux de marge`.
- Titre : `Detail par produit`.
- Format > Total : activé, pour la ligne de totaux en bas.
- Trie la colonne CA Total en décroissant (clic sur l'en-tête de colonne).

## 12. Mise en page

Dispose comme la version web : titre en haut, les quatre segments sur une ligne, les trois cartes KPI, puis courbe + donut + barres sur une ligne, et le tableau en bas sur toute la largeur. Sélectionne plusieurs visuels avec Ctrl, puis Format > Aligner pour un rendu propre.

## 13. Enregistrer pour GitHub

Fichier > Enregistrer sous > `ventes.pbix`, dans ce dossier (`dashboard-powerbi/ventes/`). Ensuite, depuis `dashboard-powerbi` : `git add .` puis `git commit` et `git push`.
