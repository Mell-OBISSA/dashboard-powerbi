# Tableaux de bord Power BI

Deux tableaux de bord montés sous Power BI Desktop, chacun à partir d'un jeu de données construit pour l'occasion. Ils montrent la chaîne complète : préparer les données en Python, modéliser sous Power BI, écrire les mesures en DAX, puis construire des pages lisibles.

## Les deux tableaux de bord

- **[ventes/](ventes/)** : analyse commerciale sur trois ans (chiffre d'affaires, marge, évolution par rapport à l'année précédente, lecture par région, catégorie et segment de clientèle).
- **[apprentissage/](apprentissage/)** : suivi de contrats d'apprentissage (taux de rupture, féminisation, âge, prise en charge), avec le bon calcul du taux de rupture sur les totaux. Ce tableau vient de mon domaine de travail.

Chaque dossier contient son générateur de données, son jeu de données, un guide de construction pas à pas, et accueille le fichier `.pbix` et les captures une fois le tableau monté.

## Données

Les deux jeux de données sont synthétiques (générés par script, graine fixée pour la reproductibilité). Aucune donnée réelle d'entreprise ni d'organisme de formation.

## Stack technique

Power BI Desktop, DAX, Python (pandas, NumPy).
