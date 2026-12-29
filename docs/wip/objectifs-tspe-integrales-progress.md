---
title: Objectifs du chapitre « Calcul intégral » (Tle spé)
date: 2026-12-29
status: étape 4, objectifs à écrire par David
---

# Objectifs du chapitre « Mesurer une aire, mesurer une variation : le calcul intégral » (Tle spé)

## Reprendre ici

- **État** : étape 3 finie, les 60 modèles sont publiés (2026-12-29) ; étape 4 : fichier `T_SPE-integrales.json` des 32
  objectifs (86 modèles) écrit, simulation sans refus.
- **Prochaine action** : après l'écriture par David, vérifier en base (32 objectifs, 7 groupes, section « Les exercices », 0 modèle
  non publié), puis étape 5 (retrait des séries) et étape 6 (finir).
- **En attente de David** : lancer `creer-objectifs-chapitre.ts --fichier scripts/objectifs/chapitres/T_SPE-integrales.json
--publier` ; dire oui au retrait des dix séries en double (neuf Applications et « Interpréter en contexte · Problèmes » ; aucune
  n'est rattachée ailleurs ni liée à une classe), puis `retirer-series-remplacees.ts`, même fichier, `--publier`.
- **Pièges** : beaucoup de modèles servent aussi à la Terminale complémentaire (lot `tcomp-integration`), ne pas les modifier
  sur place ; `2c643669`, `2bab4895`, `cbf68747`, `caa5cd6f` et `ef513335` n'ont que le niveau `T_COMP`.
- **Worktree** : aucun une fois la PR du fichier mergée.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre pour ce sujet en Tle spé : `4ecf0a50-e202-435a-8f9a-262997142fb0`, en brouillon, aucune classe
  liée, 36 séries, aucun objectif, aucun document. `9fc8063d` est celui de la Terminale complémentaire.
- 30 points du programme : 23 attendus, 7 approfondissements.
- Six sections, dont « Les exercices » (`e9e5ebbd`). Seules les deux séries de préparation sont rangées dans une section.
- Les primitives, formes composées comprises, ont leurs objectifs dans le chapitre des équations différentielles, vu avant.

## Étape 1 : la liste (validée par David le 2026-12-29, telle quelle)

**Intégrale et aire**

1. Calculer une intégrale à partir de l'aire d'une figure simple
2. Calculer une intégrale à partir d'aires quand la fonction change de signe
3. Estimer graphiquement une intégrale
4. Trouver le signe d'une intégrale

**Calculer une intégrale avec une primitive**

5. Calculer l'intégrale d'un polynôme
6. Calculer l'intégrale d'une fonction qui contient 1/x, 1/xⁿ ou 1/√x
7. Calculer l'intégrale d'une fonction qui contient eˣ, sin x ou cos x
8. Calculer l'intégrale d'une fonction composée, comme u′eᵘ ou u′/u

**Propriétés de l'intégrale**

9. Calculer l'intégrale d'une somme de fonctions à partir d'intégrales connues
10. Calculer une intégrale à partir d'intégrales de la même fonction sur d'autres intervalles
11. Trouver la dérivée d'une fonction définie par une intégrale
12. Trouver les variations d'une fonction définie par une intégrale

**Intégrer un produit**

13. Choisir entre une primitive directe et une intégration par parties
14. Choisir u et v′ pour une intégration par parties
15. Calculer l'intégrale d'un produit comme xeˣ ou x cos x
16. Calculer l'intégrale d'une fonction qui contient ln x

**Inégalités et suites d'intégrales**

17. Comparer deux intégrales
18. Encadrer une intégrale à partir d'un encadrement de la fonction
19. Majorer ou minorer une intégrale à l'aide d'une autre fonction
20. Trouver le sens de variation d'une suite d'intégrales
21. Trouver la limite d'une suite d'intégrales
22. Trouver une relation de récurrence entre deux intégrales d'une suite
23. Calculer un terme d'une suite d'intégrales à partir d'une relation de récurrence

**Calculer une aire**

24. Écrire une aire à l'aide d'intégrales
25. Calculer l'aire entre une courbe et l'axe des abscisses
26. Calculer l'aire entre deux courbes dont la position relative est connue
27. Calculer l'aire entre deux courbes dont il faut trouver la position relative

**Valeur moyenne et problèmes**

28. Calculer la valeur moyenne d'une fonction
29. Estimer graphiquement une valeur moyenne
30. Encadrer une valeur moyenne
31. Calculer une grandeur à l'aide d'une intégrale dans une situation concrète
32. Calculer une grandeur moyenne dans une situation concrète

### Points du programme

| Objectifs | Points (TSPE-) |
| --------- | -------------- |
| 1         | 475            |
| 2         | 479            |
| 3         | 485            |
| 4, 17     | 481            |
| 5 à 8     | 477, 487       |
| 9         | 480            |
| 10        | 482            |
| 11, 12    | 476            |
| 13 à 16   | 484, 488       |
| 18        | 608            |
| 19        | 489            |
| 20 à 23   | 491            |
| 24, 25    | 475, 479       |
| 26, 27    | 490            |
| 28        | 483            |
| 29        | 486            |
| 30        | 609            |
| 31        | 492            |
| 32        | 493            |

- Attendus sans objectif : 478 (existence de primitives), un théorème, donc une question de cours ; 494 et 495, deux
  démonstrations, dont les séries restent.
- Approfondissements, donc jamais objectifs : 496 (suites adjacentes), 497 (encadrement de Hₙ), 498, 610, 611 (rectangles,
  milieux, trapèzes), 499 (Monte-Carlo), 500 (Brouncker). Leurs séries restent.
- Sans modèle publié qui les travaille directement : 22 et 27. Le 21 n'a qu'une question de méthode.

## Étape 2 : les deux paquets

(vN = variation N, à partir de v0.) Un objectif prend un modèle **entier**.

**Intégrale et aire : validé par David le 2026-12-29.** 9 modèles à créer.

1. Calculer une intégrale à partir de l'aire d'une figure simple
   - M'entraîner : `6ed907d7`.
   - Me tester, à créer, courbe donnée : trapèze (tiré de v2 ; l'erreur : ne prendre qu'une hauteur) ; figure à découper en
     rectangle et triangle (tiré de v3).
2. Calculer une intégrale à partir d'aires quand la fonction change de signe
   - M'entraîner : `a32e6d38` (sa v1 demande l'aire, pas l'intégrale).
   - Me tester, à créer : deux triangles de part et d'autre de l'axe, aires à calculer (tiré de v0) ; trois domaines dont les
     aires sont données. L'erreur dans les deux : tout additionner.
3. Estimer graphiquement une intégrale
   - M'entraîner : `affbbde3`.
   - Me tester, à créer, quatre valeurs proposées : un carreau vaut 1 unité d'aire ; un carreau n'en vaut pas 1 (l'erreur :
     compter les carreaux).
4. Trouver le signe d'une intégrale
   - M'entraîner : `74da1cd6` (sa v1 compare deux intégrales) ; et le modèle neuf « courbe ».
   - Me tester, à créer, même consigne et mêmes choix (positive, négative, nulle) : expression de signe constant, bornes
     dans l'ordre croissant, comme ∫ de 0 à 1 de (x² − x) ; bornes dans l'ordre décroissant ; courbe d'une fonction qui change
     de signe, aires à comparer.

`6ed907d7`, `a32e6d38` et `affbbde3` servent aussi à des séries de Tle complémentaires : repris tels quels. Écarté : `2378be0c`,
questions de cours.

**Calculer une intégrale avec une primitive : validé par David le 2026-12-29**, reprise de `cbf68747` comprise. 9 modèles à créer, 18 en tout. Valeur exacte
demandée partout.

5. Calculer l'intégrale d'un polynôme
   - M'entraîner : `cbf68747` (F donnée, calculer F(b) − F(a)) ; et le modèle neuf de « Me tester ».
   - Me tester, à créer : polynôme de degré 2 ou 3, borne du bas négative (l'erreur : le signe de F(a)).
6. Calculer l'intégrale d'une fonction qui contient 1/x, 1/xⁿ ou 1/√x
   - M'entraîner : les trois modèles neufs de « Me tester », avec le coup de pouce.
   - Me tester, à créer, chacun dans une somme : a/x (l'erreur : ln 1 pris égal à 1) ; a/xⁿ avec n ≥ 2 (le signe) ; a/√x (le
     facteur 2).
7. Calculer l'intégrale d'une fonction qui contient eˣ, sin x ou cos x
   - M'entraîner : `1093da29` ; et le modèle neuf « eˣ ».
   - Me tester, à créer : a eˣ + bx + c, borne du bas 0 (l'erreur : e⁰ pris égal à 0) ; a cos x + b sin x (le signe de la
     primitive de sin x, et cos 0).
8. Calculer l'intégrale d'une fonction composée
   - M'entraîner : `b52c53d8`.
   - Me tester, à créer, facteur à ajuster : u′eᵘ, comme xe^(x²) ; u′/u, comme x/(x² + 1) ; u′uⁿ ou u′/u², comme
     x(x² + 1)³.

`cbf68747` n'a que le niveau Tle complémentaires (déjà dans des séries du chapitre) ; `b52c53d8` a les deux, `1093da29` n'a que la
Tle spé. Tous repris tels quels. `b52c53d8` mêle les formes (v0 et v5 : polynômes, v2 : a/x, v1, v3, v4 et v6 : composées) : il ne
sert qu'à l'objectif 8. Développer un produit avant d'intégrer est déjà testé au chapitre des équations différentielles.

**Propriétés de l'intégrale : validé par David le 2026-12-29.** 7 modèles à créer, 25 en tout.

9. Calculer l'intégrale d'une somme de fonctions à partir d'intégrales connues
   - M'entraîner : `e68152f7`.
   - Me tester, à créer : kf + mg (tiré de v0) ; kf + c, avec c constante (tiré de v2 ; l'erreur : compter c au lieu de
     c(b − a)).
10. Calculer une intégrale à partir d'intégrales de la même fonction sur d'autres intervalles
    - M'entraîner : `3b396d9c`.
    - Me tester, à créer : intégrale du grand intervalle connue, donc une soustraction (tiré de v1) ; une des intégrales
      données avec les bornes dans l'ordre décroissant (l'erreur : le signe).
11. Trouver la dérivée d'une fonction définie par une intégrale
    - M'entraîner : `95ee8348`.
    - Me tester, à créer : F(x) = ∫ de a à x de f(t) dt, où l'on ne sait pas écrire de primitive de f ; donner F′(x) (les
      erreurs : f′(x), f(x) − f(a)).
12. Trouver les variations d'une fonction définie par une intégrale
    - M'entraîner : `5e702745` (sa v1 demande F(a)) ; et le modèle neuf « courbe ».
    - Me tester, à créer : f donnée par son expression, signe à étudier ; f donnée par sa courbe (l'erreur : lire les
      variations de f au lieu de son signe).

`3b396d9c`, `95ee8348` et `5e702745` servent aussi à des séries de Tle complémentaires : repris tels quels. Écarté : `a497be81`,
questions de cours. x en borne du bas, comme ∫ de x à 3, n'est pas testé : le programme ne cite que ∫ de a à x.

**Intégrer un produit : validé par David le 2026-12-29.** 8 modèles à créer, 33 en tout.

13. Choisir entre une primitive directe et une intégration par parties
    - M'entraîner : les deux modèles neufs de « Me tester », avec le coup de pouce.
    - Me tester, à créer, même consigne et mêmes trois choix (reconnaître une forme composée ; développer, puis intégrer chaque
      terme ; intégrer par parties) : l'intégration par parties convient, comme xeˣ, x cos x ou x ln x ; une primitive directe
      convient, comme xe^(x²), (ln x)/x ou x(x² + 1).
14. Choisir u et v′ pour une intégration par parties
    - M'entraîner : `1bd91c5b` (sa v4 est un cas sans intégration par parties).
    - Me tester, à créer : polynôme fois eˣ, cos x ou sin x (l'erreur : dériver l'exponentielle) ; fonction qui contient ln x,
      ln x seul compris (l'erreur : u = 1 et v′ = ln x).
15. Calculer l'intégrale d'un produit comme xeˣ ou x cos x
    - M'entraîner : `fc2ea212` (v0, v3, v4, v5).
    - Me tester, à créer, sans nommer la méthode : (ax + b)e^(kx) ; (ax + b) cos x ou (ax + b) sin x.
16. Calculer l'intégrale d'une fonction qui contient ln x
    - M'entraîner : `fc2ea212` (v1, v2, v6).
    - Me tester, à créer, sans nommer la méthode : ln x seul, ou k ln x ; xⁿ ln x.

`1bd91c5b` et `fc2ea212` n'ont que la Tle spé ; repris tels quels. Un modèle se prend entier : `fc2ea212` sert donc à
l'entraînement de 15 et de 16, avec les deux familles mêlées. Écarté : `b4554528`, questions de cours sur la formule.

**Inégalités et suites d'intégrales : validé par David le 2026-12-29.** 13 modèles à créer, 46 en tout.

17. Comparer deux intégrales
    - M'entraîner : `74da1cd6` (sa v1 ; les autres portent sur le signe) ; et les deux modèles neufs de « Me tester ».
    - Me tester, à créer, même consigne et mêmes choix : bornes dans l'ordre croissant, sur [0 ; 1] ou au-delà de 1, comme x² et
      x³ (l'erreur : croire que x³ ⩾ x² partout) ; bornes dans l'ordre décroissant (l'erreur : garder le sens de l'inégalité).
18. Encadrer une intégrale à partir d'un encadrement de la fonction
    - M'entraîner : `dd0ee69a`.
    - Me tester, à créer : m ⩽ f(x) ⩽ M donné (l'erreur : oublier de multiplier par b − a) ; f monotone donnée par son
      expression, m et M à trouver.
19. Majorer ou minorer une intégrale à l'aide d'une autre fonction
    - M'entraîner : `fafe2d94`.
    - Me tester, à créer : inégalité entre les deux fonctions donnée, à intégrer ; encadrement d'un facteur donné, à multiplier
      d'abord, comme 1 ⩽ eˣ ⩽ e pour encadrer ∫ de 0 à 1 de xⁿeˣ.
20. Trouver le sens de variation d'une suite d'intégrales
    - M'entraîner : `6035aa61` (v1, v4) et `cdfcedb6` (v0).
    - Me tester, à créer, mêmes choix (croissante, décroissante, ni l'un ni l'autre) : n dans la fonction, comme xⁿ/(1 + x) ;
      n dans une borne, comme ∫ de 0 à n.
21. Trouver la limite d'une suite d'intégrales
    - M'entraîner : `cdfcedb6` (v1) ; et les deux modèles neufs de « Me tester ».
    - Me tester, à créer : intégrale à encadrer, encadrement donné ; intégrale qui se calcule en fonction de n, comme ∫ de 1 à n
      de 1/x² (limite non nulle).
22. Trouver une relation de récurrence entre deux intégrales d'une suite
    - M'entraîner : `cdfcedb6` (v2) ; et les deux modèles neufs de « Me tester ».
    - Me tester, à créer, égalité à compléter : par une intégration par parties, comme I(n+1) = e − (n + 1)I(n) ; en ajoutant
      les deux intégrales, comme J(n) + J(n+1) = 1/(n + 1).
23. Calculer un terme d'une suite d'intégrales à partir d'une relation de récurrence
    - M'entraîner : `6035aa61` (v2, v3).
    - Me tester, à créer : relation donnée, premier terme à calculer (les erreurs : le rang décalé, le premier terme faux).

`dd0ee69a` sert aussi à des séries de Tle complémentaires : repris tel quel. `6035aa61` et `cdfcedb6`, de Tle spé seule, mêlent
plusieurs objectifs : ils servent à l'entraînement de chacun. Écartés : `caa5cd6f` (valeur exacte ou estimation : aucun objectif de
la liste ne le demande) et `a4fab858` (encadrement de Hₙ : approfondissement).

**Calculer une aire : validé par David le 2026-12-29**, reprise de `2bab4895` et `2c643669` comprise. 7 modèles à créer, 53 en tout.

24. Écrire une aire à l'aide d'intégrales
    - M'entraîner : `2bab4895`.
    - Me tester, à créer, figure donnée, quatre expressions proposées : courbe et axe des abscisses, f change de signe (l'erreur :
      une seule intégrale) ; deux courbes qui se croisent dans l'intervalle.
25. Calculer l'aire entre une courbe et l'axe des abscisses
    - M'entraîner : `2c643669` (f toujours positive ; v4 en cm²) ; et le modèle neuf « signe ».
    - Me tester, à créer : f négative ou qui change de signe, zéro à trouver (l'erreur : donner l'intégrale) ; aire en cm², unités
      des axes différentes de 1 cm.
26. Calculer l'aire entre deux courbes dont la position relative est connue
    - M'entraîner : `164edf6b`.
    - Me tester, à créer : la courbe du dessus est donnée (les erreurs : l'ordre de la soustraction, la parenthèse oubliée).
27. Calculer l'aire entre deux courbes dont il faut trouver la position relative
    - M'entraîner : les deux modèles neufs de « Me tester », avec le coup de pouce.
    - Me tester, à créer, sans figure : domaine fermé entre deux courbes, points d'intersection à trouver ; intervalle donné,
      courbes qui se croisent à l'intérieur, donc deux intégrales.

`2bab4895` et `2c643669` n'ont que le niveau Tle complémentaires (déjà dans des séries du chapitre) ; `164edf6b` a les deux. Tous
repris tels quels.

**Valeur moyenne et problèmes : validé par David le 2026-12-29**, reprise de `ef513335` comprise. 7 modèles à créer, 60 en tout.

28. Calculer la valeur moyenne d'une fonction
    - M'entraîner : `76843d15`.
    - Me tester, à créer : borne du bas non nulle (les erreurs : oublier de diviser par b − a, diviser par b, prendre la moyenne
      de f(a) et f(b)).
29. Estimer graphiquement une valeur moyenne
    - M'entraîner : `b9d542d5`.
    - Me tester, à créer, quatre valeurs proposées : courbe et quadrillage (les erreurs : donner l'intégrale, prendre le milieu
      entre le minimum et le maximum).
30. Encadrer une valeur moyenne
    - M'entraîner : `7a0b795c` (f croissante seulement) ; et le modèle neuf « non monotone ».
    - Me tester, à créer : f monotone donnée par son expression, décroissante comprise ; f non monotone, donnée par sa courbe ou
      ses variations (l'erreur : prendre f(a) et f(b)).
31. Calculer une grandeur à l'aide d'une intégrale dans une situation concrète
    - M'entraîner : `f26151ff`, `ef513335`.
    - Me tester, à créer, sans donner l'intégrale à écrire : quantité accumulée, comme une distance à partir d'une vitesse ;
      quantité finale à partir d'une quantité initiale et d'une vitesse de variation (l'erreur : oublier la quantité initiale).
32. Calculer une grandeur moyenne dans une situation concrète
    - M'entraîner : `298e2335`, `ef513335`.
    - Me tester, à créer : température, concentration ou vitesse moyenne entre deux instants, le premier non nul.

`ef513335` n'a que le niveau Tle complémentaires (déjà dans une série du chapitre) ; il mêle grandeurs (v0, v2, v4) et moyennes
(v1, v3), donc il sert à 31 et à 32. Les autres ont les deux niveaux. Tous repris tels quels. Écartés : `c537dba8` et `3e7d47c6`,
questions de cours.

## Étape 3 : les modèles (2026-12-29)

- 60 modèles, 154 variations, générés par `docs/wip/questions/objectifs-tspe-integrales/g1.py` à `g7.py` (`./tour.sh <n> <dossier>`).
- Specs vertes, formules et courbes sans problème. Énoncé de chaque variation vu au format iPhone en base locale ; largeur des
  corrections mesurée sur 8 tirages par modèle, aucune coupée.
- Trouvé en relisant, specs vertes : `-n+1` attendu au lieu de `-(n+1)` (O22a, k = 1). Vu à l'écran : propositions à plusieurs
  intégrales coupées à droite (O24), donc une formule `$…$` par intégrale ; corrections en étapes courtes.
- Rangement : O18, O24 et O25 vont sur « Intégrale et aire > aire algébrique », le nœud de leurs points (608, 475, 479) ; le script
  refuse un modèle posé ailleurs que sur le nœud de son point ou sur sa notion.

## Relecture des 60 brouillons

`https://www.chiph.re/dev/modeles?statut=draft&noeud=T_SPE~<notion>` (aucun autre brouillon mêlé, relevé du 2026-12-29) :

- Calcul d'intégrales, 35 : `83a394d1-ba60-4dcc-82b5-642908b88925`
- Intégrale et aire, 17 : `7edbe90f-eb83-4186-9014-8a8f2fbddd84`
- Valeur moyenne, 5 : `933094d2-56ef-4c43-9658-18b9e9294354`
- Fonction intégrale, 3 : `40a5df0a-110f-43f1-b046-3eb898c7c3d7`
