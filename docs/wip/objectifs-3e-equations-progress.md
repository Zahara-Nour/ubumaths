---
title: Objectifs de « Trouver toutes les solutions : équations et inéquations » (3e)
date: 2027-01-01
status: étape 4, objectifs à écrire
---

# Objectifs du chapitre « Trouver toutes les solutions : équations et inéquations » (3e)

## Reprendre ici

_Mis à jour le 2027-01-01._

- **État** : relevé en prod fait ; liste de 17 objectifs et paquets des 5 groupes validés par David le 2027-01-01.
- **Écrit** : les 23 modèles neufs, mergés (#4984), en brouillon en prod depuis le 2027-01-01 (`id` dans les JSON).
- **Publiés** : les 23, rangés (#4991), validés puis publiés par David le 2027-01-01.
- **Fichier des objectifs** : `scripts/objectifs/chapitres/3-equations.json` (17 objectifs, 64 modèles), simulation sans refus ; huit
  séries en double ôtées de `scripts/series/chapitres/3-equations.json`.
- **Prochaine action** : PR mergée → David écrit les objectifs, vérifier en base, puis étape 5 (retrait des huit séries).
- **En attente de David** : lancer `creer-objectifs-chapitre.ts --publier`, puis son accord pour le retrait des séries.
- **Pièges** : `2ab49a6f` mêle neuf variations très différentes, `9f9bddbd` six ; aucun modèle publié ne se découpe sur
  place. `f63c8200` et `77500c81` (séries « Graphiquement ») viennent du chapitre des fonctions linéaires, pris par une
  autre session : ne pas les modifier.
- **Worktree** : `../ubumaths-wt-objectifs-3e-equations` jusqu'au merge ; la suite se fait depuis le dépôt principal.

Démarche : skill `/objectifs-chapitre`. Pilote : [second degré de 1re spé](objectifs-chapitre-progress.md).

## Relevé en prod (2027-01-01)

- Un seul modèle de chapitre de 3e sur le sujet : `d5d46267-e9a6-4f60-97fe-01a31003d692`, en brouillon, aucune classe
  liée.
- 5 points du programme reliés, tous attendus : 3-014, 3-057, 3-015, 3-017, 3-048.

## Étape 1 : la liste (validée par David le 2027-01-01, telle quelle)

**Équations du premier degré**

1. Dire si un nombre est solution d'une équation
2. Résoudre une équation comme 3x + 5 = 11
3. Résoudre une équation comme 5x + 2 = 3x − 8

**Équations produit nul**

4. Résoudre une équation comme (x − 3)(2x + 5) = 0
5. Résoudre une équation qu'il faut d'abord factoriser
6. Choisir la première étape pour résoudre une équation

**Problèmes et équations**

7. Trouver l'équation qui traduit un problème (« Écrire » dans la première liste ; titre changé par David à l'étape 2)
8. Résoudre un problème à l'aide d'une équation
9. Écarter les solutions qui ne conviennent pas au problème

**Inéquations**

10. Dire si un nombre est solution d'une inéquation
11. Résoudre une inéquation comme 3x ⩾ 12
12. Représenter les solutions d'une inéquation sur une droite graduée
13. Résoudre graphiquement une inéquation comme 2x ⩾ 6
14. Résoudre un problème à l'aide d'une inéquation

**Conditions composées dans un programme**

15. Dire si une condition avec « et » ou « ou » est vraie
16. Trouver le résultat d'un programme avec une condition composée
17. Écrire un programme avec une condition composée

### Couverture du programme

- 3-015 : 4, 5, 6 ; 3-017 : 1, 9 ; 3-014 : 10, 11, 12, 14 ; 3-057 : 13 ; 3-048 : 15 à 17.
- Sans point relié : 2 (automatisme du BO de 3e) ; 3, 7, 8 (acquis de 4e, nécessaires pour les problèmes).
- Laissés à d'autres chapitres : x² = a (« Résoudre x² = a »), f(x) = 6 et f(x) ⩽ 6 sur un graphique (« Les fonctions
  linéaires »), boucle conditionnelle (« Résoudre x² = a »).

## Étape 2 : les deux paquets de chaque objectif

Aucun modèle publié n'est découpé ni modifié : les « Me tester » neufs se créent à côté. (vN = variation N, à partir de 0)

**Équations du premier degré : validé par David le 2027-01-01**, modèles de 4e et de 2de compris. 5 modèles à créer, 1 modèle de 2de repris.

1. Dire si un nombre est solution
   - M'entraîner : `fd20acd6` (calculer les deux membres, puis conclure), `20d08525` (4e, une solution parmi quatre nombres).
   - Me tester, rien à créer : `ee013e42` (2de), cocher les solutions d'une équation avec x² ; une ou deux sont justes.
2. Équation comme 3x + 5 = 11
   - M'entraîner : `53834a24` (4e, nombres positifs), `c81c5852` (4e, tous signes, quotients).
   - Me tester, à créer : 3x − 5 = 11, solution entière ou en fraction ; 7 − 2x = 15, un − devant x.
3. Équation comme 5x + 2 = 3x − 8
   - M'entraîner : `8c173562` (4e, que des +), `779ee55a` (4e, tous signes, puis parenthèses).
   - Me tester, à créer : 5x + 2 = 3x − 8 ; 2x − 3 = 7 − 4x, les x de signes contraires ; 3(x − 2) = x + 5, parenthèses.

Dans aucun paquet : `dcf060e6`, `e32c95b0` (ax + b = 0, couvert par `c81c5852`), `06360e4d`, `834c734f` et les autres modèles de
2de (solution à écrire sous la forme S = {…}, ou équations sans solution).

**Équations produit nul : validé par David le 2027-01-01**, modèles de 2de compris. 2 modèles à créer, 9 modèles de 2de repris.

4. Équation comme (x − 3)(2x + 5) = 0
   - M'entraîner : `ae04a28c`, `39ad8de0` (2de, avec coup de pouce).
   - Me tester, rien à créer, trois modèles de 2de : `ae04a28c` (deux parenthèses), `39ad8de0` (3x(x + 2) = 0, solution 0),
     `2296fd79` ((2x + 3)² = 0, une seule solution).
5. Factoriser d'abord
   - M'entraîner : `2ab49a6f` (neuf cas mélangés), `380089fb` (trouver des nombres), et le second modèle neuf.
   - Me tester : `5e610a7e` (2de, x² = 7x, 3x² + 5x = 0), `0ebf2e70` (2de, facteur commun entre parenthèses) ; à créer :
     9x² − 25 = 0 ; x² − 10x + 25 = 0, une seule solution.
6. Choisir la première étape
   - M'entraîner : `f5ba9615`.
   - Me tester, rien à créer, quatre modèles de 2de, mêmes cinq choix : `cfd0b806` (produit nul), `8b92bf98` (tout passer à
     gauche et factoriser), `a6f53308` (premier degré), `4f77166a` (développer d'abord). `c4c8fbe3` (x² = a) est écarté :
     chapitre suivant.

Un objectif prend un modèle entier, jamais une partie de ses variations : `2ab49a6f` ne va donc pas dans l'objectif 4.

**Problèmes et équations : validé par David le 2027-01-01**, modèles de 2de compris. 3 modèles à créer, 5 modèles de 2de repris.

7. Trouver l'équation qui traduit un problème (titre validé : l'élève choisit l'équation, il ne l'écrit pas)
   - M'entraîner : `7ce8bdcc` (4e, exprimer une quantité avec x), `5ffeba88` (2de, avec coup de pouce).
   - Me tester, rien à créer, trois modèles de 2de : `5ffeba88` (deux tarifs, deux cuves), `8e512f89` (total − x),
     `5d8fba4c` (périmètre, aire).
8. Résoudre un problème à l'aide d'une équation
   - M'entraîner : `bf8a9d2d` (4e et 3e, six problèmes), `5e2db3d1` (4e).
   - Me tester : `028d1bbc` (2de, deux tarifs, deux cuves), `1d8a686b` (2de, total − x) ; à créer : problème de longueurs
     (deux figures de même périmètre ; côté d'un carré augmenté, aire augmentée).
9. Écarter les solutions qui ne conviennent pas
   - M'entraîner : `8c9af3f0`, `f702d75c`.
   - Me tester : `f702d75c` (un côté serait nul) ; à créer : une solution négative ou nulle pour une longueur ou un âge ;
     une solution non entière pour un nombre de personnes ou d'objets.

Dans aucun paquet : `c178b28c` (2de, redit les tarifs et le rectangle).

**Inéquations : validé par David le 2027-01-01**, modèle de 2de compris. 7 modèles à créer, 1 modèle de 2de repris.

10. Dire si un nombre est solution
    - M'entraîner et Me tester, rien à créer : `22a1c796` (2de), cocher les solutions de ax + b < c parmi cinq nombres, dont la
      valeur limite.
11. Inéquation comme 3x ⩾ 12
    - M'entraîner : `bf0a07dc`, `24aff7b0`.
    - Me tester, à créer, réponse « x ⩾ 4 » : 3x ⩾ −12, le sens ne change pas ; −2x < 6, le sens change.
12. Droite graduée
    - M'entraîner, à créer : représenter x < 3, l'inéquation étant déjà résolue, avec coup de pouce.
    - Me tester : `06601c87` (résoudre, puis représenter).
13. Graphiquement
    - M'entraîner : `13b63bec`, `320f5ac7`.
    - Me tester, à créer : 2x ⩾ 6, droite qui monte ; −2x < 4, droite qui descend.
14. Problème
    - M'entraîner : `509369d6`.
    - Me tester, à créer : « au plus », le plus grand entier ; « au moins », le plus petit entier.

Dans aucun paquet : `0f81ff21`, `4e2c0359`, `cf796fab` (2de, réponse en intervalle, pas vu en 3e) ; `bd4416d6`, `74f01b71`, `ab668c94` (2de,
ax + b ⩽ c, au-delà du programme de 3e) ; `77500c81`, `f63c8200` (f(x) ⩽ k, chapitre des fonctions linéaires).

**Conditions composées dans un programme : validé par David le 2027-01-01.** 6 modèles à créer (23 en tout pour le
chapitre).

15. Condition avec « et » ou « ou »
    - M'entraîner : `6c9c9649` (4e, condition simple), `9f9bddbd` (six cas mélangés).
    - Me tester, à créer : cocher, parmi cinq nombres, ceux qui rendent la condition vraie ; un modèle « et », un modèle « ou ».
16. Résultat d'un programme
    - M'entraîner : `9f9bddbd`, `8b6f9e98` (4e, condition simple).
    - Me tester, à créer, en Scratch, réponse en nombre : un programme avec « et », un avec « ou ».
17. Écrire un programme
    - M'entraîner : `c3db6174` (4e, condition simple), `a63f24b7`.
    - Me tester, à créer, en blocs : condition « et » (multiple de 4 et plus petit que 30) ; condition « ou » (plus petit
      que 5 ou plus grand que 20).

## Étape 3 : les modèles neufs

- Cinq dossiers `scripts/questions/3e-objectifs-equations-<premier-degre|produit-nul|problemes|inequations|conditions>/`.
- Vus en local au format téléphone : les 52 variations, énoncé et correction. Joués, une réponse juste et une fausse : 21 modèles sur
  23 (la droite graduée par `droite.ts`). Pas joués : O17a et O17b (blocs à assembler), jugés par leurs specs seulement.
- Inéquations à borne fractionnaire : dénominateurs 3, 6, 7, 9 seulement, le juge refuse « x < 1,5 » pour 3/2.
- Hors du lot : au verso d'une flash-card, le bas d'une fraction est rogné (inscrit au registre des écarts).

Adresses de relecture (brouillons de 3e) :

- équations du premier degré et problèmes, 8 modèles : `https://www.chiph.re/dev/modeles?noeud=3~f4d9a099-6f97-4dcb-8cc9-a9eaa78d9db7&statut=draft`
- produit nul, 2 modèles : `https://www.chiph.re/dev/modeles?noeud=3~17987933-6e37-44f1-9b8b-05941722f52b&statut=draft`
- inéquations, 7 modèles : `https://www.chiph.re/dev/modeles?noeud=3~eab18112-d59d-4eec-9454-c9aec7404615&statut=draft`
- conditions composées, 6 modèles : `https://www.chiph.re/dev/modeles?noeud=3~195147df-81b9-4bc6-8470-6ebc4ad72174&statut=draft`
