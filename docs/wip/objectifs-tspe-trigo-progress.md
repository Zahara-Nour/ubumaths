---
title: Objectifs du chapitre « Sinus et cosinus » (Tle spé)
date: 2026-12-29
status: étape 2, liste validée, paquets du groupe 1 à valider
---

# Objectifs du chapitre « Modéliser un phénomène périodique : sinus et cosinus » (Tle spé)

## Reprendre ici

- **État** : liste de 25 objectifs validée (2026-12-29) ; paquets du groupe 1 proposés (étape 2). Aucun modèle écrit.
- **Prochaine action** : après validation du groupe 1, proposer les paquets de « Résoudre une équation ou une inéquation ».
- **En attente de David** : valider les paquets du groupe « Courbes, parité et période ».
- **Pièges** : `f52b93c4` mélange cos, sin, racine et puissance (seules v2 et v3 sont du chapitre) ; `fe0dd759` (tangente) est
  un approfondissement, jamais un objectif.
- **Worktree** : `../ubumaths-wt-objectifs-tspe-trigo`, branche `feat/objectifs-tspe-trigo`.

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
« M'entraîner » dans tout ce groupe, et portent un coup de pouce.

**Courbes, parité et période : proposé le 2026-12-29, PAS encore validé.** 17 modèles à créer.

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

Coups de pouce : aucun des modèles publiés de ce groupe n'en a. Dans tout le chapitre, seuls `3633f315`, `1fd789e2`,
`139d80f0` et deux variations de `f52b93c4` en ont. À proposer à David en fin d'étape 2.
