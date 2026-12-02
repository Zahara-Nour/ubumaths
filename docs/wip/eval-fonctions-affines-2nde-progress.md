# Chantier `eval-fonctions-affines-2nde` — évaluation « fonctions affines », Seconde (2 sujets)

## Reprendre ici

_Mis à jour le 2026-12-02, avant l'ouverture de la PR._

- **État** : contenu rédigé et vérifié (sympy, `check:ubumark` 0 problème, PDF compilés au compilateur de prod, 1 page par sujet), script `scripts/create-evaluation-fonctions-affines-2nde.ts` simulé OK, relu (aucun finding).
- **Prochaine action** : PR mergée → David lance `--publier` (écriture en prod = David) → vérifier en base les 2 fiches et leurs 3 exercices dans l'ordre.
- **En attente de David** : `! pnpm tsx scripts/create-evaluation-fonctions-affines-2nde.ts --publier` depuis le dépôt principal, après le merge ; barème dans l'appli.
- **Pièges en cours** : `data/` ignoré → `git add -f` ; `sur [a ; b]` dans un bloc `courbe` met des points aux bouts (fait croire à un segment) : ne pas l'utiliser pour une droite ; `debord.py` signale l'en-tête « CORRECTION » (174 pt > 150 pt) : faux positif.
- **Worktree / branche** : `../ubumaths-wt-eval-fonctions-affines-2nde` / `feat/eval-fonctions-affines-2nde`.

## Décisions de David (2026-12-02)

- Deux sujets, f(x) = mx + p (le « b » du sujet B = p). Question de cours : sujet A « le nombre m », sujet B « le nombre p ».
- Même démarche que le rattrapage de 1re spé : exercices en brouillon + 1 fiche `assessment` par sujet.
- **20 min**, calculatrice interdite, **pas de barème**, **pas d'anglais**.
- Tableau de valeurs déjà écrit (valeurs de x données), l'élève complète les images. Résultats entiers (pas l'exemple f(4) = 5, f(−2) = 10, qui donne m = −5/6).

## Contenu (`data/fiches/eval-fonctions-affines-2nde/`)

|       | Sujet A                                                                                              | Sujet B                                                                                              |
| ----- | ---------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| Cours | m → coefficient directeur                                                                            | p → ordonnée à l'origine                                                                             |
| Ex. 2 | f(x) = −2x + 3 ; f(−4) = 11 ; antécédent de −5 : 4 ; x de −2 à 3 ; repère x ∈ [−3 ; 4], y ∈ [−6 ; 8] | f(x) = 3x − 5 ; f(−2) = −11 ; antécédent de 10 : 5 ; x de −1 à 4 ; repère x ∈ [−2 ; 5], y ∈ [−9 ; 8] |
| Ex. 3 | g(−1) = −7, g(3) = 5 → g(x) = 3x − 4                                                                 | g(−3) = 11, g(2) = 1 → g(x) = −2x + 5                                                                |

Repère vide : bloc `courbe` sans fonction (`grille: 1 ; 1`, `taille: grande`). Topic `Fonctions affines`, grade `2`, catégorie `automatisme`.

## Journal

- 2026-12-02 : rédaction, `verif/assert_all.py`, `check:ubumark`, `fiche:verifier` (plan adapté par sujet dans le scratchpad, EN = copie FR pour l'outil), script + simulation, relecture Sonnet sans finding.
