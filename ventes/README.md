# Tableau de bord des ventes (Power BI)

Tableau de bord d'analyse commerciale monté sous Power BI Desktop, à partir d'un historique de ventes sur trois ans. L'objectif : suivre le chiffre d'affaires, la marge et leur évolution, avec une lecture par région, catégorie et segment de clientèle.

## Les données

Jeu de données synthétique (généré par le script `src/generer_ventes.py`), pensé pour ressembler à un vrai historique de ventes d'une entreprise qui vend du matériel de bureau : saisonnalité en fin d'année, croissance d'une année sur l'autre, écarts entre régions et entre catégories de produits. Aucune donnée réelle d'entreprise.

4 200 lignes de commandes, du 1er janvier 2023 au 31 décembre 2025. Colonnes : identifiant de commande, date, région, segment de clientèle, catégorie, sous-catégorie, produit, quantité, remise, ventes, coût, marge.

Pour régénérer les données :

```bash
pip install pandas numpy
python src/generer_ventes.py
```

## Le tableau de bord

Deux pages :

- **Vue d'ensemble** : cartes de synthèse (chiffre d'affaires, marge, taux de marge, nombre de commandes), évolution mensuelle du CA comparée à l'année précédente, répartition par catégorie et par région.
- **Détail produits** : classement des produits par chiffre d'affaires, marge par sous-catégorie, répartition par segment de clientèle.

Les mesures sont écrites en DAX (CA, marge, taux de marge, CA de l'année précédente avec `SAMEPERIODLASTYEAR`, croissance, panier moyen).

## Comment c'est construit

Le fichier `GUIDE_POWERBI.md` détaille tout le montage pas à pas : import du CSV, table de dates, relations, mesures DAX et visuels. Le fichier Power BI (`.pbix`) et les captures d'écran du rendu sont ajoutés une fois le tableau monté.

## Contenu du dossier

- `src/generer_ventes.py` : le générateur de données.
- `data/ventes.csv` : le jeu de données.
- `GUIDE_POWERBI.md` : le guide de construction du tableau de bord.
- `dashboard-ventes.pbix` : le fichier Power BI (à ajouter).
- `captures/` : captures d'écran du rendu (à ajouter).

## Stack technique

Power BI Desktop, DAX, Python (pandas, NumPy) pour la préparation des données.
