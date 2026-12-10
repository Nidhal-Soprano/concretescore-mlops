# ConcreteScore - MLOps

## Objectif
Predire la resistance du beton a la compression en MPa.

## Dataset
Source : UCI Machine Learning Repository
https://archive.ics.uci.edu/dataset/165/concrete

- 1030 observations
- 9 colonnes
- 8 variables explicatives
- Cible : resistance a la compression en MPa
- Probleme : regression supervisee
- Aucune valeur manquante

## Methodologie
- Exploration et preparation des donnees
- Modularisation du code Machine Learning
- Versionnement Git et DVC
- Pipeline reproductible
- Conteneurisation Docker
- Suivi des experiences MLflow
- Tests automatiques pytest
- Model Registry et DagsHub

## Installation
python -m pip install -r requirements.txt

## Donnees brutes
Telecharger le dataset officiel UCI et extraire Concrete_Data.xls dans data/raw/.

## Exploration
Notebook : notebooks/01_exploration.ipynb

## Pipeline Machine Learning

Executer les commandes suivantes depuis la racine du projet :

    python src/data_process.py
    python src/split.py
    python src/train.py
    python src/eval.py

## Preparation des donnees

- Observations initiales : 1030
- Doublons supprimes : 25
- Observations conservees : 1005
- Train : 804 observations
- Test : 201 observations
- Seed : 42

## Modele baseline

LinearRegression avec 8 variables explicatives.

| Metrique | Train | Test |
|---|---:|---:|
| RMSE | 10.26217805950752 | 10.265439269129672 |
| MAE | 8.156361267356845 | 8.123986657141181 |
| R2 | 0.5941430545573256 | 0.6323798805471557 |

## Reproductibilite

Deux executions locales successives ont produit des fichiers metrics.json identiques.
La reproductibilite sur une autre machine reste a valider avec DVC.

## Etat du projet

Initialisation, exploration et modularisation Machine Learning terminees.
Prochaine etape : DVC, stockage distant et Docker.
