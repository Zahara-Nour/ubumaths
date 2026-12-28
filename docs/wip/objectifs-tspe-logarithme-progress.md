---
title: Objectifs du chapitre « Logarithme » (Tle spé)
date: 2026-12-28
status: en cours, étape 3 (modèles écrits et vus, brouillons à créer en prod)
---

# Objectifs du chapitre « Ramener l'immense à l'échelle humaine : la fonction logarithme » (Tle spé)

## Reprendre ici

- **État** : liste de 27 objectifs et paquets des cinq groupes validés par David le 2026-12-28 ; 71 modèles à créer.
  Les 71 sont écrits et verts (specs, formules), tous vus en photo au format iPhone (question et correction de chaque
  variation), aucune correction trop large. Pas de réponse tapée à l'écran : ce sont les specs qui vérifient. Aucun en prod.
- **Prochaine action** : une fois les brouillons créés, commiter les `id` écrits dans les fichiers, puis migration de
  rangement (`scripts/questions/migration-rangement.ts`) dans la même PR, `security-auditor`, merge, `db:migrate`.
- **En attente de David** : lancer la création des 71 brouillons en prod (`create-questions.ts --dir … --publier`, cinq
  dossiers `scripts/questions/tspe-objectifs-logarithme-*`, chemin absolu du worktree). Simulation verte le 2026-12-28.
- **Pièges** : beaucoup de modèles servent aussi à la Terminale complémentaire (lot `tcomp-logarithme`), ne pas les modifier
  sur place ; `ln` est le seul logarithme du programme de Tle spé (le logarithme décimal est en Tle technologique).
- **Outils** : `docs/wip/questions/objectifs-tspe-logarithme/` ; un modèle se corrige dans `gN.py`, jamais dans le JSON. Dans
  l'ordre : `python3 g1.py`, `specs.sh calculer`, `python3 msgs.py` (relancer les deux premiers s'il réécrit des messages),
  `node formules.mjs`, `python3 lire.py` ; `LOGS` = dossier des journaux.
- **Worktree** : `../ubumaths-wt-objectifs-tspe-logarithme`, branche `feat/objectifs-tspe-logarithme`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-28)

- Un seul modèle de chapitre pour ce sujet en Tle spé : `2012a7dd-eb5e-4dde-a42c-d2b23acc8e59`, en brouillon, aucune classe
  liée, 33 séries, aucun objectif, aucun document, 21 points du programme (18 attendus, 3 approfondissements).
  `4d366932` est celui de la Terminale complémentaire (lot `tcomp-logarithme`).
- Six sections, dont « Les exercices » (`fd874b98`). Seule la série de préparation est rangée dans une section.

## Étape 1 : la liste (validée par David le 2026-12-28, telle quelle)

**Calculer avec ln**

1. Calculer la valeur exacte d'une expression qui mélange ln et exponentielle
2. Exprimer un logarithme en fonction de logarithmes donnés
3. Écrire une expression sous la forme d'un seul logarithme
4. Transformer une expression qui contient des exponentielles
5. Comparer deux logarithmes et trouver le signe d'un logarithme

**Résoudre une équation ou une inéquation**

6. Résoudre une équation qui contient une exponentielle
7. Résoudre une équation qui contient des logarithmes
8. Résoudre une équation du second degré en eˣ ou en ln x
9. Résoudre une inéquation qui contient une exponentielle
10. Résoudre une inéquation qui contient des logarithmes
11. Trouver le plus petit entier n à partir duquel qⁿ dépasse un seuil ou passe en dessous

**Courbe et limites**

12. Trouver l'ensemble de définition d'une fonction qui contient ln
13. Reconnaître la courbe d'une fonction qui contient ln
14. Passer de la courbe de l'exponentielle à celle de ln
15. Trouver la limite d'une fonction qui contient ln
16. Trouver la limite d'une fonction qui mélange ln et puissances de x

**Dériver et étudier une fonction**

17. Dériver une somme, un produit ou un quotient qui contient ln x
18. Dériver une fonction de la forme ln(u(x))
19. Trouver l'équation d'une tangente à la courbe d'une fonction qui contient ln
20. Dresser le tableau de variations d'une fonction qui contient ln
21. Dresser le tableau de variations complet d'une fonction qui contient ln, limites comprises
22. Étudier la convexité d'une fonction qui contient ln
23. Trouver le nombre de solutions d'une équation f(x) = k quand f contient ln

**Résoudre un problème**

24. Trouver une durée dans une évolution exponentielle : doublement, demi-vie, seuil
25. Trouver au bout de combien d'années une évolution à taux fixe dépasse un seuil
26. Trouver le maximum ou le minimum d'une grandeur donnée par une fonction qui contient ln
27. Calculer avec une échelle logarithmique dont la formule est donnée

### Points du programme

| Objectifs  | Points (TSPE-)     |
| ---------- | ------------------ |
| 1, 12      | 438                |
| 2, 3       | 439, 444           |
| 4          | 626                |
| 5          | 593                |
| 6, 8       | 445                |
| 7, 8       | 446, 303           |
| 9, 11      | 595                |
| 10, 11     | 596                |
| 13         | 594                |
| 14         | 442                |
| 15         | 441                |
| 16         | 443                |
| 17, 18, 19 | 440                |
| 20 à 23    | 440, 441, 443, 593 |
| 24 à 27    | 447                |

- Attendus sans objectif : 448 (dérivée de ln) et 449 (limite de x ln x en 0), deux démonstrations du cours ; un résultat ne
  les montre pas, les séries « Démonstrations » restent.
- 303 (raisonner par équivalence) n'est touché que par le résultat : écarter une solution interdite (7, 8). La série
  « Méthodes » des équations reste.
- Approfondissements, donc jamais objectifs : 450 (Briggs), 451 (x ↦ xᵃ), 452 (limite de (1 + x/n)ⁿ). Les séries
  « Algorithmes » et « Pour aller plus loin » restent.
- 22 vient du chapitre « convexité », qui a laissé les fonctions avec ln à celui-ci. 23 prolonge l'objectif 7 de
  « continuité », qui les a écartées aussi.
- 27 est un ajout : il répond au titre du chapitre, mais aucun modèle de Tle spé ne le couvre, et le logarithme décimal
  n'est pas au programme.

## Étape 2 : les deux paquets

(vN = variation N, à partir de v0.) Un objectif prend un modèle **entier**.

**Calculer avec ln : validé par David le 2026-12-28**, reprise des modèles d'un autre niveau comprise. 13 modèles à créer.

1. Valeur exacte, ln et exponentielle
   - M'entraîner : `1a57c0a4`.
   - Me tester, à créer : logarithme d'une exponentielle, comme ln(1/e³) ou ln(√e) (tiré de v0, v3) ; exponentielle d'un
     logarithme, comme e^(2 ln 3), e^(−ln 5) ou e^(1 + ln 4) (tiré de v1, v2, v4).
2. Exprimer un logarithme en fonction de logarithmes donnés
   - M'entraîner : `ffd5c051`, `d895cd63`.
   - Me tester, à créer : entier, comme ln 72 avec ln 2 et ln 3 (tiré de v0 de `ffd5c051`) ; quotient ou inverse (tiré de v2,
     v5) ; racine carrée, comme ln(9√2) (tiré de v3).
3. Écrire sous la forme d'un seul logarithme
   - M'entraîner : `ffd5c051`, et les modèles neufs « nombres » et « avec x ».
   - Me tester, à créer : nombres, avec un coefficient, comme 2 ln 3 + ln 5 − ln 15 (tiré de v1) ; avec x, comme
     2 ln x − ln(x + 1) ; avec un entier seul, comme 1 + ln 5 = ln(5e).
4. Transformer une expression qui contient des exponentielles
   - M'entraîner : `560effd0`, `a4272b10`, `a540eb67`.
   - Me tester, à créer : une seule exponentielle (tiré de `a4272b10`) ; factoriser par une exponentielle (tiré de v0 de
     `560effd0`) ; réécrire un quotient en divisant par eˣ (tiré de v1).
5. Comparer deux logarithmes, signe d'un logarithme
   - M'entraîner : `86c59a05`.
   - Me tester, à créer : comparer, comme 2 ln 3 et 3 ln 2 (tiré de v1) ; signe, comme celui de ln(3/4) ou de
     ln 5 − ln 7 (tiré de v2).

Niveaux : `d895cd63` n'a que le niveau Tle complémentaires (déjà dans deux séries du chapitre) ; `a4272b10` et `a540eb67` ont
la 1re spé et la Tle complémentaires. `ffd5c051` mélange les objectifs 2 et 3 : il sert à l'entraînement des deux.

**Résoudre une équation ou une inéquation : validé par David le 2026-12-28**, reprise des modèles de Tle complémentaires
comprise. 17 modèles à créer, 30 en tout.

6. Équation avec une exponentielle
   - M'entraîner : `66f033c1`, `37d08368`.
   - Me tester, à créer, même consigne et réponse S partout : e^(ax + b) = k avec k > 0 (tiré de v1 de `66f033c1`) ; k ≤ 0,
     aucune solution ; plusieurs exponentielles à regrouper (tiré de `37d08368`).
7. Équation avec des logarithmes
   - M'entraîner : `d3301f2d`, `6db86c85`.
   - Me tester, à créer : ln(ax + b) = c (tiré de v1 de `d3301f2d`) ; ln A = ln B, solution parfois interdite (tiré de v5) ;
     somme de logarithmes, comme ln x + ln(x + 3) = ln 10, une racine à écarter.
8. Second degré en eˣ ou en ln x (aucun modèle publié)
   - M'entraîner, à créer : pas à pas, X = eˣ ou X = ln x ; et les trois modèles neufs de « Me tester ».
   - Me tester, à créer : en eˣ, deux solutions ; en eˣ, une valeur négative à écarter ; en ln x, où une valeur négative se
     garde.
9. Inéquation avec une exponentielle
   - M'entraîner : `f0a6ec4e`, `14036c68`, `038b23bb`.
   - Me tester, à créer : e^(ax + b) comparé à k > 0, a positif ou négatif (tiré de v3, v4 de `14036c68`) ; k ≤ 0, solutions
     ℝ ou ∅ ; plusieurs exponentielles à regrouper (tiré de `038b23bb`).
10. Inéquation avec des logarithmes
    - M'entraîner : `14036c68`, `80c48f6c`.
    - Me tester, à créer : ln(ax + b) comparé à c, avec la condition d'existence (tiré de v2 de `14036c68`) ; ln A < ln B, avec
      les deux conditions.
11. Plus petit entier n, seuil de qⁿ
    - M'entraîner : `f1963ef2`, `a9e704c1`.
    - Me tester, à créer : 0 < q < 1, le sens change (tiré de v0 de `f1963ef2`) ; q > 1, avec un coefficient.

Niveaux : `37d08368`, `038b23bb`, `6db86c85`, `80c48f6c` et `a9e704c1` n'ont que le niveau Tle complémentaires (les trois derniers
sont déjà dans des séries du chapitre). `d3301f2d` (v3, v4) et `14036c68` (v3, v4) mêlent ln et exponentielle.

**Courbe et limites : validé par David le 2026-12-28.** 13 modèles à créer, 43 en tout.

12. Ensemble de définition
    - M'entraîner : `a6e58402`.
    - Me tester, à créer : ln d'une expression affine, coefficient positif ou négatif (tiré de v0) ; ln d'un trinôme (tiré de
      v1, v3, v4) ; deux conditions à réunir, comme ln x + ln(4 − x).
13. Reconnaître la courbe
    - M'entraîner : `74b103a8`, et les deux modèles neufs de « Me tester ».
    - Me tester, à créer, avec ln(x) + k, ln(x − a), −ln x ou k ln x : expression donnée, quatre courbes proposées ; courbe
      donnée, quatre expressions proposées.
14. De la courbe de l'exponentielle à celle de ln
    - M'entraîner : `9ad36217`.
    - Me tester, à créer : écrire les coordonnées du point symétrique, dans les deux sens (tiré de v1) ; lire une valeur
      approchée de ln k sur la courbe de l'exponentielle.
15. Limite d'une fonction qui contient ln
    - M'entraîner : `99326dee`, `a6b6db45`, `e49adb14`.
    - Me tester, à créer : opérations, en 0 (tiré de v1, v3 de `99326dee`) ; opérations, en +∞ (tiré de v0, v2) ; ln d'une
      fonction, limite finie ou infinie (tiré de v4, v5).
16. Limite qui mélange ln et puissances de x
    - M'entraîner : `2cef3442`, `d4d4ddcc`, `9fb99c64`.
    - Me tester, à créer : quotient en +∞ (tiré de v0, v2 de `2cef3442`) ; produit en 0 (tiré de v1) ; différence en +∞, à
      factoriser (tiré de v3).

Niveaux : `e49adb14` n'a que le niveau Tle complémentaires (déjà dans deux séries du chapitre). Tous les autres ont la Tle spé.

**Dériver et étudier une fonction : validé par David le 2026-12-28**, reprise des modèles de Tle complémentaires comprise.
18 modèles à créer, 61 en tout.

17. Dériver une somme, un produit ou un quotient avec ln x
    - M'entraîner : `9de80159`, `723779c8`.
    - Me tester, à créer : somme (tiré de v0 de `723779c8`) ; produit, comme x² ln x (tiré de v1) ; quotient (tiré de v2).
18. Dériver ln(u(x))
    - M'entraîner : `ae42147e`, `00290647`.
    - Me tester, à créer : u affine (tiré de v0 de `ae42147e`) ; u trinôme ou avec une exponentielle (tiré de v2, v3).
19. Équation d'une tangente
    - M'entraîner : les deux modèles neufs de « Me tester » (aucun modèle publié).
    - Me tester, à créer : f contient ln x, au point d'abscisse 1 ou e ; f de la forme ln(u(x)).
20. Tableau de variations
    - M'entraîner : `447167a7`, `7f13ca89`.
    - Me tester, à créer, sans les limites : ax + b + k ln x (tiré de v4 de `7f13ca89`) ; produit ou quotient, le signe de f′
      dépend de ln x ; ln(u(x)), u trinôme.
21. Tableau complet, limites comprises
    - M'entraîner : `7f13ca89`, et les trois modèles neufs de « Me tester ».
    - Me tester, à créer : ax + b + k ln x, limites infinies ; quotient comme (ln x)/x, limite finie en +∞ ; produit comme
      x ln x, limite finie en 0.
22. Convexité
    - M'entraîner, à créer : calculer f″ (tiré de v2 de `a3fa892a`) ; et les deux modèles neufs de « Me tester ».
    - Me tester, à créer : intervalles où f est convexe ou concave ; point d'inflexion.
23. Nombre de solutions de f(x) = k
    - M'entraîner : `2491dd75`.
    - Me tester, à créer, tableau non donné : x − a ln x = k (tiré de v3) ; (ln x)/x = k, où la limite 0 compte.

Écartés : `50feeefd` (cinq de ses neuf variations n'ont pas de ln, les autres sont presque toutes dans `ae42147e`), `a3fa892a` (une
seule variation avec ln). Niveaux : `ae42147e`, `00290647` et `447167a7` n'ont que le niveau Tle complémentaires (déjà dans des
séries du chapitre). La v4 de `7f13ca89` demande déjà les limites, une croissance comparée étant admise.

**Résoudre un problème : validé par David le 2026-12-28**, formule de l'objectif 27 écrite avec ln comprise. 10 modèles à
créer, 71 en tout.

24. Durée dans une évolution exponentielle
    - M'entraîner : `28ede1b8`, `28359b03`.
    - Me tester, à créer, autres contextes : doublement ou demi-vie, valeur exacte (tiré de v0, v2 de `28ede1b8`) ; seuil avec
      une constante, comme 20 + 60e^(−0,1t) < 35 (tiré de v1 de `28359b03`).
25. Nombre d'années d'une évolution à taux fixe
    - M'entraîner : `4f1e938f`.
    - Me tester, à créer, expression non donnée : baisse (tiré de v1) ; hausse.
26. Maximum ou minimum d'une grandeur
    - M'entraîner : `58845f60`.
    - Me tester, à créer, valeur de x et extremum : ax + b + k ln x (tiré de v0, v1) ; produit ou quotient avec ln x.
27. Échelle logarithmique, formule donnée (aucun modèle publié)
    - M'entraîner, à créer : pas à pas ; et les trois modèles neufs de « Me tester ».
    - Me tester, à créer : calculer le niveau ; retrouver la grandeur à partir du niveau ; effet sur le niveau d'une grandeur
      multipliée par un nombre.
    - La formule est écrite avec ln, comme L = (10/ln 10) × ln(I/I₀), sans parler de logarithme décimal.

Niveaux : `28359b03`, `4f1e938f` et `58845f60` n'ont que le niveau Tle complémentaires (déjà dans des séries du chapitre).
