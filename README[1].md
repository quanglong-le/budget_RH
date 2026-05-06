# Analyse de la Masse Salariale — Budget vs Réel

**Auteur :** LE Quang Long  
**Numéro étudiant :** 2400145  
**Université :** Paris-Panthéon-Assas  
**Niveau :** Licence 3  
**Date :** Mars 2026  

---

## Présentation du projet

Ce projet propose un outil d'analyse de la **masse salariale** combinant les dimensions **Finance** et **Ressources Humaines**. Il permet de :

- Calculer la masse salariale réelle (salaire brut + charges patronales)
- Comparer les réalisations au budget prévisionnel
- Produire des **indicateurs de performance RH** liés aux coûts

---

## Structure des fichiers

```
projet_masse_salariale/
├── main.py            # Point d'entrée — lance l'analyse complète
├── analyse.py         # Fonctions de calcul (masse salariale, KPI, écarts)
├── data.csv           # Données salariés (mois, département, salaire, budget)
├── requirements.txt   # Dépendances Python
└── README.md          # Documentation
```

---

## Fonctionnalités

### 1. Calcul de la masse salariale

```
Masse salariale réelle  = Salaire brut × (1 + taux de charges)
Masse salariale budget  = Budget prévu × (1 + taux de charges)
```

Le taux de charges patronales retenu est de **45 %** (hypothèse standard France).

### 2. Comparaison Budget vs Réel

Agrégation mensuelle avec calcul de l'écart absolu (€) et relatif (%) entre la masse budgétée et la masse réelle.

### 3. KPI — Coût par salarié & Évolution

| Indicateur | Définition |
|---|---|
| Coût par salarié | Masse salariale réelle / Nombre de salariés |
| Évolution masse (%) | Variation mensuelle de la masse salariale totale |
| Évolution coût/sal. (%) | Variation mensuelle du coût moyen par salarié |

### 4. Analyse par département

Ventilation des coûts et des écarts budgétaires par département pour le dernier mois disponible.

### 5. Alertes automatiques

Signalement automatique de tout dépassement budgétaire supérieur à **+2 %**, par mois et par département.

---

## Installation et exécution

### Prérequis

- Python 3.9 ou supérieur
- pip

### Installation des dépendances

```bash
pip install -r requirements.txt
```

### Lancement

```bash
python main.py
```

---

## Format des données (`data.csv`)

| Colonne | Type | Description |
|---|---|---|
| `mois` | YYYY-MM | Période de paie |
| `employe_id` | str | Identifiant unique du salarié |
| `nom` | str | Nom du salarié |
| `departement` | str | Département RH |
| `salaire_brut` | float | Salaire brut mensuel (€) |
| `taux_charges` | float | Taux de charges patronales (ex : 0.45) |
| `budget_prevu` | float | Salaire brut budgété (€) |

---

## Exemple de résultat

```
======================================================================
  COMPARAISON BUDGET VS RÉEL — PAR MOIS
======================================================================
     Mois  Nb salariés   Budget (€)      Réel (€)   Écart (€)  Écart (%)
  2025-01            6   31,755.00    31,175.00     -580.00      -1.83
  2025-02            6   31,755.00    31,667.50      -87.50      -0.28
  2025-03            7   37,380.00    37,845.00      465.00      +1.24
```

---

## Compétences mobilisées

- Contrôle de gestion sociale (masse salariale, écarts budgétaires)
- Construction d'indicateurs de performance RH liés aux coûts
- Traitement et analyse de données avec **pandas**
- Structuration d'un projet Python modulaire

---

## Limites et pistes d'amélioration

- Intégration d'un export Excel (`.xlsx`) ou d'un tableau de bord graphique
- Prise en compte des primes, heures supplémentaires et éléments variables
- Extension à un modèle de prévision de la masse salariale (N+1)
