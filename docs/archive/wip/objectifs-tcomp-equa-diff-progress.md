---
title: Objectifs de « Primitives et équations différentielles » (Tle complémentaires)
date: 2026-12-30
status: terminé le 2026-12-31
---

# Objectifs du chapitre « Trouver une fonction à partir de sa vitesse de variation : primitives et équations différentielles » (Tle complémentaires)

## Reprendre ici

- **État** : terminé le 2026-12-31. En prod : 13 modèles neufs publiés, 23 objectifs en quatre groupes dans « Les exercices »,
  8 séries en double détachées du modèle de chapitre, 14 restent (vérifié en base). PR 4918, 4924, 4929.
- **Prochaine action** : aucune. La page d'aperçu du chapitre n'a pas été vue à l'écran, seulement les données.
- **Pièges** : les modèles « cas N » de Tle spé (niveau `T_SPE` seulement) mêlent parfois des formes hors programme ici
  (u′uⁿ, u′/u², u′/√u, cos, sin, y′ = ay + f) : lire les variations avant de les reprendre, ne pas les modifier sur place.
- **Worktree** : aucun.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](../../wip/objectifs-chapitre-progress.md).
Chapitre voisin de Tle spé : [objectifs-tspe-equa-diff](objectifs-tspe-equa-diff-progress.md).

## Relevé en prod (2026-12-30)

- Un seul modèle de chapitre : `2032997d-e3e6-412d-a564-581999ba2dca`, en brouillon, aucune classe liée, aucun document,
  aucun objectif, section « Les exercices » présente (`7f662c5f`). `31099b4b` est celui de la Tle spé.
- 22 séries, dont une seule rangée dans une section (Préparation).
- 16 points du programme : 13 attendus, 3 approfondissements.
- Dans l'ordre de l'année, le logarithme est vu avant ce chapitre ; les intégrales viennent après.
- BO : seulement les formes 2uu′, u′eᵘ et u′/u ; équations y′ = ay et y′ = ay + b ; ni sinus ni cosinus.

## Étape 1 : la liste (validée par David le 2026-12-30, telle quelle, 3, 21 et 23 compris)

**Trouver une primitive**

1. Vérifier si une fonction est une primitive d'une autre
2. Trouver une primitive d'une fonction à partir d'une autre primitive
3. Trouver les variations d'une primitive de f à partir de la courbe de f
4. Trouver une primitive d'un polynôme
5. Trouver une primitive d'une fonction qui contient 1/x, 1/xⁿ ou 1/√x
6. Trouver une primitive d'une fonction qui contient eˣ
7. Trouver la primitive qui prend une valeur donnée

**Trouver une primitive d'une fonction composée**

8. Choisir la forme à reconnaître pour trouver une primitive
9. Trouver une primitive de la forme 2uu′
10. Trouver une primitive de la forme u′/u
11. Trouver une primitive de la forme u′eᵘ

**Résoudre une équation différentielle**

12. Vérifier si une fonction est solution d'une équation différentielle
13. Résoudre une équation différentielle y′ = f
14. Résoudre une équation différentielle y′ = ay
15. Trouver la solution constante d'une équation différentielle y′ = ay + b
16. Résoudre une équation différentielle y′ = ay + b
17. Trouver la solution de y′ = ay + b qui vérifie une condition initiale
18. Choisir la démarche pour résoudre une équation différentielle

**Courbes et problèmes**

19. Reconnaître l'allure de la courbe d'une solution de y′ = ay ou de y′ = ay + b
20. Retrouver une équation différentielle à partir de la courbe d'une solution
21. Traduire une situation par une équation différentielle
22. Exprimer en fonction du temps une grandeur qui vérifie une équation différentielle
23. Trouver une durée ou une valeur limite dans une évolution décrite par une équation différentielle

### Points du programme

| Objectifs | Points (TCOMP-) |
| --------- | --------------- |
| 1, 3      | 246             |
| 2         | 247             |
| 4 à 7     | 251             |
| 8         | 252, 350, 351   |
| 9         | 252             |
| 10        | 351             |
| 11        | 350             |
| 12        | 245, 250        |
| 13        | 246             |
| 14        | 253             |
| 15        | 254             |
| 16 à 18   | 248, 255        |
| 19, 20    | 249             |
| 21 à 23   | 253, 255        |

- Tous les attendus sont couverts. Approfondissements, donc jamais objectifs : 256 et 257 (deux démonstrations), 258 (méthode
  d'Euler). Les séries « Démonstrations » et « Algorithmes » restent.
- 3, 21 et 23 : aucun point ne les demande mot pour mot. 21 à 23 viennent du thème « Modèles d'évolution » du BO.

## Étape 2 : les deux paquets

(vN = variation N, à partir de v0.) Un objectif prend un modèle **entier**. Les modèles « cas N » viennent des objectifs de
Tle spé, niveau Tle spé seulement : repris tels quels quand toutes leurs variations sont au programme.

**Trouver une primitive : validé par David le 2026-12-30.** 4 modèles à créer.

1. Vérifier si une fonction est une primitive d'une autre
   - M'entraîner : `4329e837` (oui ou non).
   - Me tester, à créer, quatre fonctions F proposées : F est un produit (tiré de `c63d01f1`, sans sa v2 avec cos) ; F est une
     composée (tiré de `9a5ca1c4`, sans sa v3 en √u).
2. Trouver une primitive à partir d'une autre
   - M'entraîner : `3dbc5a7b`.
   - Me tester, à créer : F donnée, G(a) = b (tiré de `171e0243`, sans sa v2 avec sin et cos).
3. Variations d'une primitive à partir de la courbe de f
   - M'entraîner : `e6f2aed3` (sa v1 demande la convexité de F, vue avant dans l'année), `02ee0bb5`.
   - Me tester : `3204063a` (f change de signe), `02ee0bb5` (f garde un signe constant).
4. Primitive d'un polynôme
   - M'entraîner : `fe25be0a`, `e256f07a`.
   - Me tester : `b089cd0e` (somme de termes), `e256f07a` (produit à développer d'abord).
5. 1/x, 1/xⁿ ou 1/√x
   - M'entraîner : `d0930e8c`, `9f47bf89`, `10c6d48e`, `bc577ba3`, `6d1ab405`.
   - Me tester : `15145b42` (1/x), `bc577ba3` (1/xⁿ), `8d9cbd05` (1/√x), `6d1ab405` (quotient à séparer).
6. eˣ
   - M'entraîner : `b46ed512`, `d0930e8c` (v1 et v5 seulement portent sur eˣ).
   - Me tester : `1a6ae53c`. Son titre cite « sin x ou cos x », pas ses questions.
7. La primitive qui prend une valeur donnée
   - M'entraîner : `fe25be0a`, `d0930e8c`.
   - Me tester : `03d754b3` (polynôme), `0865c8cb` (1/x, 1/x², 1/√x, condition en 1) ; **à créer** : avec eˣ, condition en 0
     (tiré de `0511443f`, dont v1 et v2 ont sin et cos).

**Trouver une primitive d'une fonction composée : validé par David le 2026-12-30.** 5 modèles à créer, 9 en tout.

8. Choisir la forme à reconnaître
   - M'entraîner : `9a165e2a`.
   - Me tester, à créer, même consigne et mêmes quatre choix partout (2uu′, u′/u, u′eᵘ, aucune de ces formes) : f est un quotient,
     comme x/(x² + 3), (ln x)/x ou (x² + 3)/x ; f est un produit, comme x(x² + 3), xe^(x²) ou x²(x + 3). `d3325120` et `1e51e098`
     (Tle spé) ne sont pas pris : choix u′uⁿ, u′/u², u′/√u, u′ cos u.
9. 2uu′
   - M'entraîner : `5439aae4`, `0cbbbe91`, et le modèle neuf « u non polynôme ».
   - Me tester, à créer : u polynôme, facteur à ajuster, comme x(x² + 3) ; u avec ln ou eˣ, comme (ln x)/x ou eˣ(eˣ + 2).
     `4539497c` (Tle spé) n'est pas pris : u′uⁿ.
10. u′/u
    - M'entraîner : `11eac96b`, `194a7c10`.
    - Me tester : `cb5143f1`. Son titre cite « u′/√u », pas ses questions.
11. u′eᵘ
    - M'entraîner : `f01270c2`, `2d480f3d`.
    - Me tester : `f55cdb2a` (u affine) ; à créer : u non affine, facteur à ajuster, comme xe^(−x²) (tiré de `b2df91ff`, sans sa v3
      avec sin et cos).

**Résoudre une équation différentielle : validé par David le 2026-12-30.** 4 modèles à créer, 13 en tout.

12. Vérifier si une fonction est solution
    - M'entraîner : `efb12f4b`, `233f68c0`.
    - Me tester : `6f54bf2f` (y′ = ay + b), `375dac14` (autres équations, fonctions à dériver : (x + 2)eˣ, x ln x, e^(x²)).
13. y′ = f
    - M'entraîner : `a2b397e0`, et le modèle neuf. `b822359e` n'est pas pris (sa v1 a sin et cos).
    - Me tester : **à créer**, toutes les solutions avec C (tiré de `ec50cdb1`, sans sa v2 avec sin) ; `a2b397e0` (y′ à isoler).
14. y′ = ay
    - M'entraîner : `25638771`, `968f4295`.
    - Me tester : `57bd0ea4` (toutes les solutions), `78ae392e` (y′ à isoler), `6a1090fa` (condition f(0) = k).
15. Solution constante de y′ = ay + b
    - M'entraîner : `32bb4b83`.
    - Me tester : `319fdd47`, `b6232594` (y′ à isoler).
16. y′ = ay + b
    - M'entraîner : `c79a1c43`, `2a1413ff`.
    - Me tester : `00bfe57e`, `dfc50175` (y′ à isoler).
17. y′ = ay + b avec une condition initiale
    - M'entraîner : `91ec014d`, `2a1413ff`.
    - Me tester : `0f8839f1` (condition en 0), `31480eb9` (condition ailleurs qu'en 0).
18. Choisir la démarche
    - M'entraîner : `325e984a`.
    - Me tester, à créer, mêmes trois choix partout (chercher les primitives d'une fonction ; écrire directement Ceᵃˣ ; chercher la
      solution constante et lui ajouter Ceᵃˣ), y′ parfois à isoler : y′ = f ; y′ = ay ; y′ = ay + b. `00fb3651`, `774365fb` et
      `5c24880a` (Tle spé) ne sont pas pris : leur quatrième choix parle de y′ = ay + f, et `00fb3651` a un cosinus.

**Courbes et problèmes : validé par David le 2026-12-30.** Aucun modèle à créer, 13 en tout.

19. Allure de la courbe d'une solution
    - M'entraîner : `16974687`, `624bf511`.
    - Me tester : `79d39de8` (y′ = ay), `d9eef36d` (y′ = ay + b).
20. Retrouver une équation à partir de la courbe
    - M'entraîner : `16974687`, `624bf511`.
    - Me tester : `0bc489c3` (y′ = ay, tangente en 0), `bc3d4dcb` (y′ = ay + b, asymptote).
21. Traduire une situation
    - M'entraîner et Me tester : `10b04a0e` (vitesse proportionnelle à la quantité), `eca33a85` (à l'écart avec une valeur fixe),
      `3ed2ef72` (apport constant et perte).
22. Exprimer une grandeur en fonction du temps
    - M'entraîner : `2595443d`.
    - Me tester : `e508a83a` (y′ = ay), `2b8b3b7d` (y′ = ay + b).
23. Durée ou valeur limite
    - M'entraîner : `2595443d` (valeur limite), `d34dbc36` (durée).
    - Me tester : `d34dbc36` (durée, avec ln), `5b840e33` (valeur limite).

## Étape 3 : les 13 modèles neufs (2026-12-30)

- Générateur : [gen.py](../../wip/questions/objectifs-tcomp-equa-diff/gen.py), relancé par `tour.sh` (il garde les `id` déjà écrits).
- Primitives : O1a, O1b, O2a, O7a. Fonctions composées : O8a, O8b, O9a, O9b, O11a. Équations : O13a, O18a, O18b, O18c.
- `create-questions.ts` refuse un titre déjà pris à la même difficulté, même si l'année diffère : O2a, O7a, O11a et O13a ont
  donc un autre titre que leur modèle voisin de Tle spé.
- Vu à l'écran (largeur iPhone, un tirage par variation) : 45 variations sur 45, énoncé et correction. Indices et messages
  relus dans les réponses du serveur (30 tirages par modèle), pas à l'écran.
- Brouillons créés par David (4 + 5 + 4), puis rangement `20261231000304` : test d'intégration vert, 4 rouges sur 5 avec le SQL
  neutralisé, revue de sécurité sans rien de bloquant. Question d'accès tranchée par David : personne ne gagne d'accès.
- Appliquée avec `pnpm db:migrate --include-all` (une migration plus récente du logarithme était passée avant), après une
  simulation qui ne listait qu'elle. Vérifié en base : 13 brouillons, un nœud et un point chacun, `T_COMP` seulement.
- Relecture validée puis publication par David le 2026-12-31 (4 + 5 + 4).

## Étape 4 : le fichier des objectifs (2026-12-31)

[`gen-objectifs.mts`](../../wip/questions/objectifs-tcomp-equa-diff/gen-objectifs.mts) `<racine> <sortie>` écrit
`scripts/objectifs/chapitres/T_COMP-equa-diff.json` : 23 objectifs, 76 modèles, les 13 neufs tous utilisés. `seriesRemplacees` :
les 8 séries Applications et Problèmes, dont tous les modèles sont dans un objectif. À trancher avec David à l'étape 5.
Écrits en prod par David le 2026-12-31, relus conformes au fichier.

## Étape 5 : séries retirées (par David, 2026-12-31)

Les 8 séries Applications et Problèmes, rattachées à ce seul chapitre, sans classe, devoir ni évaluation. Tous leurs modèles
sont dans un objectif. Elles existent toujours, seulement détachées.
