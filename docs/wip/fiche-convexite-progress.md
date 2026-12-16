# Fiche « Fonction, dérivée, dérivée seconde : qui dit quoi ? » (T_SPE) — journal

## Reprendre ici

- **État** : fiche `1ee7fc4e-f55f-4f98-af98-94a8bb4f7e38` en base, brouillon, **14 exercices** (E14
  `52715079` ajouté par David le 2026-12-16), vérifiée en base et PDF régénérés depuis la base
  (0 débord). PR #4177 (scripts + sources + doc) en cours de merge.
- **Prochaine action** : PR mergée → chantier clos : verser ce journal dans `docs/archive/`.
- **En attente de David** : passer la fiche en publiée (éditeur) après relecture.
- **Pièges** : § 1 de `docs/pratiques/fiches-exercices.md`.
- **Worktree** : `../ubumaths-wt-fiche-convexite`, branche `feat/fiche-f-fprime-fseconde-tspe`.

## Décisions

- 2026-12-16 — David : niveau T_SPE ; une seule fiche (pas technique + applications) ; topic
  « Convexité » ; plan validé tel quel.
- Inventaire prod (lecture seule) : aucune fiche ni exercice T_SPE sur f/f′/f″ ; topic « Fonctions »
  de T_SPE = primitives et intégrales seulement.

## Sources

`data/fiches/f-fprime-fseconde-tspe/` : `CONVENTIONS.md`, `PLAN-EXERCICES.md`, `fiche/`.

## Rédaction (2026-12-16)

Écarts de l'agent au plan, acceptés : E03 fenêtre x ∈ [−4 ; 1.5] (noms superposés) ; E03 q2 sans C₂
(minimum invisible) ; E07 fonctions g et h (pas f₁, f₂) ; E09 f(2) = 2 et f(6) = 0 (aucun polynôme
simple avec les valeurs du plan), f(x) = x²(6 − x)/8 ; E13 q3 b) ajoutée (tangente par (6 ; 0) →
N′(10) = 125) ; erreur du plan corrigée (N′ = 500e^(…)/(1+e^(…))²) ; E04/E10 petits repères séparés,
`associer` hors liste. Retouches de la session : titres sans primes, noms de courbes retirés (E06,
E07, corrigé E13), tableaux de E09 séparés.

## E14 (2026-12-16)

Demande de David : un tableau de signes de f′ et f″, l'élève dit où sont extremums et inflexions
(changement de signe). f′ = x³(x − 5)², f″ = 5x²(x − 3)(x − 5) sur [−1 ; 6] : en 0 extremum sans
inflexion (f″ + 0 +), en 3 inflexion, en 5 inflexion sans extremum (f′ + 0 +). Décisions de David :
garder le trait sans 0 en x = 3 sur la ligne de f′ ; pas de question 5 sur l'allure près de 0.
Écarts de l'agent : tableau de la question 1 transposé (débords), question 2 sur ]−1 ; 6[ (bornes).
