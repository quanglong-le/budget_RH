# main.py
# Projet : Analyse de la Masse Salariale - Budget vs Réel
# Auteur  : LE Quang Long | Numéro étudiant : 2400145
# Université Paris-Panthéon-Assas | L3 | Mars 2026

import pandas as pd
from analyse import (
    charger_donnees,
    calculer_masse_salariale,
    budget_vs_reel_mensuel,
    kpi_cout_par_salarie,
    kpi_par_departement,
)

CHEMIN_DATA = "data.csv"

pd.set_option("display.float_format", "{:,.2f}".format)
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 120)


def separateur(titre: str) -> None:
    largeur = 70
    print("\n" + "=" * largeur)
    print(f"  {titre}")
    print("=" * largeur)


def afficher_budget_vs_reel(df_mensuel: pd.DataFrame) -> None:
    separateur("COMPARAISON BUDGET VS RÉEL — PAR MOIS")
    affichage = df_mensuel[
        ["mois", "nb_salaries", "masse_budget_total", "masse_reelle_total",
         "ecart_absolu", "ecart_pct"]
    ].copy()
    affichage["mois"] = affichage["mois"].dt.strftime("%Y-%m")
    affichage.columns = [
        "Mois", "Nb salariés", "Budget (€)", "Réel (€)", "Écart (€)", "Écart (%)"
    ]
    print(affichage.to_string(index=False))

    total_budget = df_mensuel["masse_budget_total"].sum()
    total_reel   = df_mensuel["masse_reelle_total"].sum()
    total_ecart  = total_reel - total_budget
    print(f"\n  >> Total budget   : {total_budget:>12,.2f} €")
    print(f"  >> Total réel     : {total_reel:>12,.2f} €")
    signe = "+" if total_ecart >= 0 else ""
    print(f"  >> Écart global   : {signe}{total_ecart:>11,.2f} € "
          f"({signe}{(total_ecart/total_budget)*100:.2f} %)")


def afficher_kpi(df_kpi: pd.DataFrame) -> None:
    separateur("KPI — COÛT PAR SALARIÉ & ÉVOLUTION MENSUELLE")
    affichage = df_kpi[
        ["mois", "nb_salaries", "cout_par_salarie",
         "evolution_masse_pct", "evolution_cout_sal_pct"]
    ].copy()
    affichage["mois"] = affichage["mois"].dt.strftime("%Y-%m")
    affichage.columns = [
        "Mois", "Nb salariés", "Coût/salarié (€)",
        "Évol. masse (%)", "Évol. coût/sal. (%)"
    ]
    print(affichage.to_string(index=False))


def afficher_departements(df_dept: pd.DataFrame) -> None:
    separateur("KPI PAR DÉPARTEMENT — DERNIER MOIS")
    affichage = df_dept[[
        "departement", "nb_salaries", "masse_reelle_total",
        "masse_budget_total", "cout_par_salarie", "ecart_pct"
    ]].copy()
    affichage.columns = [
        "Département", "Nb sal.", "Masse réelle (€)",
        "Masse budget (€)", "Coût/sal. (€)", "Écart (%)"
    ]
    print(affichage.to_string(index=False))


def afficher_alertes(df_mensuel: pd.DataFrame, df_dept: pd.DataFrame) -> None:
    separateur("ALERTES — DÉPASSEMENTS BUDGÉTAIRES (> +2 %)")
    mois_alerte = df_mensuel[df_mensuel["ecart_pct"] > 2.0]
    if mois_alerte.empty:
        print("  Aucun dépassement mensuel significatif détecté.")
    else:
        for _, row in mois_alerte.iterrows():
            print(f"  [!] {row['mois'].strftime('%Y-%m')} — "
                  f"dépassement de +{row['ecart_pct']:.2f} % "
                  f"({row['ecart_absolu']:+,.2f} €)")

    dept_alerte = df_dept[df_dept["ecart_pct"] > 2.0]
    if not dept_alerte.empty:
        print()
        for _, row in dept_alerte.iterrows():
            print(f"  [!] Département {row['departement']} — "
                  f"dépassement de +{row['ecart_pct']:.2f} %")


def main() -> None:
    print("\nChargement des données...")
    df_raw     = charger_donnees(CHEMIN_DATA)
    df         = calculer_masse_salariale(df_raw)
    df_mensuel = budget_vs_reel_mensuel(df)
    df_kpi     = kpi_cout_par_salarie(df_mensuel)
    df_dept    = kpi_par_departement(df)

    separateur("PROJET — ANALYSE DE LA MASSE SALARIALE")
    print("  Auteur  : LE Quang Long (2400145)")
    print("  Univ.   : Paris-Panthéon-Assas | L3 | Mars 2026")
    print(f"  Période : {df_mensuel['mois'].min().strftime('%Y-%m')} "
          f"→ {df_mensuel['mois'].max().strftime('%Y-%m')}")
    print(f"  Données : {len(df)} lignes | {df['employe_id'].nunique()} salariés distincts")

    afficher_budget_vs_reel(df_mensuel)
    afficher_kpi(df_kpi)
    afficher_departements(df_dept)
    afficher_alertes(df_mensuel, df_dept)

    print("\n" + "=" * 70)
    print("  Analyse terminée.")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()
