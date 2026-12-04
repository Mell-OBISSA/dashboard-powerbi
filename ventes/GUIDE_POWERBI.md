# Guide de construction du tableau de bord Power BI (ventes)

Ce guide permet de monter le tableau de bord dans Power BI Desktop à partir du fichier `data/ventes.csv`. Compte environ vingt minutes. À la fin, enregistrez le `.pbix` dans ce dossier et exportez deux ou trois captures dans `captures/`.

## 1. Importer les données

1. Power BI Desktop, onglet **Accueil** > **Obtenir les données** > **Texte/CSV**, choisir `data/ventes.csv`.
2. Dans l'aperçu, vérifier l'encodage (65001 : Unicode UTF-8) puis **Transformer les données** pour ouvrir l'éditeur Power Query.
3. Vérifier les types de colonnes :
   - `date_commande` en **Date**,
   - `ventes`, `cout`, `marge`, `remise` en **Nombre décimal**,
   - `quantite` en **Nombre entier**,
   - le reste en **Texte**.
4. **Fermer et appliquer**.

## 2. Créer une table de dates

Une table de dates dédiée permet les comparaisons dans le temps. Onglet **Modélisation** > **Nouvelle table** :

```DAX
Calendrier =
ADDCOLUMNS(
    CALENDAR(DATE(2023,1,1), DATE(2025,12,31)),
    "Annee", YEAR([Date]),
    "Mois", FORMAT([Date], "MMM"),
    "NumMois", MONTH([Date]),
    "Trimestre", "T" & FORMAT([Date], "Q"),
    "AnneeMois", FORMAT([Date], "YYYY-MM")
)
```

Sélectionner la table `Calendrier`, onglet **Outils de table** > **Marquer comme table de dates**, colonne `Date`.

Trier le mois correctement : sélectionner la colonne `Mois` > **Trier par colonne** > `NumMois`.

## 3. Relier les tables

Dans la vue **Modèle**, relier `ventes[date_commande]` à `Calendrier[Date]` (relation plusieurs-à-un, sens unique).

## 4. Créer les mesures

Créer une table vide pour ranger les mesures : **Entrer des données**, table nommée `Mesures` (laisser une colonne vide). Puis, pour chaque mesure, clic droit sur `Mesures` > **Nouvelle mesure** :

```DAX
CA = SUM(ventes[ventes])
Marge = SUM(ventes[marge])
Cout total = SUM(ventes[cout])
Taux de marge % = DIVIDE([Marge], [CA])
Quantite vendue = SUM(ventes[quantite])
Nombre de commandes = DISTINCTCOUNT(ventes[commande_id])
Panier moyen = DIVIDE([CA], [Nombre de commandes])
CA annee precedente = CALCULATE([CA], SAMEPERIODLASTYEAR(Calendrier[Date]))
Croissance CA % = DIVIDE([CA] - [CA annee precedente], [CA annee precedente])
```

Mettre en forme : sélectionner `CA`, `Marge`, `Cout total`, `Panier moyen` > format **Monétaire €**, zéro décimale. `Taux de marge %` et `Croissance CA %` > format **Pourcentage**, une décimale.

## 5. Page 1 : Vue d'ensemble

- **Quatre cartes** (visuel *Carte*) en haut : `CA`, `Marge`, `Taux de marge %`, `Nombre de commandes`.
- **Courbe** : visuel *Graphique en courbes*. Axe X = `Calendrier[AnneeMois]`, valeurs = `CA` et `CA annee precedente`. Titre : « Chiffre d'affaires par mois, comparé à l'année précédente ».
- **Histogramme** : *Histogramme empilé*. Axe = `categorie`, valeur = `CA`. Titre : « CA par catégorie ».
- **Barres** : *Graphique à barres groupées*. Axe = `region`, valeur = `CA`, trié par CA décroissant. Titre : « CA par région ».
- **Segments** (slicers) sur le côté : `Calendrier[Annee]`, `region`, `categorie`.

## 6. Page 2 : Détail produits

- **Tableau** : colonnes `produit`, `CA`, `Marge`, `Taux de marge %`, `Quantite vendue`, trié par `CA` décroissant. Ajouter une mise en forme conditionnelle (barre de données) sur `CA`.
- **Treemap** : groupe = `sous_categorie`, valeur = `Marge`. Titre : « Marge par sous-catégorie ».
- **Anneau** (*donut*) : légende = `segment`, valeur = `CA`. Titre : « Répartition du CA par segment client ».
- Reporter les mêmes segments (`Annee`, `region`) pour une navigation cohérente.

## 7. Mise en forme

- Appliquer un thème sobre (onglet **Affichage** > **Thèmes**), une couleur d'accent unique.
- Donner un titre clair à chaque page et à chaque visuel.
- Ajouter en haut un titre général : « Tableau de bord des ventes, 2023-2025 ».

## 8. Enregistrer et exporter

1. Enregistrer sous `dashboard-ventes.pbix` dans ce dossier.
2. **Fichier** > **Exporter** > **PDF**, ou faire deux ou trois captures d'écran des pages, à placer dans `captures/`.

Le dépôt contiendra alors : le jeu de données, le générateur, ce guide, le `.pbix` et les captures.
