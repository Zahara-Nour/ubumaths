---
title: Objectifs de « Choisir la bonne écriture : le calcul algébrique » (2de)
date: 2026-12-29
status: en cours
---

# Objectifs du chapitre « Choisir la bonne écriture : le calcul algébrique » (2de)

## Reprendre ici

_Mis à jour le 2026-12-30._

- **État** : étapes 1 et 2 validées par David le 2026-12-29. Étape 3 : les 96 modèles neufs sont écrits, six dossiers
  `scripts/questions/2de-objectifs-calcul-algebrique-<groupe>/` (puissances 21, racines 16, fractions 16, developper 16,
  formules 17, python 10), créés par les scripts `docs/wip/questions/objectifs-2de-calcul-algebrique/g1.py` à `g6.py`.
- **Essai fait en base locale** (2026-12-29) : 96 modèles joués, une réponse juste et une fausse, bien jugés ; 213
  variations photographiées au format téléphone, débordements mesurés sur toutes ; une cinquantaine regardées une à une.
- **PR #4858 mergée** (2026-12-29) : les 96 modèles sont sur `main`. **Brouillons créés en prod par David** le 2026-12-30,
  ids écrits dans les 96 fichiers.
- **Rangement fait en prod** le 2026-12-30 (PR #4864, `db:migrate` joué) : 96 nœuds et 96 points vérifiés, tous en brouillon.
- **Relecture** : les 96 modèles validés par David le 2026-12-30, aucun « À revoir ». Simulation de publication : 96 passent.
- **Publiés** par David le 2026-12-30 (96/96, statuts relus en base).
- **Étape 4** : `scripts/objectifs/chapitres/2-calcul-algebrique.json` généré depuis ce journal, 35 objectifs, simulation
  en prod « prêt à écrire », les 96 modèles neufs tous utilisés.
- **35 objectifs écrits en prod** par David le 2026-12-30 (PR #4868), relus en base.
- **Prochaine action** : avec l'accord de David, il lance le retrait des 11 séries ; puis les ôter de
  `scripts/series/chapitres/2-calcul-algebrique.json`, simuler `creer-series-chapitre.ts`, et étape 6 (clôture).
  Deux modèles quitteraient le chapitre : `9882dc64` et `304f7238`, hors de tous les paquets.
- **En attente de David** : son accord sur les 11 séries de `seriesRemplacees` (8 Applications, 2 Problèmes, et
  « Variables et affectations en Python · Algorithmes » : aucun autre chapitre n'a retiré d'Algorithmes). Puis, avec `!` :
  `pnpm tsx scripts/objectifs/retirer-series-remplacees.ts --fichier scripts/objectifs/chapitres/2-calcul-algebrique.json --publier`
- **Pièges** : `(a + b + c)²`, `(a + b)³` et la première puissance qui dépasse un seuil sont des approfondissements :
  jamais des objectifs. Aucun modèle publié ne se découpe ni ne se modifie. Le modèle neuf « quotient de deux racines »
  (n° 9) va dans les deux paquets. `bfbd40fc` (n° 31) est classé en 3e seulement : pris avec l'accord de David.
  Les modèles ont leur id : **ne plus lancer les `gN.py`** (l'id serait effacé), corriger dans le JSON.
  `exactReduced` accepte l'énoncé recopié. `√A/√6` pour `√(A/6)` est refusé par le moteur (V442) : consigne « avec une
  seule racine carrée » dans `O28d`.
  Contrôles du lot : `verifier.ts` (specs, tirages), `entiers.ts` (réponse entière là où l'on demande une fraction),
  `gestes.ts` (« pas factorisable », programme Python), à côté des `gN.py`.
- **Worktree** : retiré après le merge de la PR de l'étape 4 ; en ouvrir un pour l'étape 5 si un fichier change.

Démarche : skill `/objectifs-chapitre`. Pilote : [second degré de 1re spé](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre de 2de sur le sujet : `b84ee4d9-a6f8-4549-992a-9708bfeb47f4`, en brouillon, aucune classe
  liée, 27 séries.
- 23 points du programme reliés, dont 3 approfondissements (2-283, 2-284, 2-285).

## Étape 1 : la liste (validée par David le 2026-12-29, telle quelle)

**Puissances**

1. Calculer la valeur d'une puissance
2. Donner le signe d'une puissance
3. Écrire un calcul sous la forme d'une seule puissance
4. Calculer la puissance d'un produit ou d'un quotient
5. Réduire une expression littérale avec des puissances
6. Calculer avec des puissances de 10 et donner le résultat en écriture scientifique
7. Traduire un préfixe (kilo, micro, nano…) par une puissance de 10

**Racines carrées**

8. Dire si la racine carrée d'un nombre existe
9. Calculer un produit, un quotient ou un carré avec des racines carrées
10. Simplifier la racine carrée d'un carré
11. Écrire une racine carrée avec le plus petit nombre possible sous la racine
12. Réduire une somme de racines carrées
13. Développer une expression avec des racines carrées
14. Écrire un quotient sans racine carrée au dénominateur

**Fractions et quotients**

15. Additionner et soustraire des fractions
16. Multiplier et diviser des fractions
17. Calculer une expression avec des fractions en respectant les priorités
18. Reconnaître deux écritures d'un même quotient
19. Écrire une expression littérale en un seul quotient
20. Résoudre un problème avec des fractions

**Développer et factoriser**

21. Écrire l'opposé d'une expression sans parenthèses
22. Développer le carré d'une somme ou d'une différence
23. Développer et réduire une expression
24. Factoriser une expression
25. Choisir la méthode pour factoriser une expression

**Formules et choix de l'écriture**

26. Calculer la valeur d'une expression pour un nombre donné
27. Calculer une grandeur avec une formule
28. Exprimer une grandeur d'une formule en fonction des autres
29. Exprimer y en fonction de x dans une relation comme 2x + 3y = 6
30. Choisir l'écriture la plus pratique pour répondre à une question
31. Dire si deux programmes de calcul donnent toujours le même résultat

**Variables en Python**

32. Donner le type d'une variable
33. Trouver la valeur d'une variable après une suite d'instructions
34. Écrire une formule en Python
35. Écrire une suite d'instructions en Python

### Couverture du programme

- 2-260, 2-270 : 1 à 7 ; 2-261, 2-271 : 8, 9, 11 à 14 ; 2-423 : 10 ; 2-272 : 15 à 17, 20 ; 2-489 : 18 ;
  2-262 : 19, 21 à 26 ; 2-496 : 27 ; 2-273 : 28 ; 2-274 : 29 ; 2-275 : 30, 31.
- 2-218, 2-223 : 32 ; 2-219, 2-220 : 33 ; 2-225 : 34 ; 2-224, 2-414 : 35.
- Sans objectif : 2-282 (démonstration, la série « Démonstrations » reste) et les 3 approfondissements.
- N° 14 : pas nommé par le programme, qui demande seulement des calculs avec des racines carrées.

## Étape 2 : les deux paquets de chaque objectif

Les modèles de 2de servent aussi aux séries Bilan du chapitre, et presque tous mêlent plusieurs types de question : rien
n'est découpé sur place, les « Me tester » sont des modèles neufs, à côté. (vN = variation N)

**Puissances : validé par David le 2026-12-29.** 21 modèles à créer.

1. Valeur d'une puissance
   - M'entraîner : `8fb1a23a`, `f8736002`, `747d5773`, `fbb2d0da`.
   - Me tester, à créer : base négative, avec ou sans parenthèses ((−3)⁴, −3⁴) ; exposant négatif ; exposant 0 ;
     calcul avec priorités (5 − 2 × (−3)²).
2. Signe d'une puissance
   - M'entraîner : `f6d63dfa`.
   - Me tester, à créer : cocher les nombres négatifs parmi cinq (parenthèses ou non, exposant pair, impair, négatif).
3. Une seule puissance
   - M'entraîner : `634b55b8`, `a1ae1558`, `17f3dfcd`, `206df04e`, `fa0dd978`.
   - Me tester, à créer : produit et quotient avec un exposant négatif ; puissance de puissance ; même exposant et bases
     différentes (2⁴ × 5⁴) ; base cachée (8² × 4³ en puissance de 2).
4. Puissance d'un produit ou d'un quotient
   - M'entraîner : `04b1cc7f`, `73514cdb`.
   - Me tester, à créer : produit avec un signe ((−3x)²) ; produit avec une puissance ((2x³)²) ; quotient ((x/3)²) ;
     fraction à exposant négatif ((2/3)⁻²).
5. Réduire une expression littérale
   - M'entraîner : `777c5d31`.
   - Me tester, à créer : (3x²)² × 2x⁻¹ ; quotient à deux lettres ; exposants avec n (2ⁿ⁺³ / 2ⁿ⁻¹).
6. Puissances de 10 et écriture scientifique
   - M'entraîner : `0369c9ac`, `a80f1a52`.
   - Me tester, à créer : écriture scientifique d'un nombre décimal, grand ou petit ; produit, premier nombre à ramener
     sous 10 ; quotient, premier nombre à ramener au-dessus de 1.
7. Préfixes
   - M'entraîner : `204ac445`.
   - Me tester, à créer : du préfixe à la puissance (4 μm = 4 × 10⁻⁶ m) ; de la puissance au préfixe (choix).

Dans aucun paquet : `fab2680b` (mêle trois objectifs), `2158a2fc` (déjà couvert par `17f3dfcd`), `62694d9b` (énigmes).

**Racines carrées : validé par David le 2026-12-29.** 16 modèles à créer.

8. La racine carrée existe-t-elle
   - M'entraîner : `516273a4`.
   - Me tester, à créer : cocher les nombres qui existent parmi cinq (√(−5), √((−5)²), √(−5²), √(3 − π), −√5).
9. Produit, quotient, carré
   - M'entraîner : `4c79b893`, `5ddd58db`, `0d2edda7`, et le modèle neuf « quotient » (aucun modèle n'en a).
   - Me tester, à créer : carré ((3√5)²) ; produit (√2 × √18) ; quotient (√50 / √2).
10. Racine carrée d'un carré
    - M'entraîner : `37ef27bc`.
    - Me tester, à créer : √((−7)²) ; √((1 − √2)²) ; √((x − 3)²) sachant x < 3.
11. Le plus petit nombre possible sous la racine
    - M'entraîner : `b1e27739`, `498d6d3e`.
    - Me tester, à créer : √72 (plusieurs carrés possibles) ; 5√12 (nombre déjà devant).
12. Réduire une somme
    - M'entraîner : `f57c0a5a`.
    - Me tester, à créer : 3√8 − √50 (racines à réduire d'abord) ; 4√5 + 3 − √5 (un terme ne se regroupe pas).
13. Développer
    - M'entraîner : `db1834a6`.
    - Me tester, à créer : √3(2 + √3) ; (3 − √5)² ; (2 + √3)(4 − √3), et (√7 − 2)(√7 + 2) en variation.
14. Sans racine carrée au dénominateur
    - M'entraîner : `96ede34c`, `674a756e`.
    - Me tester, à créer : 6/√3, avec simplification ; 5/(2√3). 1/(√5 − 2) reste dans « M'entraîner » seulement.

Dans aucun paquet : `9408c663` (carte de cours), `efd6bdb4` (démonstration).

**Fractions et quotients : validé par David le 2026-12-29.** 16 modèles à créer.

15. Additionner et soustraire
    - M'entraîner : `aece0612`.
    - Me tester, à créer : 5/6 − 3/4 ; 2 − 5/7 (un entier et une fraction).
16. Multiplier et diviser
    - M'entraîner : `3e4a8f6c`, `7b4a0268`.
    - Me tester, à créer : produit à simplifier (14/15 × 25/21) ; quotient de deux fractions ; quotient avec un entier
      (3/4 ÷ 5, 6 ÷ 2/5).
17. Priorités
    - M'entraîner : `a5f9a809`.
    - Me tester, à créer : 1/2 − 3/4 × 2/5 ; (1/2 + 1/3) ÷ 5/4 ; fraction à étages.
18. Deux écritures d'un même quotient
    - M'entraîner : `36a37542`, `29b31405`.
    - Me tester, à créer, « Coche les écritures égales à … » : 3x/4 ; −x/5 (place du signe) ; quotient à étages.
19. Un seul quotient
    - M'entraîner : `f3665dda`, `d7064d62`, `33d8874a`.
    - Me tester, à créer : 3 + 2/(x + 1) ; 3/x − 2/(x + 1) ; (2/x) ÷ (6/x²).
20. Problème avec des fractions
    - M'entraîner : `502e4f97`, `46b95c39`.
    - Me tester, à créer, dans d'autres situations : deux parts du même tout ; une part de ce qui reste.

Dans aucun paquet : `3614ae45` (carte de cours) ; `9882dc64` (entier + fraction plus petite que 1, encadrement : c'est
l'objet du chapitre « nombres réels »).

**Développer et factoriser : validé par David le 2026-12-29.** 16 modèles à créer.

21. Opposé sans parenthèses
    - M'entraîner : `34e569e7`.
    - Me tester, à créer : −(5 − 3x), −(2x² − 3x + 1).
22. Carré d'une somme ou d'une différence
    - M'entraîner : `85f6e96e`, `288c2bf0`, `1338da34`, `6909bfde`, `a1f649aa`.
    - Me tester, à créer : (3x + 2)² ; (2x − 5)² ; coefficient en fraction ((x/2 − 3)²).
23. Développer et réduire
    - M'entraîner : `9c51a729`, `33eb676e`.
    - Me tester, à créer : (x + 3)(2x − 5) + 4x ; 5 − (2x − 1)² (signe moins devant) ; (x + 2)² − (x − 3)(x + 3).
24. Factoriser, même énoncé partout (« Factorise, si c'est possible »)
    - M'entraîner : `d1648508`.
    - Me tester, à créer : 6x² − 4x ; (x + 1)(2x − 3) − (x + 1)(x + 5) ; 9x² − 25 ; x² − 10x + 25 ; x² + 9 (impossible).
25. Choisir la méthode pour factoriser
    - M'entraîner : `1ea30a49`.
    - Me tester, à créer, mêmes quatre choix : facteur commun ; différence de deux carrés ; carré d'une somme ou d'une
      différence ; aucune des trois.

Dans aucun paquet : `5aeb9eb4` (carte de cours), `f44a9209` et `f5cc8558` (approfondissements), `2aa118c4` (une variation
sur (a + b + c)²).

**Formules et choix de l'écriture : validé par David le 2026-12-29.** 17 modèles à créer.

26. Valeur d'une expression
    - M'entraîner : `3c235b93`.
    - Me tester, à créer : 2x² − 3x + 1 pour x = −3 ; pour une fraction ; pour x = √3.
27. Grandeur avec une formule
    - M'entraîner : `c1c9cfc3`.
    - Me tester, à créer, avec d'autres formules : un carré et un coefficient ; un quotient ; une unité à convertir avant.
28. Grandeur en fonction des autres
    - M'entraîner : `ec690625`, `0b4fdef6`.
    - Me tester, à créer : produit (h dans V = abh) ; lettre au dénominateur (t dans v = d/t) ; somme et produit
      (b dans P = 2(a + b)) ; carré (r dans S = πr²).
29. y en fonction de x
    - M'entraîner : `d7aa3f33`.
    - Me tester, à créer : 2x + 3y = 6 ; 5x − 2y = 8 (coefficient de y négatif).
30. Écriture la plus pratique
    - M'entraîner : `6f01d6c8`, `610a25fb`.
    - Me tester, à créer, les deux écritures données, choix puis résultat : calculer f(0) ; résoudre f(x) = 0 ; résoudre
      f(x) = c, où c est le terme constant.
31. Deux programmes de calcul
    - M'entraîner : `bfbd40fc` (classé en 3e seulement, déjà dans la série Problèmes de ce chapitre).
    - Me tester, à créer : programmes toujours égaux ou non, à justifier par les deux expressions ; programmes égaux pour
      le nombre essayé, mais pas toujours.

Dans aucun paquet : `304f7238` (somme d'inverses, au-delà des « cas simples » du programme).

**Variables en Python : validé par David le 2026-12-29.** 10 modèles à créer (96 en tout pour le chapitre).

32. Type d'une variable
    - M'entraîner : `b7785962`, `b3db9b3c`.
    - Me tester, à créer, mêmes quatre choix (entier, flottant, chaîne, booléen) : après un calcul (`x = 6 / 2`) ; après
      des guillemets ou une comparaison (`x = "12"`, `x = 3 < 5`) ; type à choisir pour une situation.
33. Valeur après une suite d'instructions
    - M'entraîner : `1bb39e2d`, `bfdb42c0`.
    - Me tester, à créer : une variable modifiée à partir d'elle-même (`x = 2 * x + 1`) ; une valeur écrasée (échange de
      deux variables, réussi ou raté) ; en langage naturel, avec la flèche.
34. Formule en Python
    - M'entraîner : `c84a1b13`, `3f4c0e5f`.
    - Me tester, à créer, code écrit par l'élève : parenthèses et quotient ; puissance (`**`) et produits.
35. Suite d'instructions en Python
    - M'entraîner : `9d41aaa0`, `3f4c0e5f`.
    - Me tester, à créer, code écrit par l'élève : traduire un programme de calcul ; traduire une situation.

Dans aucun paquet : `bcc687bb` et `3cacefc5` (seuil, approfondissement).
