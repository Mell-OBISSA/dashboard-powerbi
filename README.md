# Tableaux de bord Power BI

Deux tableaux de bord construits sous Power BI Desktop à partir de jeux de données synthétiques, avec une version web équivalente pour chaque. Ce dépôt documente ce qui a été fait et comment : préparation des données, modèle, mesures DAX, visuels, thème.

Le rapport PDF `rapport/Rapport_Dashboards_PowerBI_OBISSA.pdf` explique tout le projet en détail, avec des captures : d'où viennent les données, la préparation dans Power Query, le modèle, les mesures DAX et la mise en page.

## Contenu du dépôt

```
dashboard-powerbi/
├── theme-dashboards-mell.json      thème de couleurs commun aux deux dashboards
├── ventes/
│   ├── ventes.pbix                 le tableau de bord Power BI
│   ├── dashboard-ventes.html       la version web (même rendu, ouvrable au navigateur)
│   ├── data/ventes.csv             les données (4200 lignes)
│   ├── src/generer_ventes.py       le script qui génère les données
│   └── GUIDE_POWERBI.md            le guide de construction pas à pas
├── apprentissage/
│   ├── apprentissage.pbix
│   ├── dashboard-apprentissage.html
│   ├── data/apprentissage.csv      5000 contrats
│   ├── src/generer_apprentissage.py
│   └── GUIDE_POWERBI.md
└── rapport/
    ├── Rapport_Dashboards_PowerBI_OBISSA.pdf   le rapport complet
    └── Rapport_Dashboards_PowerBI_OBISSA.tex   sa source LaTeX (avec images/ et logos/)
```

## Stack

Power BI Desktop, DAX, Power Query (M), Python (pandas) pour la génération des données, HTML et Chart.js pour les versions web. Données synthétiques, graine fixée pour la reproductibilité. Aucune donnée réelle d'entreprise ou d'organisme.

## Tableau de bord Ventes

Analyse commerciale sur trois ans (2023 à 2025) : chiffre d'affaires, marge, répartition par catégorie, produit et région.

### Données

`ventes.csv`, 4200 lignes, colonnes : commande_id, date_commande, region, segment, categorie, sous_categorie, produit, quantite, remise, ventes, cout, marge.

### Correctif Power Query (type des montants)

Les colonnes de montants (ventes, cout, marge, remise) utilisent le point comme séparateur décimal. En français, Power BI attend la virgule, donc elles sont importées en texte et les sommes échouent. Correction dans l'étape "Type modifié" en forçant le type nombre avec les paramètres régionaux anglais (troisième argument de la fonction) :

```m
= Table.TransformColumnTypes(
    #"En-têtes promus",
    {
        {"commande_id", type text}, {"date_commande", type date},
        {"region", type text}, {"segment", type text},
        {"categorie", type text}, {"sous_categorie", type text},
        {"produit", type text}, {"quantite", Int64.Type},
        {"remise", type number}, {"ventes", type number},
        {"cout", type number}, {"marge", type number}
    },
    "en-US"
)
```

### Colonnes calculées (DAX)

```DAX
Annee = YEAR(ventes[date_commande])
```
```DAX
MoisNum = MONTH(ventes[date_commande])
```
```DAX
Mois = FORMAT(ventes[date_commande], "MMMM")
```

La colonne `Mois` est triée par `MoisNum` (Trier par colonne) pour que les mois s'affichent dans l'ordre du calendrier.

### Mesures (DAX)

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

`Taux de marge` est formaté en pourcentage.

### Visuels

- Trois cartes : CA Total, Marge Totale, Taux de marge.
- Courbe : CA Total par mois.
- Anneau : répartition du CA par catégorie.
- Barres horizontales : CA Total et Marge Totale par produit.
- Tableau : détail par produit (produit, categorie, CA Total, Cout Total, Marge Totale, Taux de marge) avec ligne de total.
- Filtres : Annee, region, categorie, segment.

## Tableau de bord Apprentissage

Suivi de contrats d'apprentissage sur quatre ans (2022 à 2025) : rupture, féminisation, âge, prise en charge. Ce tableau vient du domaine de travail (FormaSup).

### Données

`apprentissage.csv`, 5000 contrats, colonnes : contrat_id, annee, niveau, formation, region, opco, genre, age, rqth, statut, rompu, npec. La colonne `rompu` vaut 1 si le contrat a été rompu, 0 sinon.

### Mesures (DAX)

Le point important du métier : le taux de rupture se calcule sur les totaux (somme des ruptures divisée par le nombre de contrats), jamais en moyenne de taux. La formule ci-dessous le fait correctement, et la ligne de total du tableau reste donc juste.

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

`Taux de rupture` et `Feminisation` sont formatés en pourcentage.

### Visuels

- Quatre cartes : Nb contrats, Taux de rupture, Féminisation, Âge moyen.
- Barres : contrats par année.
- Anneau : répartition par niveau.
- Barres horizontales : taux de rupture par OPCO.
- Tableau : détail par niveau (niveau, Nb contrats, Taux de rupture, Féminisation, Âge moyen) avec ligne de total.
- Filtres : annee, region, opco, genre.

## Thème

`theme-dashboards-mell.json` définit la palette (violet, teal, ambre, rose), les polices et le style des cartes (fond blanc, coins arrondis, ombre légère). Il s'applique via Conception, Importer un thème.

## Versions web

Chaque dossier contient une version web (`dashboard-*.html`) autonome : une page ouvrable directement dans le navigateur, avec les mêmes indicateurs et des filtres interactifs. Pratique pour montrer le rendu sans ouvrir Power BI, ou pour partager un lien.

## Ouvrir

Ouvrir un `.pbix` avec Power BI Desktop (gratuit). Les données sont déjà intégrées au fichier ; pour repartir des sources, relancer le script Python du dossier `src/`, qui réécrit le `.csv` correspondant.
