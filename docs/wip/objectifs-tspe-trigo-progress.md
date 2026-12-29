---
title: Objectifs du chapitre « Sinus et cosinus » (Tle spé)
date: 2026-12-29
status: étape 3, liste et paquets validés, 60 modèles à écrire
---

# Objectifs du chapitre « Modéliser un phénomène périodique : sinus et cosinus » (Tle spé)

## Reprendre ici

- **État** : les 25 objectifs sont écrits en prod (2026-12-29), vérifiés en base : 4 groupes, section « Les exercices », 0
  modèle non publié, simulation « conformes ».
- **Prochaine action** : après le retrait par David, vérifier en base (13 séries rattachées), regarder l'aperçu à l'écran,
  puis étape 6 (`objectifs-lots.md`, journal archivé).
- **En attente de David** : retrait des six séries (`retirer-series-remplacees.ts --publier`, accord donné le 2026-12-29).
  Ensuite : ajouter ou non un coup de pouce aux modèles publiés qui n'en ont pas.
- **Pièges** : `f52b93c4` mélange cos, sin, racine et puissance (seules v2 et v3 sont du chapitre) ; `fe0dd759` (tangente) est
  un approfondissement, jamais un objectif.
- **Worktree** : aucun (retiré après #4811) ; en ouvrir un pour l'étape 5.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre pour ce sujet en Tle spé : `f5d83082-df19-423c-a660-ccfc4e3c8c0a`, en brouillon, aucune classe
  liée, 19 séries, aucun objectif, aucun document, 13 points du programme (12 attendus, 1 approfondissement).
  `fe5096cf` est celui de la 1re spé (lot `1spe-trigonometrie`).
- Six sections, dont « Les exercices » (`8c0e57d1`).

## Étape 1 : la liste (validée par David le 2026-12-29, telle quelle)

**Courbes, parité et période**

1. Passer d'un point du cercle trigonométrique au point de la courbe de sinus ou de cosinus
2. Reconnaître la courbe d'une fonction construite avec cos ou sin
3. Dire si une fonction qui contient cos ou sin est paire, impaire ou ni l'un ni l'autre
4. Reconnaître sur sa courbe si une fonction est paire, impaire ou ni l'un ni l'autre
5. Lire la période d'une fonction sur sa courbe
6. Calculer la période d'une fonction comme cos(ax + b) ou sin(ax + b)
7. Utiliser la parité et la période pour trouver d'autres valeurs d'une fonction

**Résoudre une équation ou une inéquation**

8. Résoudre une équation cos x = a ou sin x = a sur un intervalle
9. Trouver toutes les solutions réelles d'une équation cos x = a ou sin x = a
10. Résoudre une équation comme cos(2x) = a ou sin(2x) = a sur un intervalle
11. Résoudre une équation du second degré en cos x ou en sin x
12. Résoudre une inéquation comme cos x ≤ a sur un intervalle
13. Résoudre une inéquation comme sin x ≤ a sur un intervalle
14. Trouver le signe d'une expression comme 2 cos x − 1 sur un intervalle

**Dériver et étudier une fonction**

15. Dériver une somme, un produit ou un quotient qui contient cos x ou sin x
16. Dériver une fonction de la forme cos(u(x)) ou sin(u(x))
17. Trouver l'équation d'une tangente à la courbe d'une fonction qui contient cos ou sin
18. Dresser le tableau de variations d'une fonction qui contient cos ou sin
19. Trouver le maximum ou le minimum d'une fonction qui contient cos ou sin
20. Étudier la convexité d'une fonction qui contient cos ou sin

**Résoudre un problème**

21. Exprimer une longueur ou une aire en fonction d'un angle
22. Trouver l'angle qui rend une longueur ou une aire maximale ou minimale
23. Trouver la période, le maximum et le minimum d'un phénomène périodique dont la formule est donnée
24. Trouver à quels instants un phénomène périodique atteint ou dépasse une valeur
25. Trouver la formule d'un phénomène périodique à partir de son maximum, de son minimum et de sa période

### Points du programme

| Objectifs  | Points (TSPE-) |
| ---------- | -------------- |
| 1          | 455            |
| 1, 2       | 453, 599       |
| 3          | 597            |
| 4, 7       | 456            |
| 5, 7       | 601            |
| 6          | 598            |
| 8 à 11     | 457            |
| 12, 13, 14 | 458            |
| 15, 16, 17 | 454            |
| 18, 19, 20 | 600, 454, 459  |
| 21 à 25    | 459            |

- Les 12 points attendus sont touchés. 460 (fonction tangente) est un approfondissement : jamais un objectif, la série « Pour
  aller plus loin » reste.
- Au-delà de la lettre du programme : 10 (déjà dans les séries du chapitre), 11, 13, 25. Sans modèle de Tle spé publié
  pour les couvrir : 7, 11, 14, 17, 20, 25.
- 20 vient du chapitre « convexité », qui a laissé les fonctions avec cos et sin à celui-ci.
- Les limites avec cos ou sin sont déjà l'objectif 17 de « limites de fonctions » : pas reprises.

## Étape 2 : les deux paquets

(vN = variation N, à partir de v0.) Un objectif prend un modèle **entier**. Les modèles neufs de « Me tester » servent aussi à
« M'entraîner » partout, et portent un coup de pouce.

**Courbes, parité et période : validé par David le 2026-12-29.** 17 modèles à créer.

1. Du cercle à la courbe
   - M'entraîner : `96b90f36`.
   - Me tester, à créer : choisir la figure, courbe de sinus, réels négatifs compris (tiré de v0) ; même chose, courbe de
     cosinus (tiré de v1) ; écrire les coordonnées du point de la courbe, le réel étant à lire sur le cercle.
2. Reconnaître la courbe
   - M'entraîner : `7b4b149a`.
   - Me tester, à créer : courbe donnée, a cos x + k ou a sin x + k (tiré de v2, v3, v4) ; courbe donnée, cos(ax) ou décalage
     horizontal (tiré de v5) ; expression donnée, quatre courbes proposées.
3. Parité par le calcul
   - M'entraîner : `7eec7032`, `4c4d43dc`.
   - Me tester, à créer, les trois réponses possibles dans chacun : somme (tiré de v3, v6, v7 de `7eec7032`, v0, v1, v3 de
     `4c4d43dc`) ; produit ou quotient (tiré de v4, v5 de `7eec7032`, v2, v4 de `4c4d43dc`).
4. Parité sur la courbe
   - M'entraîner : `18855802`.
   - Me tester, à créer : un modèle, trois réponses possibles, autres courbes.
5. Période sur la courbe
   - M'entraîner : `5072030d`.
   - Me tester, à créer : courbe en vagues régulières, axe gradué en π ou en nombres (tiré de v0 à v3) ; motif à plusieurs
     bosses, où deux sommets voisins ne donnent pas la période.
6. Période par le calcul
   - M'entraîner : `7df468d6`.
   - Me tester, à créer : coefficient entier, comme sin(3x + 1) (tiré de v0, v1) ; coefficient fractionnaire ou avec π, comme
     cos(x/3) ou sin(πx/6) (tiré de v2, v3).
7. Autres valeurs par parité et période (aucun modèle publié)
   - M'entraîner, à créer : pas à pas.
   - Me tester, à créer : valeur par la période seule ; valeur par la parité et la période ; courbe donnée sur une partie de la
     période, choisir la courbe complète.

Écartés : `8afc09bc` (question de cours), `68db64b0` et `f96d3e43` (lecture d'une image ou d'un extremum ; le second est à
revoir pour les objectifs 19 et 23). Tous les modèles repris sont de Tle spé et ne servent qu'aux séries de ce chapitre.

**Résoudre une équation ou une inéquation : validé par David le 2026-12-29.** 18 modèles à créer, 35 en tout.

8. Équation cos x = a ou sin x = a sur un intervalle
   - M'entraîner : `fece187e`, `afd9b3ff`, `99c772c0`, `32696595`.
   - Me tester, à créer, ]−π ; π] ou [0 ; 2π[, parfois à isoler comme 2 cos x + 1 = 0 : avec cos (tiré de v0, v1 de
     `fece187e`) ; avec sin (tiré de v0, v1 de `afd9b3ff`) ; cas particuliers, a = 0, 1, −1 ou hors de [−1 ; 1].
9. Toutes les solutions réelles
   - M'entraîner : `4314e62e`.
   - Me tester, à créer, compléter x = … + 2kπ ou x = … + 2kπ : avec cos ; avec sin. Outil : `angleModulo: '2pi'` ; l'énoncé
     dit dans quel intervalle prendre la première valeur, sinon l'ordre des deux cases est ambigu.
10. Équation comme cos(2x) = a
    - M'entraîner : `42f091c1`.
    - Me tester, à créer : avec cos (tiré de v0, v2) ; avec sin (tiré de v1).
11. Second degré en cos x ou en sin x (aucun modèle publié)
    - M'entraîner, à créer : pas à pas, X = cos x ou X = sin x.
    - Me tester, à créer : deux valeurs de X utilisables ; une valeur de X hors de [−1 ; 1], à écarter.
12. Inéquation avec cos
    - M'entraîner : `463f483e`, `9c7fb7cf`, `7d552757`.
    - Me tester, à créer, a positif ou négatif, large ou strict : solutions en un intervalle, cos x ≥ a ; en deux
      intervalles, cos x ≤ a.
13. Inéquation avec sin
    - M'entraîner : `fccd570b`, `9c7fb7cf`, `7d552757`.
    - Me tester, à créer : solutions en un intervalle ; en deux intervalles.
14. Signe d'une expression (aucun modèle publié)
    - M'entraîner, à créer : pas à pas.
    - Me tester, à créer : a cos x + b ; a sin x + b ; produit, comme sin x (2 cos x − 1).

`9c7fb7cf` et `7d552757` mêlent cos et sin : ils servent à l'entraînement de 12 et de 13. Tous ces modèles sont de Tle spé et ne
servent qu'aux séries du chapitre.

**Dériver et étudier une fonction : validé par David le 2026-12-29.** 15 modèles à créer, 50 en tout.

15. Dériver une somme, un produit ou un quotient
    - M'entraîner : `0a2d3681`.
    - Me tester, à créer : somme (tiré de v0, v1) ; produit (tiré de v2, v3) ; quotient, comme (sin x)/x.
16. Dériver cos(u(x)) ou sin(u(x))
    - M'entraîner : les deux modèles neufs de « Me tester ».
    - Me tester, à créer : u affine (tiré de v2 de `f52b93c4`) ; u non affine, comme x² ou eˣ (tiré de v3).
17. Équation d'une tangente (aucun modèle publié)
    - M'entraîner : les deux modèles neufs de « Me tester ».
    - Me tester, à créer : somme ou produit, en un réel remarquable ; fonction de la forme cos(ax + b) ou sin(ax + b).
18. Tableau de variations
    - M'entraîner : `77b5e06d`, `7026a36a`.
    - Me tester, à créer, sur un intervalle donné : ax + b + k cos x ou k sin x (tiré de `7026a36a`) ; dérivée à factoriser,
      comme pour sin²x + cos x ; cos(ax + b) ou sin(ax + b).
19. Maximum ou minimum
    - M'entraîner : `cac2d6ed`, `f96d3e43`.
    - Me tester, à créer, valeur de x et extremum : atteint à l'intérieur de l'intervalle (tiré de v0, v1, v2 de `cac2d6ed`) ;
      atteint à une borne.
20. Convexité
    - M'entraîner, à créer : calculer f″.
    - Me tester, à créer : intervalles où f est convexe ou concave ; points d'inflexion.

Écartés : `f52b93c4` (quatre variations sur six sans cos ni sin, sert aussi au chapitre « convexité »), `9a8bf09c` (dérivée
n-ième, « Pour aller plus loin »), `eeb72d3a` (déjà dans un objectif du chapitre « convexité », aucune expression donnée).

**Résoudre un problème : validé par David le 2026-12-29.** 10 modèles à créer, 60 en tout.

21. Exprimer une longueur ou une aire en fonction d'un angle (aucun modèle publié)
    - M'entraîner : les deux modèles neufs de « Me tester ».
    - Me tester, à créer, sur une figure : longueur ; aire (triangle, rectangle ou trapèze).
22. Angle qui rend une longueur ou une aire maximale ou minimale
    - M'entraîner : `3633f315`.
    - Me tester, à créer, angle et valeur extrême, autres figures que le trapèze : fonction donnée ; fonction à trouver soi-même.
23. Période, maximum et minimum d'un phénomène
    - M'entraîner : `139d80f0`.
    - Me tester, à créer : un modèle, avec cos ou sin, signe plus ou moins, autres contextes.
24. Instants où une valeur est atteinte ou dépassée
    - M'entraîner : `139d80f0`.
    - Me tester, à créer : valeur atteinte, deux instants ; valeur dépassée, durée ou intervalle de temps.
25. Trouver la formule (aucun modèle publié)
    - M'entraîner, à créer : pas à pas.
    - Me tester, à créer, forme donnée a + b cos(ωt) ou a + b sin(ωt), trouver a, b et ω : à partir d'un texte ; à partir
      d'une courbe.

Écarté : `1fd789e2` (nacelle, 1re spé), qui donne une hauteur pour un angle fixé, sans fonction ni période.

Coups de pouce : aucun des modèles publiés des groupes 1 à 3 n'en a. Dans tout le chapitre, seuls `3633f315`, `1fd789e2`,
`139d80f0` et deux variations de `f52b93c4` en ont. À proposer à David avec la relecture.

## Étape 5 : séries retirées (validé par David le 2026-12-29)

Modèles de chaque série déjà dans au moins un objectif :

- Courbes et cercle trigonométrique · Applications (`47479c88`) : 3 sur 4, hors « Lire une image sur une courbe ».
- Parité et périodicité · Applications (`bebd92f9`) : 5 sur 5.
- Dérivées et variations · Applications (`92908ac9`) : 3 sur 4, hors « Dérivée d'une composée » (`f52b93c4`).
- Équations · Applications (`f3577bb5`) : 6 sur 6.
- Inéquations · Applications (`76d80a0b`) : 4 sur 4.
- Étudier une fonction trigonométrique · Problèmes (`6b0d0d16`) : 3 sur 3.

Relevé du 2026-12-29 : rattachées à ce seul chapitre ; aucune évaluation, aucun devoir, aucun jeu. Tous leurs modèles sont
aussi dans un Bilan, y compris les deux qui ne sont dans aucun objectif. Resteraient 13 séries.
