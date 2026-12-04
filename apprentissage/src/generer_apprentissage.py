"""
Generateur d'un jeu de donnees synthetique sur l'apprentissage, pour le
tableau de bord Power BI.
Projet personnel - Mell Florda OBISSA

Donnees entierement synthetiques (aucune donnee reelle d'un organisme de
formation). Elles reproduisent la forme d'un suivi de contrats d'apprentissage :
des contrats repartis par formation, niveau de diplome, region, OPCO et annee,
avec un statut (en cours, termine, rompu), un genre, un age et un montant de
prise en charge (NPEC). Graine fixee pour la reproductibilite.

Indicateurs vises : nombre de contrats, taux de rupture, taux de feminisation,
age moyen, prise en charge moyenne. Le taux de rupture se calcule toujours sur
les totaux (somme des ruptures / somme des contrats), jamais en moyenne de taux.
"""

import numpy as np
import pandas as pd

rng = np.random.default_rng(2026)

# niveau de diplome : libelle -> (poids, taux de rupture de base, npec moyen)
NIVEAUX = {
    "Niveau 3 (CAP)": (0.12, 0.26, 7200),
    "Niveau 4 (Bac)": (0.18, 0.22, 7000),
    "Niveau 5 (BTS, BUT 1-2)": (0.28, 0.17, 7800),
    "Niveau 6 (Licence, BUT 3)": (0.24, 0.12, 8200),
    "Niveau 7 (Master, ingenieur)": (0.18, 0.08, 9000),
}
FORMATIONS = {
    "Niveau 3 (CAP)": ["CAP Cuisine", "CAP Vente"],
    "Niveau 4 (Bac)": ["Bac pro Commerce", "Bac pro Systemes numeriques"],
    "Niveau 5 (BTS, BUT 1-2)": ["BTS SIO", "BTS Comptabilite", "BUT Sciences des donnees"],
    "Niveau 6 (Licence, BUT 3)": ["BUT Informatique", "Licence pro Data", "BUT Sciences des donnees"],
    "Niveau 7 (Master, ingenieur)": ["Master Data", "Cycle ingenieur informatique", "Master Management"],
}
REGIONS = {
    "Auvergne-Rhone-Alpes": 1.3, "Ile-de-France": 1.6, "Occitanie": 1.0,
    "Nouvelle-Aquitaine": 1.05, "Grand Est": 0.95, "Hauts-de-France": 0.9,
}
OPCO = ["OPCO 2i", "Atlas", "Akto", "OPCO EP", "Constructys"]
# part de femmes selon la formation (feminisation tres variable selon le domaine)
FEMINISATION = {
    "CAP Cuisine": 0.35, "CAP Vente": 0.62, "Bac pro Commerce": 0.58,
    "Bac pro Systemes numeriques": 0.12, "BTS SIO": 0.18, "BTS Comptabilite": 0.64,
    "BUT Sciences des donnees": 0.30, "BUT Informatique": 0.16, "Licence pro Data": 0.28,
    "Master Data": 0.32, "Cycle ingenieur informatique": 0.22, "Master Management": 0.55,
}


def generer(n=5000):
    niveaux = list(NIVEAUX)
    poids_niv = np.array([NIVEAUX[x][0] for x in niveaux])
    poids_niv = poids_niv / poids_niv.sum()
    lignes = []
    for _ in range(n):
        annee = int(rng.choice([2022, 2023, 2024, 2025], p=[0.20, 0.26, 0.28, 0.26]))
        niveau = rng.choice(niveaux, p=poids_niv)
        _, tx_base, npec_moy = NIVEAUX[niveau]
        formation = rng.choice(FORMATIONS[niveau])
        region = rng.choice(list(REGIONS))
        opco = rng.choice(OPCO)

        # genre selon la feminisation de la formation
        part_f = FEMINISATION[formation]
        genre = "Femme" if rng.random() < part_f else "Homme"

        # age : plus eleve aux niveaux superieurs
        base_age = {"Niveau 3 (CAP)": 18, "Niveau 4 (Bac)": 19,
                    "Niveau 5 (BTS, BUT 1-2)": 20, "Niveau 6 (Licence, BUT 3)": 21,
                    "Niveau 7 (Master, ingenieur)": 23}[niveau]
        age = int(np.clip(rng.normal(base_age, 2.5), 16, 35))

        rqth = rng.random() < 0.035  # part de contrats avec reconnaissance RQTH

        # statut : rupture plus frequente quand le niveau est bas et chez les plus jeunes
        tx_rupture = tx_base * (1.2 if age < 19 else 1.0)
        if rng.random() < tx_rupture:
            statut = "Rompu"
        else:
            statut = "Termine" if annee <= 2023 else "En cours"

        npec = round(float(np.clip(rng.normal(npec_moy, 600), 4000, 11000)), 0)

        lignes.append({
            "annee": annee, "niveau": niveau, "formation": formation,
            "region": region, "opco": opco, "genre": genre, "age": age,
            "rqth": "Oui" if rqth else "Non", "statut": statut,
            "rompu": 1 if statut == "Rompu" else 0, "npec": npec,
        })
    df = pd.DataFrame(lignes)
    df.insert(0, "contrat_id", "APP-" + (100000 + df.index).astype(str))
    return df


if __name__ == "__main__":
    df = generer()
    df.to_csv("apprentissage.csv", index=False, encoding="utf-8")
    n = len(df)
    print(f"{n} contrats ecrits dans apprentissage.csv")
    print(f"Periode : {df.annee.min()} -> {df.annee.max()}")
    tx = df.rompu.sum() / n
    print(f"Taux de rupture global : {tx:.1%} (somme ruptures / somme contrats)")
    print(f"Taux de feminisation : {(df.genre == 'Femme').mean():.1%}")
    print(f"Part RQTH : {(df.rqth == 'Oui').mean():.1%}")
    print(f"Age moyen : {df.age.mean():.1f} ans | NPEC moyen : {df.npec.mean():,.0f} euros")
    print(df.head(4).to_string(index=False))
