---
title: Objectifs de « Trouver toutes les solutions : équations et inéquations » (2de)
date: 2026-12-30
status: en cours
---

# Objectifs du chapitre « Trouver toutes les solutions : équations et inéquations » (2de)

## Reprendre ici

_Mis à jour le 2026-12-30._

- **État** : 60 modèles publiés le 2026-12-30 (vérifié en base). Fichier des 24 objectifs écrit
  (`scripts/objectifs/chapitres/2-equations-inequations.json`), simulation sans refus.
- **Prochaine action** : après l'écriture par David, vérifier en base (24 objectifs, 5 groupes, une section), puis
  simuler `retirer-series-remplacees.ts` (étape 5).
- **En attente de David** : section « Les exercices » et écriture des objectifs (`--publier`) ; puis accord pour
  retirer 7 séries (5 Applications, 2 Problèmes).
- **Pièges** : l'équation quotient (2-269) est au chapitre des tableaux de signes ; réciproque et contraposée (2-214, 2-411)
  sont à « multiples et diviseurs » ; la résolution graphique est à « notion de fonction ».
- **Worktree** : `../ubumaths-wt-objectifs-2de-equations-inequations`, branche `feat/objectifs-2de-equations-inequations-suite`.

Démarche : skill `/objectifs-chapitre`. Pilote : [second degré de 1re spé](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-30)

- Un seul modèle de chapitre de 2de sur le sujet : `4b91988c-8224-46e6-9072-4cc6b6d30bb3`, en brouillon, aucune classe
  liée, 20 séries, aucun objectif, aucun document. Celui du même titre, `d5d46267`, est de 3e.
- 17 points du programme reliés, dont 1 approfondissement (2-286).

## Étape 1 : la liste (validée par David le 2026-12-30, telle quelle)

**Équations du premier degré**

1. Dire si un nombre est solution d'une équation ou d'une inéquation
2. Résoudre une équation comme x + 7 = 3 ou −4x = 12
3. Résoudre une équation comme 5x − 2 = 3x + 8
4. Résoudre une équation avec des parenthèses ou des fractions
5. Trouver l'erreur dans la résolution d'une équation

**Produit nul et carrés**

6. Résoudre une équation produit nul comme (2x − 1)(x + 3) = 0
7. Résoudre une équation du type x² = a
8. Résoudre une équation comme 3x² − 12 = 0 ou (x − 1)² = 5
9. Résoudre une équation comme x² = 3x
10. Choisir la méthode pour résoudre une équation

**Implication et équivalence**

11. Écrire une propriété sous la forme « si …, alors … »
12. Dire si une implication est vraie
13. Dire si deux propositions sont équivalentes
14. Dire ce qu'on peut conclure d'une implication ou d'une équivalence

**Inégalités et inéquations**

15. Trouver le sens d'une inégalité après une multiplication par un nombre positif ou négatif
16. Encadrer une expression comme −2x + 3
17. Encadrer une somme ou une différence
18. Résoudre une inéquation comme x + 5 < 2 ou −3x ⩾ 6
19. Résoudre une inéquation comme 2x − 1 ⩽ 5x + 8
20. Résoudre une inéquation avec des parenthèses ou des fractions

**Problèmes**

21. Traduire un problème par une équation
22. Résoudre un problème avec une équation
23. Traduire un problème par une inéquation
24. Résoudre un problème avec une inéquation

### Couverture du programme

- 2-429, 2-430 : 2 ; 2-265, 2-279 : 3, 4 ; 2-267 : 6, 9 ; 2-281 : 7, 8.
- 2-213 : 11 ; 2-409 : 13 ; 2-410 : 12, 14.
- 2-424 : 15, 16 ; 2-263 : 17 ; 2-431, 2-432 : 18 ; 2-266, 2-280 : 19, 20 ; 2-278 : 23, 24.
- Sans objectif : 2-286 (approfondissement, la série « Pour aller plus loin » reste).
- Pas nommés par une capacité du programme : 1, 5, 10 ; 21 et 22 viennent de ses objectifs généraux (« résoudre des
  problèmes modélisés par des équations »).
- Équations sans solution ou vraies pour tout réel : un type de question du n° 3, pas un objectif.
- Position relative de deux droites (`2a98fb0b`) : entraînement du n° 19, pas un objectif.

## Étape 2 : les deux paquets

Un modèle à créer est dans les deux paquets : « Me tester » cache le coup de pouce. Aucun modèle publié n'est découpé ni
modifié : tous servent aussi aux séries Bilan. (vN = variation N)

**Équations du premier degré : validé par David le 2026-12-30.** 10 modèles à créer.

1. Dire si un nombre est solution
   - M'entraîner : `7560468d`, `fd20acd6` (3e), O1a, O1b.
   - Me tester, à créer, « coche les solutions » : O1a, une équation avec x², nombres négatifs compris ; O1b, une
     inéquation, large ou stricte, dont la borne est parmi les nombres proposés.
2. x + 7 = 3 ou −4x = 12
   - M'entraîner : `58984eff`, `4563f7c5`, O2a, O2b.
   - Me tester : `58984eff` (x + a = b) ; à créer : O2a, ax = b, a souvent négatif, −x = 5 compris, solution entière ou
     fractionnaire ; O2b, x/5 = 2 et (2/3)x = 4.
3. 5x − 2 = 3x + 8
   - M'entraîner : `e8ce1278`, O3a, O3b.
   - Me tester : `e8ce1278` (ax + b = 0) ; à créer, même énoncé : O3a, ax + b = cx + d, solution entière ou
     fractionnaire ; O3b, les x ou les nombres s'éliminent : aucune solution, tous les réels, ou 0.
4. Parenthèses ou fractions
   - M'entraîner : `834c734f`, O4a à O4d.
   - Me tester, à créer, même énoncé : O4a, 3(x − 2) = 5x + 1 ; O4b, un signe moins devant une parenthèse ; O4c, un seul
     quotient, (2x − 1)/3 = 5/4 ; O4d, deux dénominateurs, x/2 + 1 = x/3.
5. Trouver l'erreur
   - M'entraîner et me tester : `206a24c4`. Rien à créer.

- Pas pris : `911fab6d` (mêle une astuce de calcul et une inéquation) ; `70e48e00` reste dans la série « Méthodes » ; les
  équations de 4e (`c81c5852`, `779ee55a`, `dcf060e6`…), déjà dans « Préparation ».
- `834c734f` seulement pour s'entraîner : ses 7 variations mêlent les n° 3 et 4, et x² + a = (x + b)².

**Produit nul et carrés : validé par David le 2026-12-30.** 16 modèles à créer.

6. Produit nul
   - M'entraîner : O6a, O6b, O6c.
   - Me tester, à créer, même énoncé : O6a, (2x − 1)(x + 3) = 0 ; O6b, un facteur x, 3x(2x + 5) = 0 ; O6c, un facteur au
     carré, (2x − 3)² = 0, une seule solution.
7. x² = a
   - M'entraîner : O7a, O7b, O7c.
   - Me tester, à créer, même énoncé : O7a, a carré parfait ou quotient de carrés (9/4) ; O7b, a qui n'est pas un carré,
     valeurs exactes ; O7c, a négatif ou nul.
8. 3x² − 12 = 0 ou (x − 1)² = 5
   - M'entraîner : `ac9579d6`, O8a, O8b, O8c.
   - Me tester, à créer, même énoncé : O8a, ax² − b = 0, deux solutions ; O8b, ax² + b = 0, aucune solution ; O8c,
     (x − c)² = k, k carré parfait ou non.
9. x² = 3x
   - M'entraîner : `bb3b8e76`, O9a, O9b.
   - Me tester, à créer, même énoncé : O9a, ax² = bx, la solution 0 à ne pas perdre ; O9b, un facteur commun entre
     parenthèses, (x + 1)(x − 2) = (x + 1)(2x + 3).
10. Choisir la méthode
    - M'entraîner : `13bd1001`, O10a à O10e.
    - Me tester, à créer, même énoncé et mêmes cinq choix partout : O10a, écrire que l'un des facteurs est nul ; O10b,
      chercher les nombres qui ont ce carré ; O10c, regrouper les x puis isoler x ; O10d, tout passer à gauche puis
      factoriser ; O10e, développer d'abord, (x − 1)(x + 2) = x² + 5.

- `ac9579d6` et `bb3b8e76` seulement pour s'entraîner, aux n° 8 et 9 : leurs variations mêlent les n° 7 et 8, 6 et 9.
- Pas pris : `2ab49a6f` et `3806ee3d` (3e), mêmes questions que les modèles de 2de ; `380089fb` et `f702d75c` (3e), des
  problèmes ; `f5ba9615` et `f398f591` (3e), méthodes de 3e.

**Implication et équivalence : validé par David le 2026-12-30.** 9 modèles à créer.

11. Écrire sous la forme « si …, alors … »
    - M'entraîner : `214f7500`, O11a, O11b.
    - Me tester, à créer, même énoncé : O11a, « tout multiple de 6 est pair » ; O11b, la conclusion est dite en premier,
      « un quadrilatère a des diagonales de même longueur dès que c'est un rectangle ».
12. Dire si une implication est vraie
    - M'entraîner : `e05203b0`, `214f7500`, O12a, O12b, O12c.
    - Me tester, à créer, « coche les implications vraies » : O12a, inégalités (x > 5 donc x > 3) ; O12b, égalités et
      carrés (x² = 9 donc x = 3) ; O12c, quadrilatères et multiples.
13. Dire si deux propositions sont équivalentes
    - M'entraîner : `75d0fc89`, O13a.
    - Me tester : `75d0fc89` ; à créer : O13a, « coche les équations équivalentes à 2x + 6 = 0 ».
14. Dire ce qu'on peut conclure
    - M'entraîner : O14a, O14b, O14c.
    - Me tester, à créer, même énoncé et mêmes choix (vraie, fausse, on ne peut pas savoir) : O14a, une implication
      dont on peut tirer une conclusion ; O14b, une implication dont on ne peut rien conclure ; O14c, une équivalence.

- `e05203b0` seulement pour s'entraîner : vrai ou faux, une chance sur deux au hasard.
- Pas pris : `7eae2f19`, `42fde050`, `5426cead` (réciproque), `7bb58e76`, `bed58c24` (contraposée), au chapitre
  « multiples et diviseurs » ; `e5205176` et ses voisins (condition nécessaire, suffisante), de 1re.

**Inégalités et inéquations : validé par David le 2026-12-30.** 14 modèles à créer.

15. Sens d'une inégalité après une multiplication
    - M'entraîner : `d15b096f`, O15a, O15b.
    - Me tester, à créer : O15a, « on sait que x < 3, coche les inégalités vraies » (2x < 6, −2x > −6, −x < −3…) ; O15b,
      avec deux lettres, a < b, compléter −3a … −3b.
16. Encadrer −2x + 3
    - M'entraîner : `d15b096f`, O16a, O16b.
    - Me tester, à créer, même énoncé : O16a, coefficient positif ; O16b, coefficient négatif, les bornes s'échangent.
17. Encadrer une somme ou une différence
    - M'entraîner : `57585d68`, O17a, O17b.
    - Me tester, à créer : O17a, a + b ; O17b, a − b.
18. x + 5 < 2 ou −3x ⩾ 6
    - M'entraîner : `29d74cf6`, `cf796fab`, O18a, O18b.
    - Me tester : `29d74cf6` (x + a < b) ; à créer, même énoncé : O18a, coefficient négatif, le sens change ; O18b,
      coefficient positif et second membre négatif, le sens ne change pas, x/4 ⩾ −2 compris.
19. 2x − 1 ⩽ 5x + 8
    - M'entraîner : `75439740`, `2a98fb0b` (position de deux droites), O19a, O19b, O19c.
    - Me tester, à créer, même énoncé : O19a, ax + b > c ; O19b, ax + b ⩽ cx + d ; O19c, les x s'éliminent, aucune
      solution ou tous les réels.
20. Parenthèses ou fractions
    - M'entraîner : `bb5fa6ef`, O20a, O20b, O20c.
    - Me tester, à créer, même énoncé : O20a, 3(x − 2) < 5x + 1 ; O20b, un signe moins devant une parenthèse ; O20c, un
      quotient, (3 − 2x)/4 > 1.

- Partout, la réponse est un intervalle, et le symbole (<, ⩽, >, ⩾) est tiré au hasard.
- `bb5fa6ef` seulement pour s'entraîner, au n° 20 : ses 5 variations mêlent les n° 19 et 20.
- Pas pris : `24aff7b0`, `320f5ac7`, `06601c87` (3e) ; `57ed76c5` et `2f757541` restent dans les séries « Méthodes ».

**Problèmes : validé par David le 2026-12-30.** 11 modèles à créer (60 en tout pour le chapitre).

21. Traduire un problème par une équation
    - M'entraîner : `5e2db3d1` (4e), O21a, O21b, O21c.
    - Me tester, à créer, choisir l'équation : O21a, deux tarifs ou deux cuves, ax + b = cx + d ; O21b, un total réparti
      en deux, 2x + 3(20 − x) = 47 ; O21c, une figure (périmètre, aire).
22. Résoudre un problème avec une équation
    - M'entraîner : `c178b28c`, `bf8a9d2d` (4e et 3e), O22a, O22b, O22c.
    - Me tester, à créer, la réponse seule : O22a, deux tarifs ; O22b, un total réparti en deux ; O22c, une aire qui mène
      à un carré ou à un produit nul, une solution à écarter.
23. Traduire un problème par une inéquation
    - M'entraîner : `ab668c94`, O23a, O23b.
    - Me tester, à créer, choisir l'inéquation : O23a, « au plus », « au moins », « moins de », « dépasser » ; O23b, deux
      tarifs à comparer.
24. Résoudre un problème avec une inéquation
    - M'entraîner : `ab668c94`, O24a, O24b, O24c.
    - Me tester, à créer, la réponse seule : O24a, le plus grand entier (« au plus ») ; O24b, le plus petit entier (« au
      moins ») ; O24c, « à partir de combien » entre deux tarifs, le cas d'égalité compris.

- `ab668c94` seulement pour s'entraîner : il demande l'inéquation et la réponse dans la même question.
- Pas pris : `509369d6` (3e), une simple division ; `380089fb` et `f702d75c` (3e), réponses en ensembles.

## Étape 3 : les modèles (2026-12-30)

- 60 modèles, 199 variations, écrits par `docs/wip/questions/objectifs-2de-equations/g1.py` à `g5.py` ; contrôle d'un groupe :
  `essai.sh`. ⚠️ Une fois les `id` écrits, corriger le JSON, ne plus relancer les scripts.
- Dossiers `2de-objectifs-equations-` : `premier-degre` (10), `produit-carres` (16), `implication` (9), `inegalites` (14),
  `problemes` (11).
- Vérifié : specs, 50 tirages par modèle, formules, simulation de création, une trentaine de réponses d'élève plausibles.
- À l'écran (iPhone, énoncé et correction) : 199 variations photographiées, aucune ne déborde ; 59 modèles regardés sur 60
  (pas O19a). Pas fait : jouer une réponse juste et une fausse dans l'appli.
- Verdicts à connaître : `S = 5` sans accolades est refusé, comme `x = 5` ; `{±√7}` aussi.

### Relecture : adresses (`/dev/modeles`, brouillons seulement)

| Notion                          | Modèles | Adresse                                                      |
| ------------------------------- | ------- | ------------------------------------------------------------ |
| Équations : premier degré       | 15      | `?noeud=2~f4d9a099-6f97-4dcb-8cc9-a9eaa78d9db7&statut=draft` |
| Équations : produit et quotient | 16      | `?noeud=2~63af2945-e48e-4883-bf28-4cca6b57fdba&statut=draft` |
| Implication et équivalence      | 9       | `?noeud=2~68973ff5-f847-491c-b602-375673d5d080&statut=draft` |
| Inégalités                      | 6       | `?noeud=2~1492dc67-e345-414a-b2b0-6d51d796dfb3&statut=draft` |
| Inéquations : premier degré     | 14      | `?noeud=2~3a3a3e35-b1f9-49c9-8c70-24d9aa7d3ccf&statut=draft` |
