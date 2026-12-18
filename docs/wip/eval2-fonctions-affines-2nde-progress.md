# Chantier `eval2-fonctions-affines-2nde` — 2e évaluation « fonctions affines », Seconde (2 sujets)

## Reprendre ici

_Mis à jour le 2026-12-18._

- **État** : PR #4222 mergée (contenu, vérifications, script paramétré). Rien n'est encore en base.
- **Prochaine action** : publication par David (écriture en prod = David), depuis le dépôt principal :
  `pnpm tsx scripts/create-evaluation-fonctions-affines-2nde.ts --dossier eval2-fonctions-affines-2nde --publier`, puis vérifier en base (lecture seule) et clore.
- **En attente de David** : la publication, puis le barème dans l'appli.
- **Pièges** : `fiche:verifier` attend un plan d'applications + `en/` : dossier par sujet construit dans le scratchpad (EN = copie FR). Un tableau dans un élément de liste s'affiche en texte brut : le sortir de la liste.
- **Worktree** : `../ubumaths-wt-eval2-fonctions-affines`, branche `feat/eval2-fonctions-affines-2nde`.

## Décisions de David (2026-12-18)

- Deux sujets, **55 min**, calculatrice interdite ; comme l'évaluation 1 : pas de barème, pas d'anglais, brouillons + 1 fiche `assessment` par sujet.
- Ex. 1 : 3 questions de cours (nature de la courbe, sens de variation selon m, formule de m) ; sujet B = mêmes questions dans le désordre.
- Ex. 2 : tableau de valeurs (x = 0, 3, 4, 5, 9 ; images de 3, 4, 5 données), expression donnée à montrer (f croissante), variations, signe, équation, inéquation ; g décroissante tracée, expression à montrer ; tracer f ; f(x) = g(x) graphiquement (solution entière) puis par le calcul.
- Ex. 3 : modélisation dans le style A01/A03 de la fiche Applications ; question 1 b donne l'expression ; dernière question = inéquation qui a un vrai sens. Sujet B : autre situation, mêmes questions.

## Contenu (`data/fiches/eval2-fonctions-affines-2nde/`)

|       | Sujet A                                                                                                                    | Sujet B                                                                                                                   |
| ----- | -------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| Ex. 2 | f(x) = 2x − 4 ; f(0) = −4, f(9) = 14 ; zéro 2 ; f(x) = 5 → 4,5 ; f(x) ≥ 10 → [7 ; +∞[                                      | f(x) = 3x − 3 ; f(0) = −3, f(9) = 24 ; zéro 1 ; f(x) = 15 → 6 ; f(x) ≥ 21 → [8 ; +∞[                                      |
|       | g(x) = −x/2 + 6 (repère x ∈ [−1 ; 12], y ∈ [−5 ; 10]) ; intersection (4 ; 4)                                               | g(x) = −x/3 + 7 (repère x ∈ [−1 ; 10], y ∈ [−4 ; 10]) ; intersection (3 ; 6)                                              |
| Ex. 3 | Cuve 800 L, 200 L au départ, 15 L/min : f(x) = 15x + 200 ; pleine à 40 min ; 24 arrosoirs de 15 L → x ≥ 32/3 → 10 min 40 s | Chauffe-eau 15 °C, +0,4 °C/min, coupé à 55 °C : f(x) = 0,4x + 15 ; [0 ; 100] ; douche ≥ 40 °C → x ≥ 62,5 → 1 h 2 min 30 s |

## Journal

- 2026-12-18 : #4222 mergée ; publication en attente de David.
- 2026-12-18 : phase 0 validée ; rédaction, `verif/assert_all.py`, `check:ubumark`, `fiche:verifier` (2 sujets), script paramétré + simulation.
