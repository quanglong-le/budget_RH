# analyse.py
# Projet : Analyse de la Masse Salariale - Budget vs Réel
# Auteur  : LE Quang Long | Numéro étudiant : 2400145
# Université Paris-Panthéon-Assas | L3 | Mars 2026

import pandas as pd


def charger_donnees(chemin: str) -> pd.DataFrame:
    """Charge et prépare le fichier de données."""
    df = pd.read_csv(chemin)
    df["mois"] = pd.to_datetime(df["mois"])
    return df


# ─────────────────────────────────────────────
# 1. CALCUL DE LA MASSE SALARIALE
# ─────────────────────────────────────────────

def calculer_masse_salariale(df: pd.DataFrame) -> pd.DataFrame:
    """
    Masse salariale réelle = salaire brut × (1 + taux de charges patronales).
    Masse salariale budgétée = budget prévu × (1 + taux de charges patronales).
    """
    df = df.copy()
    df["masse_salariale_reelle"]  = df["salaire_brut"]  * (1 + df["taux_charges"])
    df["masse_salariale_budget"]  = df["budget_prevu"]  * (1 + df["taux_charges"])
    df["ecart_absolu"]            = df["masse_salariale_reelle"] - df["masse_salariale_budget"]
    df["ecart_pct"]               = (df["ecart_absolu"] / df["masse_salariale_budget"]) * 100
    return df


# ─────────────────────────────────────────────
# 2. COMPARAISON BUDGET VS RÉEL (par mois)
# ─────────────────────────────────────────────

def budget_vs_reel_mensuel(df: pd.DataFrame) -> pd.DataFrame:
    """Agrège la masse salariale par mois et calcule l'écart budget/réel."""
    mensuel = (
        df.groupby("mois")
        .agg(
            nb_salaries          = ("employe_id", "nunique"),
            masse_reelle_total   = ("masse_salariale_reelle", "sum"),
            masse_budget_total   = ("masse_salariale_budget", "sum"),
        )
        .reset_index()
    )
    mensuel["ecart_absolu"] = mensuel["masse_reelle_total"] - mensuel["masse_budget_total"]
    mensuel["ecart_pct"]    = (mensuel["ecart_absolu"] / mensuel["masse_budget_total"]) * 100
    return mensuel


# ─────────────────────────────────────────────
# 3. KPI : COÛT PAR SALARIÉ & ÉVOLUTION
# ─────────────────────────────────────────────

def kpi_cout_par_salarie(df_mensuel: pd.DataFrame) -> pd.DataFrame:
    """
    Calcule le coût moyen par salarié et l'évolution mensuelle (en %).
    KPI central en contrôle de gestion sociale.
    """
    kpi = df_mensuel.copy()
    kpi["cout_par_salarie"] = kpi["masse_reelle_total"] / kpi["nb_salaries"]

    # Évolution mois sur mois
    kpi["evolution_masse_pct"]   = kpi["masse_reelle_total"].pct_change()  * 100
    kpi["evolution_cout_sal_pct"] = kpi["cout_par_salarie"].pct_change() * 100
    return kpi


def kpi_par_departement(df: pd.DataFrame) -> pd.DataFrame:
    """Coût total et coût moyen par salarié, ventilés par département (dernier mois)."""
    dernier_mois = df["mois"].max()
    df_last = df[df["mois"] == dernier_mois]

    dept = (
        df_last.groupby("departement")
        .agg(
            nb_salaries        = ("employe_id", "nunique"),
            masse_reelle_total = ("masse_salariale_reelle", "sum"),
            masse_budget_total = ("masse_salariale_budget", "sum"),
        )
        .reset_index()
    )
    dept["cout_par_salarie"] = dept["masse_reelle_total"] / dept["nb_salaries"]
    dept["ecart_pct"]        = ((dept["masse_reelle_total"] - dept["masse_budget_total"])
                                 / dept["masse_budget_total"]) * 100
    return dept
