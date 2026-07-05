# Étapes A à Z — Réaliser le dashboard HR dans Tableau Public

## 1. Préparer les fichiers

Utilise le fichier `HR_dataset_cleaned.csv` inclus dans ce projet. Il est préférable au fichier original parce que les colonnes sont renommées proprement et les champs calculés sont déjà prêts : `StatusClean`, `HireYear`, `TermYear`, `AgeGroup`, `TenureYears`, `DataStatusMismatch`.

## 2. Ouvrir Tableau Public

1. Installer Tableau Public.
2. Ouvrir Tableau Public.
3. Cliquer sur `Text file` / `Fichier texte`.
4. Sélectionner `HR_dataset_cleaned.csv`.
5. Vérifier les types de données :
   - `EmployeeID` : texte
   - `Age` : nombre entier
   - `TerminatedFlag` : nombre entier
   - `HireDate` : date
   - `TermDate` : date
   - `HireYear` : nombre entier
   - `TermYear` : nombre entier
   - `TenureYears` : nombre décimal

## 3. Créer les champs calculés dans Tableau

Créer un champ calculé : `Employees`

```tableau
COUNTD([EmployeeID])
```

Créer un champ calculé : `Active Employees`

```tableau
SUM(IF [TerminatedFlag] = 0 THEN 1 ELSE 0 END)
```

Créer un champ calculé : `Terminated Employees`

```tableau
SUM(IF [TerminatedFlag] = 1 THEN 1 ELSE 0 END)
```

Créer un champ calculé : `Turnover Rate`

```tableau
[Terminated Employees] / [Employees]
```

Créer un champ calculé : `Remote Employees`

```tableau
SUM(IF [WorkLocation] = "Remote" THEN 1 ELSE 0 END)
```

Créer un champ calculé : `Remote Rate`

```tableau
[Remote Employees] / [Employees]
```

Créer un champ calculé : `Average Age`

```tableau
AVG([Age])
```

Créer un champ calculé : `Data Mismatch Count`

```tableau
SUM(IF [DataStatusMismatch] = "Yes" THEN 1 ELSE 0 END)
```

## 4. Créer les feuilles Tableau

### Feuille 1 — KPI Total Employees

1. Ouvrir une nouvelle worksheet.
2. Glisser `Employees` dans `Text`.
3. Renommer la feuille : `KPI Total Employees`.
4. Agrandir la police et mettre un format nombre sans décimales.

### Feuille 2 — KPI Active Employees

1. Nouvelle worksheet.
2. Glisser `Active Employees` dans `Text`.
3. Renommer : `KPI Active`.

### Feuille 3 — KPI Terminated Employees

1. Nouvelle worksheet.
2. Glisser `Terminated Employees` dans `Text`.
3. Renommer : `KPI Terminated`.

### Feuille 4 — KPI Turnover Rate

1. Nouvelle worksheet.
2. Glisser `Turnover Rate` dans `Text`.
3. Formater en pourcentage.
4. Renommer : `KPI Turnover Rate`.

### Feuille 5 — KPI Average Age

1. Nouvelle worksheet.
2. Glisser `Average Age` dans `Text`.
3. Garder une seule décimale.
4. Renommer : `KPI Average Age`.

### Feuille 6 — Employees by Department

1. Glisser `Department` dans Rows.
2. Glisser `Employees` dans Columns.
3. Choisir le graphique en barres.
4. Trier du plus grand au plus petit.
5. Afficher les labels.
6. Renommer : `Employees by Department`.

### Feuille 7 — Gender Distribution

1. Glisser `Gender` dans Color.
2. Glisser `Employees` dans Angle.
3. Choisir Pie Chart.
4. Mettre `Gender` et `Employees` dans Label.
5. Renommer : `Gender Distribution`.

### Feuille 8 — HQ vs Remote

1. Glisser `WorkLocation` dans Color.
2. Glisser `Employees` dans Angle.
3. Choisir Pie Chart ou Donut Chart.
4. Renommer : `HQ vs Remote`.

### Feuille 9 — Hiring Trend

1. Glisser `HireYear` dans Columns.
2. Glisser `Employees` dans Rows.
3. Choisir Line Chart.
4. Renommer : `Hiring Trend`.

### Feuille 10 — Termination Trend

1. Filtrer `TerminatedFlag = 1`.
2. Glisser `TermYear` dans Columns.
3. Glisser `Terminated Employees` dans Rows.
4. Choisir Line Chart.
5. Renommer : `Termination Trend`.

### Feuille 11 — Age Group Distribution

1. Glisser `AgeGroup` dans Columns.
2. Glisser `Employees` dans Rows.
3. Choisir Bar Chart.
4. Renommer : `Age Group Distribution`.

### Feuille 12 — Employees by State / City

Option simple :
1. Glisser `State` dans Rows.
2. Glisser `Employees` dans Columns.
3. Trier décroissant.

Option carte :
1. Clic droit sur `State` > Geographic Role > State/Province.
2. Double-cliquer sur `State`.
3. Glisser `Employees` dans Size ou Color.
4. Renommer : `Employees by State`.

### Feuille 13 — Top Job Titles

1. Glisser `JobTitle` dans Rows.
2. Glisser `Employees` dans Columns.
3. Trier décroissant.
4. Garder les 10 ou 15 premiers.
5. Renommer : `Top Job Titles`.

### Feuille 14 — Data Quality

1. Glisser `DataStatusMismatch` dans Rows.
2. Glisser `Employees` dans Columns.
3. Renommer : `Data Quality`.

## 5. Construire le Dashboard final

1. Cliquer sur `New Dashboard`.
2. Taille recommandée : `Automatic` ou `1366 x 768`.
3. Titre : `HR Analytics Dashboard`.
4. En haut, placer les KPI : Total Employees, Active, Terminated, Turnover Rate, Average Age, Remote Rate.
5. Au centre, placer : Employees by Department, Gender Distribution, HQ vs Remote.
6. En bas, placer : Hiring Trend, Termination Trend, Age Group Distribution, Employees by State, Top Job Titles.
7. Ajouter les filtres : Department, Gender, WorkLocation, StatusClean, State, AgeGroup.
8. Pour chaque filtre : clic droit > `Apply to Worksheets` > `All Using This Data Source`.
9. Harmoniser les couleurs : bleu pour actif, orange/rouge pour terminé, vert pour remote.
10. Supprimer les bordures inutiles, agrandir les titres, et garder le dashboard lisible.

## 6. Vérifications avant rendu au professeur

Vérifie que les KPI affichent :

- Total employés : 22,211
- Actifs : 19,987
- Terminés : 2,224
- Taux de turnover : environ 10.01%
- Âge moyen : environ 38.2
- Remote : environ 24.74%

Vérifie aussi que les filtres fonctionnent sur toutes les feuilles.

## 7. Publier / héberger sur Tableau Public

1. Dans Tableau Public : `Server` > `Tableau Public` > `Save to Tableau Public`.
2. Se connecter avec le compte Tableau Public.
3. Donner un nom clair, par exemple : `HR Analytics Dashboard - Employee Attrition`.
4. Si Tableau demande un extract, passer la connexion en `Extract`.
5. Enregistrer.
6. Le navigateur s’ouvre avec le dashboard publié.
7. Cliquer sur `Edit Details` pour ajouter une description.
8. Copier le lien du dashboard et l’envoyer au professeur.

## 8. Texte court à mettre dans la description Tableau Public

Dashboard RH interactif réalisé à partir d’un dataset employés. Il présente les indicateurs clés : effectif total, actifs, employés terminés, turnover, âge moyen, répartition par département, genre, localisation, tendance des recrutements et qualité des données.
