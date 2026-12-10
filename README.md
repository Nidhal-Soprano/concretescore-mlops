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

## Etat du projet
Initialisation et exploration des donnees terminees.
Les metriques du modele seront ajoutees apres entrainement et evaluation.
