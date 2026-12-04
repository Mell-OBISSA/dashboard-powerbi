"""
Generateur d'un jeu de donnees de ventes realiste pour le tableau de bord Power BI.
Projet personnel - Mell Florda OBISSA

Les donnees sont synthetiques (aucune donnee reelle d'entreprise), mais construites
pour ressembler a un vrai historique de ventes : saisonnalite, croissance annuelle,
differences entre regions, categories et segments de clientele. Graine fixee pour la
reproductibilite.
"""

import numpy as np
import pandas as pd

rng = np.random.default_rng(2026)

REGIONS = {
    "Auvergne-Rhone-Alpes": 1.25, "Ile-de-France": 1.6, "Occitanie": 1.0,
    "Nouvelle-Aquitaine": 1.05, "Grand Est": 0.95, "Hauts-de-France": 0.9,
    "Provence-Alpes-Cote d'Azur": 1.1, "Bretagne": 0.85,
}
CATALOGUE = {
    "Informatique": {
        "Ordinateurs": [("Ordinateur portable", 850), ("Ordinateur fixe", 700)],
        "Peripheriques": [("Ecran 27 pouces", 220), ("Clavier mecanique", 90), ("Souris", 35)],
        "Reseau": [("Routeur Wi-Fi", 120), ("Switch 8 ports", 160)],
    },
    "Mobilier": {
        "Bureaux": [("Bureau reglable", 380), ("Bureau simple", 190)],
        "Sieges": [("Fauteuil ergonomique", 300), ("Chaise visiteur", 80)],
        "Rangement": [("Armoire metallique", 240), ("Caisson a tiroirs", 110)],
    },
    "Fournitures": {
        "Papeterie": [("Ramette papier", 6), ("Cahier", 3), ("Stylos (lot)", 9)],
        "Consommables": [("Cartouche encre", 28), ("Toner laser", 75)],
        "Petit materiel": [("Agrafeuse", 12), ("Calculatrice", 18)],
    },
}
SEGMENTS = {"Entreprise": 1.3, "Administration": 1.1, "Particulier": 0.8}


def generer(n=4200):
    lignes = []
    cats = list(CATALOGUE)
    for _ in range(n):
        # date sur 3 ans avec croissance annuelle et pic en fin d'annee
        annee = rng.choice([2023, 2024, 2025], p=[0.28, 0.34, 0.38])
        mois = rng.choice(range(1, 13), p=_poids_mois())
        jour = int(rng.integers(1, 28))
        region = rng.choice(list(REGIONS))
        segment = rng.choice(list(SEGMENTS))
        cat = rng.choice(cats, p=[0.42, 0.30, 0.28])
        sous = rng.choice(list(CATALOGUE[cat]))
        produit, prix = CATALOGUE[cat][sous][rng.integers(0, len(CATALOGUE[cat][sous]))]

        qte = int(max(1, rng.poisson(3 if prix < 100 else 1) + 1))
        remise = float(rng.choice([0, 0, 0, 0.05, 0.1, 0.15], p=[.45, .2, .1, .1, .1, .05]))
        pu = prix * (1 + rng.normal(0, 0.04))
        ventes = qte * pu * (1 - remise) * REGIONS[region] ** 0 * SEGMENTS[segment] ** 0
        marge_pct = {"Informatique": 0.22, "Mobilier": 0.35, "Fournitures": 0.45}[cat]
        cout = ventes * (1 - marge_pct) * (1 + rng.normal(0, 0.05))

        lignes.append({
            "date_commande": f"{annee}-{mois:02d}-{jour:02d}",
            "region": region, "segment": segment, "categorie": cat,
            "sous_categorie": sous, "produit": produit,
            "quantite": qte, "remise": round(remise, 2),
            "ventes": round(ventes, 2), "cout": round(max(0, cout), 2),
        })
    df = pd.DataFrame(lignes)
    df["marge"] = (df["ventes"] - df["cout"]).round(2)
    # identifiant de commande (quelques lignes partagent une commande)
    df = df.sort_values("date_commande").reset_index(drop=True)
    df["commande_id"] = "CMD-" + (10000 + df.index // 2).astype(str)
    return df[["commande_id", "date_commande", "region", "segment", "categorie",
               "sous_categorie", "produit", "quantite", "remise", "ventes", "cout", "marge"]]


def _poids_mois():
    base = np.array([0.7, 0.7, 0.9, 0.95, 1.0, 1.0, 0.8, 0.75, 1.1, 1.15, 1.3, 1.4])
    return base / base.sum()


if __name__ == "__main__":
    df = generer()
    df.to_csv("ventes.csv", index=False, encoding="utf-8")
    print(f"{len(df)} lignes ecrites dans ventes.csv")
    print(f"Periode : {df.date_commande.min()} -> {df.date_commande.max()}")
    print(f"CA total : {df.ventes.sum():,.0f} euros | Marge totale : {df.marge.sum():,.0f} euros")
    print(df.head(4).to_string(index=False))
