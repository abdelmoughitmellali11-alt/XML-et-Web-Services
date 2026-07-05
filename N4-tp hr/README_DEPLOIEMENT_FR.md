# HR Analytics Dashboard — Projet complet

Ce dossier contient une version complète du dashboard RH basé sur le fichier `HR_dataset.csv`.

## Fichiers inclus

- `HR_dataset_cleaned.csv` : dataset nettoyé et prêt à utiliser dans Tableau Public ou Streamlit.
- `index.html` : dashboard HTML autonome, ouvrable directement dans un navigateur.
- `app.py` : application Streamlit interactive.
- `requirements.txt` : dépendances nécessaires pour Streamlit.
- `tableau_public_steps.md` : étapes détaillées pour refaire le dashboard dans Tableau Public.
- `summary_metrics.json` : principaux indicateurs calculés.

## Indicateurs principaux du dataset

- Total employés : 22,211
- Employés actifs : 19,987
- Employés terminés : 2,224
- Taux de turnover : 10.01%
- Âge moyen : 38.2
- Remote : 5,496 employés, soit 24.74%
- Incohérences statut texte / flag : 3,964

## Choix de nettoyage

Le champ `Employement Status` contient des incohérences par rapport au champ `Terminated`. Pour éviter de fausser le dashboard, le statut final `StatusClean` est calculé ainsi :

- `TerminatedFlag = 0` devient `Active`
- `TerminatedFlag = 1` devient `Terminated`

Le champ `DataStatusMismatch` permet de repérer les lignes où le statut texte original ne correspond pas au flag numérique.

## Lancer le dashboard HTML

Ouvrir simplement `index.html` avec Google Chrome, Edge ou Firefox.

## Lancer le dashboard Streamlit en local

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Déployer sur Streamlit Community Cloud

1. Créer un dépôt GitHub.
2. Mettre dans le dépôt : `app.py`, `HR_dataset_cleaned.csv`, `requirements.txt`.
3. Aller sur Streamlit Community Cloud.
4. Cliquer sur `Create app` / `Deploy an app`.
5. Choisir le dépôt GitHub.
6. Mettre `app.py` comme fichier principal.
7. Cliquer sur `Deploy`.
8. Copier le lien généré et l’envoyer au professeur.

## Publier avec Tableau Public

Voir le fichier `tableau_public_steps.md` pour les étapes complètes.
