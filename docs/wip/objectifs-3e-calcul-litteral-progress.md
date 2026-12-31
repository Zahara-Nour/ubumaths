---
title: Objectifs de « Choisir la bonne écriture : développer et factoriser » (3e)
date: 2026-12-31
status: en cours
---

# Objectifs du chapitre « Choisir la bonne écriture : développer et factoriser » (3e)

## Reprendre ici

_Mis à jour le 2026-12-31._

- **État** : étape 1 finie (21 objectifs validés) ; étape 2 en cours, groupe 1 validé, groupe « Développer » proposé.
- **Prochaine action** : étape 2, proposer les deux paquets groupe par groupe.
- **En attente de David** : les paquets du groupe « Développer ».
- **Pièges** : `93a5f7a9` et `77b82211` mêlent des variations très différentes, `962da675` et `dbab36af` aussi ; aucun
  modèle publié ne se découpe sur place. `59ab65d6` (Sophie Germain) est un prolongement : jamais un objectif.
- **Worktree** : `../ubumaths-wt-objectifs-3e-calcul-litteral`, branche `feat/objectifs-3e-calcul-litteral`.

Démarche : skill `/objectifs-chapitre`. Pilote : [second degré de 1re spé](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-31)

- Un seul modèle de chapitre de 3e sur le sujet : `c2d943de-210c-49bc-9565-bb0b4ef21d4c`, en brouillon, aucune classe
  liée.
- 7 points du programme reliés, tous attendus : 3-011, 3-012, 3-013, 3-054, 3-016, 3-058, 3-047.

## Étape 1 : la liste (validée par David le 2026-12-31, telle quelle)

**Réduire une expression**

1. Dire si une expression est une somme ou un produit
2. Réduire un produit
3. Réduire une somme
4. Simplifier un quotient avec des lettres
5. Écrire l'opposé d'une expression sans parenthèses
6. Supprimer les parenthèses dans une somme ou une différence, puis réduire

**Développer**

7. Développer un produit de deux parenthèses
8. Développer le carré d'une somme ou d'une différence
9. Développer un produit comme (x + 5)(x − 5)
10. Développer et réduire une expression qui contient plusieurs termes

**Factoriser**

11. Factoriser avec un facteur commun
12. Factoriser une différence de deux carrés
13. Factoriser une expression comme x² + 6x + 9
14. Choisir la méthode pour factoriser une expression

**Utiliser le calcul littéral**

15. Choisir l'écriture la plus pratique pour calculer la valeur d'une expression
16. Calculer sans calculatrice avec une identité remarquable
17. Exprimer une aire en fonction de x
18. Dire si deux programmes de calcul donnent toujours le même résultat

**Variables dans un programme**

19. Trouver la valeur d'une variable à la fin d'un programme
20. Écrire en fonction de x le résultat d'un programme
21. Écrire un programme avec deux variables

### Couverture du programme

- 3-012 : 2, 4 ; 3-011 : 5, 6 ; 3-013 : 7, 10 ; 3-016 : 8, 9, 16 ; 3-054 : 11, 14 ; 3-058 : 12, 13, 14, 16 ; 3-047 : 19 à 21.
- Sans point relié : 1 (automatisme du BO de 3e) ; 3 (acquis de 5e et 4e, nécessaire partout) ; 15, 17, 18 (emplois du
  calcul littéral ; 15 porte le titre du chapitre).
- Laissés à d'autres chapitres : équation produit nul (« Trouver toutes les solutions »), nombres pairs et impairs (4e).

## Étape 2 : les deux paquets de chaque objectif

Aucun modèle publié n'est découpé ni modifié : les « Me tester » sont des modèles neufs, à côté. (vN = variation N,
comptée à partir de 0)

**Réduire une expression : validé par David le 2026-12-31**, modèles de 5e compris. 12 modèles à créer.

1. Somme ou produit
   - M'entraîner : `ee9256c0`, `39f4bee0` (tous deux de 5e ; le premier est déjà dans une Préparation du chapitre).
   - Me tester, à créer : cocher les produits parmi cinq expressions ((x + 3)(x − 2), (x + 3)², 5 − (x + 1)(x + 2)…).
2. Réduire un produit
   - M'entraîner : `93a5f7a9`.
   - Me tester, à créer : 3x² × (−2x) ; −4ab × 2b, deux lettres ; (−3x)².
3. Réduire une somme
   - M'entraîner : `77b82211`, `378f7535` (5e).
   - Me tester, à créer, même énoncé « Réduis, si c'est possible » : 5x² − 3x + 2 − x² + 7x ; 3x² + 4x (rien à regrouper).
4. Simplifier un quotient
   - M'entraîner : `9282919f` (nombres fixes) et le premier modèle neuf.
   - Me tester, à créer : 8x²/(6x) ; 15x/(10x²), la lettre reste en bas ; 6(x + 2)/9, facteur entre parenthèses.
5. Opposé sans parenthèses
   - M'entraîner : `aeb86af9`, `843c3186`.
   - Me tester, à créer : un modèle, −(5 − 4x) et −(2x² − 3x + 1) en variations.
6. Supprimer les parenthèses, puis réduire
   - M'entraîner : `c32ebff9`.
   - Me tester, à créer : 3x − (2x − 5) ; 4x + (2 − x) − (3x − 5), un + et un − à la suite.

Dans aucun paquet : `df63e462`, `cd6f36e3` (vrai ou faux de cours), `08a3f943` (5e, couvert par `93a5f7a9`),
`34e569e7` (2de).

**Développer : proposé le 2026-12-31.** 8 modèles à créer.

7. Produit de deux parenthèses
   - M'entraîner : `62528060` (tableau), `1703620c` (que des +), `9fefb94c` (tous signes).
   - Me tester, à créer : (2x + 3)(x + 5) ; (3x − 2)(4 − x), signes moins et termes dans un autre ordre.
8. Carré d'une somme ou d'une différence
   - M'entraîner : `66de03a6`, `18e2afca`.
   - Me tester, à créer : (3x + 2)² ; (2x − 5)².
9. Produit comme (x + 5)(x − 5)
   - M'entraîner : `a6a6c491`, `32cf5766`.
   - Me tester, à créer : un modèle, (3x + 5)(3x − 5) et (5 − 3x)(5 + 3x) en variations.
10. Développer et réduire
    - M'entraîner : `152d379c`, `47c6c1b7`, `8c291e87`.
    - Me tester, à créer : 4x + (x + 3)(2x − 5) ; 7 − (2x − 1)(x + 3), un − devant le produit ;
      (x + 4)² − (x − 2)(x + 2).

Dans aucun paquet : `2c1401ae`, `e5c75a82` (cartes de cours), `7017fb8b`, `9480a395` (vrai ou faux de cours), `839cc34b`
(nombres fixes, reste dans la série Méthodes).
