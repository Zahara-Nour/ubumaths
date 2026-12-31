---
title: Objectifs de « Choisir la bonne écriture : développer et factoriser » (3e)
date: 2026-12-31
status: en cours
---

# Objectifs du chapitre « Choisir la bonne écriture : développer et factoriser » (3e)

## Reprendre ici

_Mis à jour le 2026-12-31._

- **État** : étapes 1 à 3 faites ; les 43 modèles neufs sont en brouillon en prod, rangés et tagués (PR #4950 mergée,
  migration `20261231132055` appliquée et vérifiée en base : 43 rangés, 37 tags).
- **Prochaine action** : une fois les modèles publiés et la PR du fichier d'objectifs mergée, simuler
  `creer-objectifs-chapitre.ts --fichier scripts/objectifs/chapitres/3-calcul-litteral.json` ; David le lance avec
  `--publier`. Puis étape 5 : les 7 séries de `seriesRemplacees`, à soumettre à David avant tout retrait.
- **En attente de David** : la publication des 43 modèles (relecture validée le 2026-12-31, simulation verte, 0 refus).
- **Pièges** : `93a5f7a9` et `77b82211` mêlent des variations très différentes, `962da675` et `dbab36af` aussi ; aucun
  modèle publié ne se découpe sur place. `59ab65d6` (Sophie Germain) est un prolongement : jamais un objectif.
- **Worktree** : `../ubumaths-wt-objectifs-3e-calcul-litteral`, branche `feat/objectifs-3e-calcul-litteral-chapitre`.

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

**Développer : validé par David le 2026-12-31.** 8 modèles à créer.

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

**Factoriser : validé par David le 2026-12-31**, modèles de 2de compris. 8 modèles à créer, 4 modèles de 2de repris.

11. Facteur commun
    - M'entraîner : `2120ce5f` (4e), `c86f2b5e`, `50b73c29`, `dcaabf69`.
    - Me tester, à créer : 6x² − 9x ; (x + 3)(2x − 1) + (x + 3)(x + 5) ; (2x − 1)(x + 4) − (2x − 1)(3x − 2), signes après
      le − ; (x + 2)² + (x + 2)(3x − 1), carré ; (x + 3)(2x + 5) + (x + 3), le 1 oublié.
12. Différence de deux carrés
    - M'entraîner : `ff8082bd`, `ff9bb2fb`.
    - Me tester, à créer : un modèle, 9x² − 25 et 16 − 9x² en variations.
13. Expression comme x² + 6x + 9
    - M'entraîner : `eef988e6`, `60720d45`.
    - Me tester, à créer : factoriser 9x² + 12x + 4 ou x² − 10x + 25 (variations) ; cocher, parmi quatre expressions, celles
      qui sont le carré d'une somme ou d'une différence (piège : x² + 6x + 4).
14. Choisir la méthode
    - M'entraîner : `70b88da1`, `1ea30a49` (2de).
    - Me tester, rien à créer, les quatre modèles de 2de, mêmes quatre choix : `3db7c66c` (facteur commun), `449c5001`
      (deux carrés ; v1 est (x + 2)² − 9), `d8ff76a3` (carré), `36952adc` (aucune).

Dans aucun paquet : `0bac8c02` (carte), `1708007c` (vrai ou faux de cours), `d7f2568a`, `11607586`, `dac2e771` (4e, plus
simples que `2120ce5f`), `59ab65d6` (prolongement).

**Utiliser le calcul littéral : validé par David le 2026-12-31**, modèles de 2de compris. 8 modèles à créer, 2 modèles de 2de repris.

15. Écriture la plus pratique pour calculer une valeur (aucun modèle de 3e ; ceux de 2de écrivent f(x), pas encore vu)
    - M'entraîner et Me tester, mêmes trois modèles à créer (choisir l'écriture, puis calculer) : A = (x − 3)(x + 5)
      = x² + 2x − 15 pour x = 0 ; la même pour x = 3 ; B = x² + 3x = x(x + 3) pour x = 97.
16. Calculer sans calculatrice
    - M'entraîner : `ea76da91` (la décomposition est donnée), `b3f6aaf8`.
    - Me tester, à créer, sans donner la décomposition : 103² ou 98² ; 52 × 48 ; 27² − 23².
17. Exprimer une aire
    - M'entraîner : `8def23f0`, `b3df9a4b`.
    - Me tester, à créer, avec figure : rectangle dont on retire un carré, aire développée et réduite ; carré de côté x
      dont on retire un carré de côté 3, aire factorisée.
18. Deux programmes de calcul
    - M'entraîner : `bfbd40fc`.
    - Me tester, rien à créer, deux modèles de 2de : `50c173cb` (les deux expressions, puis oui ou non), `e86789c7` (égaux
      pour un nombre essayé, mais pas toujours).

**Variables dans un programme : validé par David le 2026-12-31**, modèles de 4e compris. 7 modèles à créer (43 en tout pour le chapitre).

19. Valeur d'une variable à la fin
    - M'entraîner : `20cb9b55` (4e, une variable) et le premier modèle neuf.
    - Me tester, à créer, en Scratch : deux variables modifiées l'une après l'autre ; une boucle qui modifie deux
      variables ; un échange de valeurs, réussi ou raté.
20. Résultat en fonction de x
    - M'entraîner : `15dd2a0f` (4e), `793d322e` (nombres fixes).
    - Me tester, à créer, réponse développée et réduite : y = x + a, puis y × y, puis − b ; deux variables, puis leur produit.
21. Écrire un programme avec deux variables
    - M'entraîner : `01109f75` (4e, une variable), `dbab36af`, `a0b27395`.
    - Me tester, à créer, en blocs : deux variables calculées à partir du nombre choisi, afficher leur produit ; deux
      variables qui évoluent dans une boucle (deux tirelires), afficher les deux.

Dans aucun paquet : `962da675` : quatre variations sur sept font trouver le nombre à saisir (Thalès, équation, produit nul,
Pythagore) ; les trois autres restent dans la série Algorithmes si elle est gardée.

## Étape 3 : les 43 modèles neufs (écrits le 2026-12-31)

Cinq dossiers `scripts/questions/3e-objectifs-calcul-litteral-<groupe>/` : `reduire` (12), `developper` (8),
`factoriser` (8), `utiliser` (8), `variables` (7). Générateur : `docs/wip/questions/objectifs-3e-calcul-litteral/modeles.py`
(ne plus le relancer une fois les `id` écrits). Les titres finissent par « (3e) » : les mêmes existent en 2de.

Contrôles : specs vertes sur les 43 ; simulation de création contre la prod sans homonyme ; écritures équivalentes
sondées ; figures sans problème sur 300 tirages ; 41 modèles joués à l'écran d'un téléphone (une réponse juste, une
fausse). Les deux programmes à écrire en blocs (O21) : énoncé et espace de blocs vus, mais **pas de programme assemblé à
l'écran** ; leur correction n'est vérifiée que par les specs. Une seule variation par modèle a été regardée.

Choix de rédaction :

- O3 : « Réduis l'expression ; si ce n'est pas possible, recopie-la », pour que l'élève ait quelque chose à écrire.
- O4 : un quotient encore simplifiable (8x/6) est « partiel », avec un message, pas juste. O4c demande « un seul quotient,
  sans développer ».
- O21 : le site ne juge que ce que le programme affiche ; un programme sans variable reste accepté.

Brouillons créés par David le 2026-12-31. Relecture :

- calcul littéral (36) : `https://www.chiph.re/dev/modeles?noeud=3~ce9818ba-e994-4b63-bd17-80833260506d&statut=draft`
- variables (7) : `https://www.chiph.re/dev/modeles?noeud=3~506c3771-9751-41eb-9608-6a318fc7c280&statut=draft`
