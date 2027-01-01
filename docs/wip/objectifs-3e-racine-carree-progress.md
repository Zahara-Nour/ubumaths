---
title: Objectifs de « Résoudre x² = a : racine carrée et fonction carré » (3e)
date: 2027-01-01
status: en cours
---

# Objectifs du chapitre « Résoudre x² = a : racine carrée et fonction carré » (3e)

## Reprendre ici

- **État** : 28 modèles relus et validés par David le 2027-01-01, sans correction ; fichier des 19 objectifs écrit
  (`scripts/objectifs/chapitres/3-racine-carree.json`), 5 séries en double ôtées du fichier des séries.
- **Prochaine action** : publication vérifiée → simulation des objectifs à 0 refus, David lance `--publier`, vérifier en base,
  puis étape 5 (retrait des 5 séries : accord de David pas encore demandé) et étape 6.
- **En attente de David** : publier les quatre dossiers (`publier-lot.ts --publier`).
- **Pièges** : la courbe (`7407f328`) et la résolution graphique (`8cb2cdfd`) servent aussi dans une série de 2de : ne pas
  les découper sur place. L'extraction de racines carrées est un prolongement du programme : pas d'objectif.
- **Worktree** : `../ubumaths-wt-objectifs-3e-racine-carree`, branche `feat/objectifs-3e-racine-carree-fichier`.

Démarche : skill `/objectifs-chapitre`.

## Relevé en prod (2027-01-01)

- Un seul modèle de chapitre sur ce sujet en 3e : `4cdc72a5-0938-48ea-93f0-d570232dfb8b`, en brouillon, aucune classe liée,
  aucun document. Section « Les exercices » présente.
- 5 points du programme, tous attendus : 3-008, 3-053, 3-009, 3-046, 3-049. Aucun n'est dans un autre chapitre.
- 13 séries : [`3-racine-carree.json`](../../scripts/series/chapitres/3-racine-carree.json).

## Étape 1 : la liste (validée par David le 2027-01-01, telle quelle)

**Équation x² = a**

1. Donner le nombre de solutions d'une équation du type x² = a
2. Résoudre une équation du type x² = a
3. Donner une valeur approchée des solutions d'une équation du type x² = a
4. Choisir la première étape pour résoudre une équation avec x²
5. Résoudre une équation qui se ramène à x² = a

**Fonction carré**

6. Calculer l'image d'un nombre par la fonction carré
7. Reconnaître la courbe de la fonction carré
8. Dire si un point est sur la courbe de la fonction carré
9. Placer des points de la courbe de la fonction carré
10. Résoudre graphiquement une équation du type x² = a

**Problèmes avec la racine carrée**

11. Choisir le calcul qui donne une longueur
12. Calculer le côté d'un carré ou le rayon d'un disque dont on connaît l'aire
13. Calculer une longueur dans un triangle rectangle
14. Utiliser une formule qui contient un carré
15. Résoudre un problème en plusieurs étapes avec une racine carrée

**Boucle « répéter jusqu'à ce que »**

16. Trouver le résultat d'un programme avec une boucle « répéter jusqu'à ce que »
17. Trouver combien de fois une boucle « répéter jusqu'à ce que » est exécutée
18. Choisir la condition d'arrêt d'une boucle
19. Écrire un programme avec une boucle « répéter jusqu'à ce que »

### Points du programme

| Objectifs | Points (3-) |
| --------- | ----------- |
| 1 à 5     | 008         |
| 6 à 9     | 046         |
| 10        | 053         |
| 11 à 15   | 009         |
| 16 à 19   | 049         |

Laissés de côté :

- approcher √a par balayage : prolongement du programme (« algorithmes d'extraction de racines carrées »). Les modèles
  existants peuvent servir d'entraînement aux n° 16 et 18 ;
- définition et encadrement de la racine carrée : points de 4e (4-019, 4-020), déjà dans la Préparation ;
- règles de calcul sur les racines carrées : 2de (2-261).

## Étape 2 : les deux paquets

Les modèles neufs vont dans les deux paquets ; leur coup de pouce n'est vu que dans « M'entraîner ».

**Équation x² = a : validé par David le 2027-01-01.** 5 modèles à créer, 5 repris de 2de.

1. Nombre de solutions
   - M'entraîner : `f60a19d4`, et le modèle neuf.
   - Me tester, à créer : O1a, associer quatre équations à « aucune », « une seule », « deux » (x² = 7, x² = 0, x² = −9,
     x² = 1/4).
2. x² = a
   - M'entraîner et Me tester, repris de 2de : `db6c7a1b` (carré parfait ou quotient de carrés), `66a4eee1` (a n'est pas un
     carré, valeurs exactes), `bc48e3aa` (a négatif ou nul).
3. Valeurs approchées des solutions
   - M'entraîner et Me tester, à créer : O3a, x² = 7, les deux solutions arrondies au dixième (erreurs : solution négative
     oubliée, troncature, moitié).
4. Première étape
   - M'entraîner : `f398f591`, `3ba04fe9` (étapes à ranger), et les trois modèles neufs.
   - Me tester, à créer, même énoncé et mêmes quatre choix (ajouter un nombre, soustraire un nombre, diviser par un nombre,
     chercher les nombres qui ont ce carré) : O4a, x² − 5 = 11 ou x² + 5 = 21 ; O4b, 3x² = 48 ; O4c, x² = 16.
5. Se ramener à x² = a
   - M'entraîner : `3806ee3d`, et les deux modèles repris.
   - Me tester, repris de 2de : `d91dd44b` (3x² − 12 = 0, deux solutions), `94cf0030` (aucune solution, ou 0 seul).

Sans `3` dans leurs niveaux : `db6c7a1b`, `66a4eee1`, `bc48e3aa`, `d91dd44b`, `94cf0030` (2de ; questions, coups de pouce et
corrections lus, du niveau de 3e).

Écartés : `6b58ade5` ((x − c)² = k, 2de) ; `ac9579d6` (2de, mêle tout) ; `1e08c2d2` et `88362fd6` (cours, restent dans la
série « Cours »).

**Fonction carré : validé par David le 2027-01-01.** 7 modèles à créer.

6. Image d'un nombre
   - M'entraîner : les deux modèles neufs.
   - Me tester, à créer : O6a, un entier négatif (f(−7) ; erreurs : −49, −14) ; O6b, une fraction ou un décimal (f(3/4),
     f(0,3) ; erreurs : 9/4, 0,9).
7. Reconnaître la courbe
   - M'entraîner et Me tester, à créer : O7a, quatre courbes numérotées dans un repère, choisir celle de la fonction carré
     (les autres : −x², x² + c, une droite).
8. Point sur la courbe
   - M'entraîner et Me tester, à créer : O8a, cocher, parmi cinq points, ceux qui sont sur la courbe ((−3 ; 9) et
     (0,5 ; 0,25), mais ni (4 ; 8), ni (9 ; 3), ni (−2 ; −4)).
9. Placer des points
   - M'entraîner : `b66aef33`, `4aaa75c0`, et le modèle neuf.
   - Me tester, à créer : O9a, calculer les images puis placer quatre points de la courbe, abscisses négatives comprises.
10. Résoudre graphiquement
    - M'entraîner : `ed48ea34`, `8cb2cdfd`, et les trois modèles de « Me tester ».
    - Me tester : O10a, à créer, x² = 4 (erreurs : solution négative oubliée, lire l'image de 4) ; O10b, à créer, a négatif
      ou nul ; `c86cc8ab`, existant, valeurs approchées lues sur la courbe.

Écartés : `7407f328` (mêle 6, 7 et 8, et sert en 2de ; reste dans le Bilan) ; `71e6890c` (2de, avec la fonction cube) ;
`37f39db3` (2de, antécédents de x² + c) ; `30483b6a` (vrai ou faux, reste dans la série « Cours »).

**Problèmes avec la racine carrée : validé par David le 2027-01-01.** 10 modèles à créer.

11. Choisir le calcul
    - M'entraîner : `ec7a6b9d`, et les deux modèles neufs.
    - Me tester, à créer, même question (« Quel calcul donne cette longueur ? ») : O11a, à partir d'une aire, carré ou
      disque (erreurs : diviser par 4, diviser par π après la racine) ; O11b, dans un triangle rectangle, hypoténuse ou
      côté de l'angle droit (erreurs : ajouter au lieu de soustraire, racine oubliée).
12. Côté d'un carré, rayon d'un disque
    - M'entraîner : `70449b92`, et les deux modèles neufs.
    - Me tester, à créer : O12a, côté d'un carré, valeur exacte ; O12b, rayon d'un disque, arrondi au dixième.
13. Triangle rectangle
    - M'entraîner : `b14419e7`, `ca10d441` (4e), et les deux modèles neufs.
    - Me tester, à créer, en situation : O13a, l'hypoténuse (diagonale d'un terrain) ; O13b, un côté de l'angle droit
      (câble, rampe).
14. Formule avec un carré
    - M'entraîner et Me tester, à créer, l'inconnue est sous le carré : O14a, un coefficient (d = 5t² ; erreur : prendre la
      racine avant de diviser) ; O14b, un quotient (distance de freinage d = v²/200 ; erreur : diviser au lieu de multiplier).
15. Plusieurs étapes
    - M'entraîner : `88052bb9`, `d9eb247d`, `9fa43ab4`, et les deux modèles neufs.
    - Me tester, à créer : O15a, la racine carrée puis un calcul (aire d'un carré → longueur de la clôture) ; O15b, un
      calcul puis la racine carrée (carré de même aire qu'un rectangle, ou d'aire triple).

Sans `3` dans ses niveaux : `ca10d441` (4e).

**Boucle « répéter jusqu'à ce que » : validé par David le 2027-01-01.** 6 modèles à créer.

16. Résultat d'un programme
    - M'entraîner : `4ce8eb3c`, `0e696da4` (balayage), et les deux modèles neufs.
    - Me tester, à créer, même question (« Que dit le programme à la fin ? ») : O16a, une variable, ajoutée ou multipliée à
      chaque tour (erreurs : un tour de moins, un tour de trop, le seuil) ; O16b, deux variables qui changent dans la
      boucle (erreurs : donner l'autre variable, un tour de moins).
17. Nombre de tours
    - M'entraîner et Me tester, à créer : O17a, la boucle ajoute ou retire toujours le même nombre (erreurs : un tour de
      moins, un tour de trop, la valeur de la variable).
18. Condition d'arrêt
    - M'entraîner : `ee0bb30c` (balayage), et le modèle neuf.
    - Me tester, à créer : O18a, une situation (épargne, population), choisir la condition (erreurs : condition contraire,
      égalité jamais atteinte, mauvaise variable).
19. Écrire un programme (blocs)
    - M'entraîner : `ee87b7b1`, et les deux modèles neufs.
    - Me tester, à créer : O19a, afficher la valeur atteinte ; O19b, compter les tours avec une variable de plus.

`4ce8eb3c` mêle les n° 16 et 17 : pour s'entraîner seulement.

**Total : 28 modèles à créer** (5, 7, 10 et 6).

## Étape 3 : les modèles (2027-01-01)

- Quatre dossiers : `scripts/questions/3e-objectifs-racine-carree-{equation,fonction,problemes,boucles}/` (5, 7, 10 et 6), générés par
  `docs/wip/questions/objectifs-3e-racine-carree/g1.py` à `g4.py`. Une fois les `id` écrits, ne plus relancer ces scripts.
- Specs vertes, sonde des courbes et des écritures sans refus, simulation verte contre la prod.
- En base locale, largeur de téléphone : chaque variation vue une fois ; 26 modèles joués (une réponse juste, une fausse), bien jugés.
- **Non joués** : O19a et O19b (écrire un programme) : `essai-du-lot.ts` ne sait pas assembler des blocs. Seules les specs les jugent.

## Relecture (ouverte le 2027-01-01)

- équation (5) : `https://www.chiph.re/dev/modeles?noeud=3~56e495a5-ffa7-4a4e-a950-b59d7acbfb15&statut=draft`
- fonction carré (7) : `https://www.chiph.re/dev/modeles?noeud=3~fef2a93e-22b4-48b3-9dd4-2bd1b043e9dc&statut=draft`
- problèmes (10) : `https://www.chiph.re/dev/modeles?noeud=3~3a66f13e-8bcd-4388-9eca-3a9fb794c7e1&statut=draft`
- boucles (6) : `https://www.chiph.re/dev/modeles?noeud=3~04da83a6-8fb2-4896-b4ae-834eade061c1&statut=draft`
