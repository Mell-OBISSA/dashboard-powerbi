# Guide de construction du tableau de bord Power BI (apprentissage)

Ce guide documente, étape par étape, le montage du tableau de bord sous Power BI Desktop à partir du fichier `data/apprentissage.csv`. Il suit des indicateurs du suivi de contrats d'apprentissage : volume, taux de rupture, féminisation, âge, prise en charge.

## 1. Importer les données

1. Power BI Desktop, onglet **Accueil** > **Obtenir les données** > **Texte/CSV**, choisir `data/apprentissage.csv`.
2. Vérifier l'encodage (65001 : Unicode UTF-8), puis **Transformer les données**.
3. Vérifier les types :
   - `annee`, `age` en **Nombre entier**,
   - `rompu` en **Nombre entier** (0 ou 1),
   - `npec` en **Nombre décimal**,
   - le reste en **Texte**.
4. **Fermer et appliquer**.

## 2. Créer les mesures

Le point important de ce tableau : **le taux de rupture se calcule sur les totaux**, somme des ruptures divisée par somme des contrats, jamais en moyenne de taux par ligne. La mesure DAX ci-dessous le garantit, quel que soit le niveau de filtre.

Créer une table `Mesures` (**Entrer des données**, laisser une colonne vide), puis pour chaque mesure, clic droit > **Nouvelle mesure** :

```DAX
Nombre de contrats = COUNTROWS(apprentissage)
Contrats rompus = SUM(apprentissage[rompu])
Taux de rupture % = DIVIDE([Contrats rompus], [Nombre de contrats])

Contrats femmes = CALCULATE([Nombre de contrats], apprentissage[genre] = "Femme")
Taux de feminisation % = DIVIDE([Contrats femmes], [Nombre de contrats])

Contrats RQTH = CALCULATE([Nombre de contrats], apprentissage[rqth] = "Oui")
Part RQTH % = DIVIDE([Contrats RQTH], [Nombre de contrats])

Age moyen = AVERAGE(apprentissage[age])
NPEC moyen = AVERAGE(apprentissage[npec])
```

Mise en forme : les mesures en `%` en **Pourcentage** (une décimale) ; `NPEC moyen` en **Monétaire €** (zéro décimale) ; `Age moyen` en nombre à une décimale.

## 3. Page 1 : Vue d'ensemble

- **Cartes** : `Nombre de contrats`, `Taux de rupture %`, `Taux de feminisation %`, `Age moyen`.
- **Histogramme** : axe = `annee`, valeur = `Nombre de contrats`. Titre : « Contrats par année ».
- **Barres** : axe = `niveau`, valeur = `Taux de rupture %`, trié par taux décroissant. Titre : « Taux de rupture par niveau de diplôme ».
- **Barres empilées** : axe = `niveau`, valeur = `Nombre de contrats`, légende = `genre`. Titre : « Répartition par niveau et par genre ».
- **Segments** : `annee`, `region`, `opco`.

## 4. Page 2 : Rupture et profils

- **Barres** : axe = `region`, valeur = `Taux de rupture %`. Titre : « Taux de rupture par région ».
- **Nuage de points** ou **histogramme** sur l'âge : axe = `age`, valeur = `Nombre de contrats`, pour voir la distribution des âges. Ajouter `Taux de rupture %` en info-bulle.
- **Tableau** : `formation`, `Nombre de contrats`, `Taux de rupture %`, `Taux de feminisation %`, `NPEC moyen`, trié par nombre de contrats décroissant.
- **Carte** : `Part RQTH %`, pour garder l'indicateur visible.

## 5. Vérifier le calcul du taux de rupture

Point de contrôle important : sélectionner un niveau de diplôme dans un segment, et vérifier que le taux affiché correspond bien à (contrats rompus de ce niveau) / (contrats de ce niveau). Comme la mesure utilise `DIVIDE` sur deux totaux recalculés dans le contexte du filtre, le résultat reste juste à tous les niveaux d'agrégation. Une erreur fréquente serait de créer une colonne « taux » par ligne puis d'en faire la moyenne : cela donnerait un chiffre faux dès qu'on agrège.

## 6. Mise en forme et export

- Thème sobre, une couleur d'accent, un titre par page et par visuel.
- Titre général : « Suivi des contrats d'apprentissage, 2022-2025 ».
- Enregistrer sous `dashboard-apprentissage.pbix` dans ce dossier, puis exporter en PDF ou faire deux ou trois captures dans `captures/`.
