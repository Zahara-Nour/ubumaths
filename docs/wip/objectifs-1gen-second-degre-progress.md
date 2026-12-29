---
title: Objectifs de « Trouver un sommet : les fonctions du second degré » (1re générale)
date: 2026-12-29
status: en cours
---

# Objectifs du chapitre « Trouver un sommet : les fonctions du second degré » (1re générale)

## Reprendre ici

_Mis à jour le 2026-12-29._

- **État** : 19 objectifs en prod (#4847), 8 séries en double retirées en prod (#4850), tout le 2026-12-29. Décision de David
  le même jour sur les questions hors programme des séries gardées (variations réellement tirées) : Bilan « La parabole »,
  2 questions remplacées et 2 variations écartées ; « Vrai ou Faux » retiré du Cours « Racines » et du Bilan « Racines et signe ».
- **Prochaine action** : option `--retoucher <ids>` de `creer-series-chapitre.ts` écrite (146 tests, essai d'écriture local vert,
  simulation prod conforme). Avant la PR, corriger la revue : (1) refuser `--retoucher=…`, option répétée, argument orphelin ;
  (2) au plan, titres des modèles retirés, réglages avant → après, ancienne composition imprimée avant l'`update` ;
  (3) nombre d'évaluations qui utilisent la série. Puis PR, merge, commande `--publier` à David, contrôle en base, étape 6
  (aperçu, `objectifs-lots.md`, archivage). Séries : `eab98147…`, `59af6454…`, `aaeb7f45…` (ids entiers dans le fichier).
- **En attente de David** : rien avant la commande `--publier`.
- **Pièges** : ni discriminant, ni formule du sommet, ni forme canonique (hors programme de 1re générale) ; presque
  tous les modèles servent aussi en 1re spé ou en 2de : créer à côté, jamais découper sur place.
- **Worktree / branche** : `../ubumaths-wt-objectifs-1gen-second-degre`, `feat/objectifs-1gen-second-degre-retouche` (sans PR).

Démarche : skill `/objectifs-chapitre`. Pilote : [second degré de 1re spé](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre de 1re générale : `3c92b11e-8268-4bf6-9442-74ea904980f0`, en brouillon, aucune classe
  liée, aucun document, aucun objectif, 18 séries : 2 Préparation, 4 Cours, 2 Méthodes, 6 Applications, 2 Problèmes,
  2 Bilans. (« Le modèle quadratique », `f74e72c8`, est celui des classes de 1re spé.)
- 11 points du programme, tous attendus, aucun approfondissement.

## Étape 1 : la liste (validée par David le 2026-12-29, telle quelle)

**La parabole**

1. Dire si une parabole est tournée vers le haut ou vers le bas à partir de son expression
2. Associer une parabole à son expression
3. Choisir une démarche pour trouver l'axe de symétrie d'une parabole
4. Trouver l'axe de symétrie d'une parabole
5. Calculer les coordonnées du sommet d'une parabole

**Variations, maximum et minimum**

6. Lire sur une parabole le maximum ou le minimum, et dire où il est atteint
7. Trouver le maximum ou le minimum d'une fonction du second degré, et dire où il est atteint
8. Dresser le tableau de variations d'une fonction du second degré
9. Trouver le maximum et le minimum d'une fonction du second degré sur un intervalle

**Racines et signe**

10. Vérifier qu'un nombre est une racine
11. Lire les racines sur une parabole
12. Donner les racines d'une expression factorisée
13. Écrire l'expression d'une fonction du second degré dont on connaît les racines
14. Dresser le tableau de signes d'une expression factorisée du second degré
15. Résoudre une inéquation avec une expression factorisée du second degré
16. Lire le signe d'une fonction sur sa courbe

**Problèmes**

17. Trouver quand une grandeur est maximale, et combien elle vaut alors
18. Trouver quand une grandeur est positive
19. Calculer une largeur ou une hauteur sur une arche ou un pont en forme de parabole

### Points du programme

| Objectifs | Points (1GEN-)    |
| --------- | ----------------- |
| 1, 2      | 022, 024          |
| 3 à 5     | 025, 052, 053     |
| 6 à 9     | 025, 054          |
| 10 à 13   | 023, 026          |
| 14, 15    | 027, 055          |
| 16        | 062 (automatisme) |
| 17 à 19   | situations du BO  |

N° 9 et 13 vont un peu plus loin que la lettre du programme, mais les séries du chapitre les travaillent déjà.

## Étape 2 : les paquets

(v0 = première variation.) Les modèles rangés en 1re spé ne se prennent que si leur correction n'utilise ni −b/2a, ni
discriminant, ni forme canonique. Écartés pour cela : `d11efc55` (−b/2a), `56b1803f` (−b/2a et forme canonique).

**La parabole : validé par David le 2026-12-29**, emploi des quatre modèles de 1re spé compris. 13 modèles à créer.

1. Sens de la parabole
   - M'entraîner : `129067e4`.
   - Me tester, **2 à créer** : forme développée aux termes dans le désordre (5 + 3x − 2x²) ; forme factorisée avec un
     facteur u − x, où le signe écrit devant trompe.
2. Associer une parabole à son expression
   - M'entraîner : `7efa9e79`.
   - Me tester : `9ce5a432` (forme factorisée → courbe) et `a022bfd1` (courbe → expression), rangés en 1re spé ;
     **2 à créer** : ax² (l'ouverture), ax² + c.
3. Choisir une démarche pour l'axe
   - M'entraîner : `8f3ef970`, `266baf84`.
   - Me tester, **3 à créer**, mêmes quatre choix partout : ax² + c ; forme factorisée ; forme développée.
4. Trouver l'axe
   - M'entraîner : `f81b8735`, `f95f05a0` ; **1 à créer** : deux points de la parabole de même ordonnée.
   - Me tester, **3 à créer**, sans dire la méthode : ax² + c ; forme factorisée ; forme développée.
5. Coordonnées du sommet
   - M'entraîner : `493adeb4`, `f95f05a0`, `36a36831` (lire le sommet, rangé en 1re spé).
   - Me tester : `4811709b` (forme factorisée, rangé en 1re spé, corrigé par le milieu des racines) ; **2 à créer** :
     ax² + c ; forme développée, corrigée en résolvant f(x) = c.

**Variations, maximum et minimum : validé par David le 2026-12-29.** 11 modèles à créer. Écartés, corrigés par −b/2a
ou par la dérivée : `1acb6d47`, `0113c53d`, `f900ea05`, `abfd598a`, `75f3e718` ; forme canonique : `bad55d02`, `280940f3`.

6. Lire le maximum ou le minimum sur une parabole
   - M'entraîner : `39154ac5` (rangé en 2de ; une variation sur trois montre une autre courbe qu'une parabole).
   - Me tester, **1 à créer** : maximum ou minimum, sa valeur, où il est atteint.
7. Trouver le maximum ou le minimum
   - M'entraîner, **1 à créer** : pas à pas depuis la forme factorisée (racines, milieu, image, maximum ou minimum).
   - Me tester, **3 à créer** : ax² + c ; forme factorisée ; forme développée.
8. Tableau de variations
   - M'entraîner : `e539088a` ; **1 à créer** : forme développée, en résolvant d'abord f(x) = c.
   - Me tester, **2 à créer** : forme factorisée ; forme développée.
9. Maximum et minimum sur un intervalle
   - M'entraîner, **1 à créer** : tableau de variations donné.
   - Me tester, **2 à créer**, depuis la forme factorisée : sommet dans l'intervalle ; sommet hors de l'intervalle.

**Racines et signe : validé par David le 2026-12-29**, emploi des 14 modèles de 1re spé compris. 4 modèles à créer. 14 modèles repris sont rangés en 1re spé
seulement (marqués °) : corrections lues, sans discriminant. Écartés : `727e5fda`, `5f62fc66`, `871f2439`, `387f3f10`
(discriminant) ; `389d8354`, `568c7bee` (forme développée) ; `18e26873` (mêle calcul et lecture graphique).

10. Vérifier qu'un nombre est une racine
    - M'entraîner : `a0089728`° (oui ou non), `3f082a4a`°.
    - Me tester : `3f082a4a`° (calculer l'image, puis conclure).
11. Lire les racines sur une parabole
    - M'entraîner et Me tester : `eae2ff6a`°.
12. Racines d'une expression factorisée
    - M'entraîner : `1b1a6d7b`, `6a01a4af`°.
    - Me tester : `6a01a4af`° (nombre devant), `0cc05711`° (x en facteur), `d3c75a28`° (coefficient dans une parenthèse).
13. Écrire l'expression connaissant les racines
    - M'entraîner : `aab8e41c`, `b9675c75`°, `21832e24`° (racines lues sur la parabole).
    - Me tester : `cbc2cb44`° (coefficient donné), `fc5fdb76`° (un point donné).
14. Tableau de signes d'une expression factorisée
    - M'entraîner : `e34f863d` (les étapes), `82e40d16`.
    - Me tester : `368d766b`°, `f02e95e1`° (facteur u − x).
15. Inéquation avec une expression factorisée
    - M'entraîner : `afe51ac4` ; **1 à créer** : pas à pas (racines, tableau de signes, solutions).
    - Me tester, **3 à créer**, même énoncé : solutions à l'extérieur, inégalité stricte ; solutions entre les racines,
      inégalité large ; facteur u − x.
16. Lire le signe sur une courbe
    - M'entraîner : `33dffa7a`, `5397c20f`.
    - Me tester : `ae55173a`° (tableau de signes), `ada3007d`° (f(x) ≥ 0).

Défaut relevé : `e34f863d` (1re générale) propose « son discriminant Δ » comme mauvais choix et en parle dans sa
correction, alors que la notion n'est pas au programme.

**Problèmes : validé par David le 2026-12-29.** 6 modèles à créer (34 en tout). Écartés, corrigés par −b/2a ou par le
discriminant : `fc2ea534`, `5ca0aac5`, `32a83509`, `345fb23d`.

17. Quand une grandeur est maximale, et sa valeur
    - M'entraîner : `22b6f1c9` (recette, ballon, oiseaux).
    - Me tester, **2 à créer** : expression factorisée ; expression développée, par f(x) = c.
18. Quand une grandeur est positive
    - M'entraîner : `cf42e634` (bénéfice, ballon, insectes).
    - Me tester, **2 à créer** : les deux racines dans l'intervalle d'étude ; une racine négative, hors de l'intervalle.
19. Largeur ou hauteur d'une arche ou d'un pont
    - M'entraîner : `a4c277a8` (arche, câble de pont).
    - Me tester, **2 à créer** : arche, forme factorisée (largeur et hauteur) ; pont, ax² + c (point le plus bas et hauteur
      à une distance donnée).

**À traiter à l'étape 5** : le Bilan « La parabole » pose aussi `1acb6d47`, `0113c53d` et `f900ea05`, dont la correction
est hors programme en 1re générale.

## Étape 3 : les modèles (2026-12-29)

- 34 modèles dans `scripts/questions/1gen-objectifs-second-degre-{parabole,variations,signe,problemes}` (13, 11, 4, 6), écrits
  par `docs/wip/questions/objectifs-1gen-second-degre.py` (le relancer garde les `id`).
- Simulation sans refus, specs vertes, courbes sondées (0 problème).
- Base locale, largeur d'un téléphone : les 34 vus en photo, énoncé et correction ; aucune formule en erreur, aucun débordement.
  **Pas fait** : taper une réponse à l'écran, ouvrir les coups de pouce.
- Objectif 1 : « coche les fonctions… » au lieu de « vers le haut / vers le bas », qui laissait une chance sur deux.
