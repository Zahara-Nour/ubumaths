---
title: Objectifs de « Calculer une aire, une moyenne : l'intégration » (Tle complémentaires)
date: 2026-12-31
status: en cours (étape 4, objectifs à écrire en prod)
---

# Objectifs du chapitre « Calculer une aire, une moyenne : l'intégration » (Tle complémentaires)

## Reprendre ici

- **État** : étape 3. Listes et paquets validés. Les 4 modèles neufs sont en prod, en brouillon et rangés (#4930, #4933, migration
  appliquée et relue en base le 2026-12-31).
- **Prochaine action** : (1) V446 : une fois #4934 mergée, appliquer sa migration `20261231010620` (accord de David donné le
  2026-12-31), relire en base, clore V446 au registre ; (2) une fois les 4 modèles publiés, simuler
  `creer-objectifs-chapitre.ts --fichier scripts/objectifs/chapitres/T_COMP-integration.json` (0 refus attendu), donner la commande
  à David ; (3) étape 5, retrait des 9 séries en double, avec son accord.
- **En attente de David** : publier les 4 modèles (relus et validés le 2026-12-31), par `publier-lot.ts --publier`.
- **Pièges** : la plupart des modèles servent aussi à la Tle spé, ne pas les modifier sur place. Les modèles « cas N » de Tle spé
  (niveau `T_SPE` seulement) peuvent avoir sin, cos ou des formes hors programme ici : lire leurs variations avant de les
  reprendre. Le lot voisin `tcomp-densite` (autre session) se sert aussi des intégrales.
- **Worktree** : `../ubumaths-wt-objectifs-tcomp-integration`, branche `feat/objectifs-tcomp-integration-objectifs`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).
Chapitre voisin de Tle spé, à reprendre en partie :
[objectifs-tspe-integrales](../archive/wip/objectifs-tspe-integrales-progress.md).

## Relevé en prod (2026-12-31)

- Un seul modèle de chapitre : `9fc8063d-db6f-413f-bbc0-84f34174d333`, en brouillon, aucune classe liée, aucun document,
  aucune fiche, aucun objectif, section « Les exercices » présente. `4ecf0a50` est celui de la Tle spé.
- 24 séries, dont une seule rangée dans une section (Préparation).
- 22 points du programme : 18 attendus, 4 approfondissements.
- Les primitives, formes composées comprises, ont leurs objectifs dans le chapitre précédent (`tcomp-equa-diff`).
- BO : formes 2uu′, u′eᵘ et u′/u seulement. Ni intégration par parties, ni suites d'intégrales, ni linéarité citée ; ni sinus
  ni cosinus.

## Étape 1 : la liste (validée par David le 2026-12-31, telle quelle, 3, 6 et 23 compris)

**Intégrale et aire**

1. Calculer une intégrale à partir de l'aire d'une figure simple
2. Calculer une intégrale à partir d'aires quand la fonction change de signe
3. Trouver le signe d'une intégrale
4. Estimer graphiquement une intégrale
5. Encadrer une intégrale à partir d'un encadrement de la fonction
6. Calculer la somme des aires des rectangles qui approche une intégrale

**Calculer une intégrale**

7. Calculer l'intégrale d'un polynôme
8. Calculer l'intégrale d'une fonction qui contient 1/x, 1/xⁿ ou 1/√x
9. Calculer l'intégrale d'une fonction qui contient eˣ
10. Calculer l'intégrale d'une fonction composée, de la forme 2uu′, u′eᵘ ou u′/u
11. Calculer une intégrale à partir d'intégrales de la même fonction sur d'autres intervalles
12. Trouver la dérivée d'une fonction définie par une intégrale
13. Trouver les variations d'une fonction définie par une intégrale

**Calculer une aire**

14. Écrire une aire à l'aide d'intégrales
15. Calculer l'aire entre une courbe et l'axe des abscisses
16. Calculer l'aire entre deux courbes dont la position relative est connue
17. Calculer l'aire entre deux courbes dont il faut trouver la position relative

**Valeur moyenne et problèmes**

18. Calculer la valeur moyenne d'une fonction
19. Estimer graphiquement une valeur moyenne
20. Encadrer une valeur moyenne
21. Calculer une grandeur à l'aide d'une intégrale dans une situation concrète
22. Calculer une grandeur moyenne dans une situation concrète
23. Calculer un indice de Gini à partir d'une courbe de Lorenz

### Points du programme

| Objectifs | Points (TCOMP-) |
| --------- | --------------- |
| 1         | 266             |
| 2, 3      | 271             |
| 4         | 274             |
| 5         | 354             |
| 6         | 270             |
| 7 à 10    | 273, 276        |
| 11        | 267             |
| 12, 13    | 272             |
| 14        | 278, 279        |
| 15        | 278             |
| 16, 17    | 279             |
| 18        | 268, 277        |
| 19        | 268, 275        |
| 20        | 269, 355        |
| 21, 23    | 280             |
| 22        | 281             |

- Tous les attendus sont couverts. Approfondissements, donc jamais objectifs : 282 (démonstration), 283 (algorithme des
  rectangles), 356 (trapèzes), 284 (Monte-Carlo). Leurs séries restent.
- 3 : aucun point ne le demande mot pour mot. 6 : le calcul à la main est un attendu (270), seul le programme est un
  approfondissement (283). 23 vient du thème « Répartition des richesses, inégalités » du BO.

## Étape 2 : les deux paquets

(vN = variation N, à partir de v0.) Un objectif prend un modèle **entier**. Les modèles « cas N » viennent des objectifs de Tle
spé, niveau `T_SPE` seulement : repris tels quels quand toutes leurs variations sont au programme.

**Intégrale et aire : validé par David le 2026-12-31.** 1 modèle à créer.

1. Calculer une intégrale à partir de l'aire d'une figure simple
   - M'entraîner : `6ed907d7`.
   - Me tester : `bc4350df` (fonction affine, trapèze), `2a01c24d` (figure à découper).
2. Calculer une intégrale à partir d'aires quand la fonction change de signe
   - M'entraîner : `a32e6d38` (sa v1 demande l'aire, pas l'intégrale).
   - Me tester : `76565bc6` (aires à calculer), `5cde8be1` (trois aires données).
3. Trouver le signe d'une intégrale
   - M'entraîner et Me tester : `b5923d5d` (expression, bornes croissantes), `2e59aaf9` (bornes décroissantes), `94df82e3`
     (courbe). Écarté : `74da1cd6`, dont v1 compare deux intégrales (pas au programme ici) et v0 est une question de cours.
4. Estimer graphiquement une intégrale
   - M'entraîner : `affbbde3`.
   - Me tester : `ceef1f2a` (un carreau vaut 1), `912a0792` (un carreau ne vaut pas 1).
5. Encadrer une intégrale à partir d'un encadrement de la fonction
   - M'entraîner : `dd0ee69a`.
   - Me tester : `df513cae` (encadrement donné), `54554fef` (f monotone, valeurs aux bornes à calculer).
6. Calculer la somme des aires des rectangles qui approche une intégrale
   - M'entraîner : `822d0318`, et le modèle neuf avec son coup de pouce.
   - Me tester, **à créer**, hauteurs prises à gauche ou à droite, intervalle qui ne commence pas toujours à 0 : f donnée par son
     expression ; f donnée par un tableau de valeurs. Les erreurs : le mauvais côté, un rectangle de trop, la largeur oubliée.

Écarté partout : `caa5cd6f` (choix de la démarche), gardé dans sa série Méthodes.

**Calculer une intégrale : validé par David le 2026-12-31.** 1 modèle à créer, 2 en tout.

7. Calculer l'intégrale d'un polynôme
   - M'entraîner : `cbf68747` (F donnée ou à utiliser ; sa v0 est une question de cours), `3edad84f`.
   - Me tester : `3edad84f` (degré 2 ou 3, borne du bas négative).
8. 1/x, 1/xⁿ ou 1/√x
   - M'entraîner et Me tester : `87f801c1` (1/x), `fd37d5ee` (1/xⁿ), `b9cbbce0` (1/√x).
9. eˣ
   - M'entraîner et Me tester : `83c9a816`. Son titre cite « sin x ou cos x », pas ses questions. Écartés : `cdd35d07` et
     `1093da29` (sin, cos).
10. Fonction composée
    - M'entraîner : `b52c53d8` (mêle polynômes, a/x et composées).
    - Me tester : `1f41cc57` (u′eᵘ), `e1633c5c` (u′/u) ; **à créer** : 2uu′, facteur à ajuster, comme x(x² + 3), (ln x)/x ou
      eˣ(eˣ + 2). `20479006` (Tle spé) n'est pas pris : u′uⁿ, u′/u², u′/√u.
11. Intégrales de la même fonction sur d'autres intervalles
    - M'entraîner : `3b396d9c`.
    - Me tester : `7bfdd9a1` (une soustraction), `1b6f0219` (bornes données dans l'ordre décroissant).
12. Dérivée d'une fonction définie par une intégrale
    - M'entraîner : `95ee8348`.
    - Me tester : `a54f0df0`.
13. Variations d'une fonction définie par une intégrale
    - M'entraîner : `5e702745` (sa v1 demande F(a)), `b3dd9a6d`.
    - Me tester : `cc0ac9ae` (expression, signe à étudier), `b3dd9a6d` (courbe).

**Calculer une aire : validé par David le 2026-12-31.** Aucun modèle à créer, 2 en tout.

14. Écrire une aire à l'aide d'intégrales
    - M'entraîner : `2bab4895`.
    - Me tester : `b1a03164` (courbe et axe, f change de signe), `1a23a1c7` (deux courbes qui se croisent).
15. Aire entre une courbe et l'axe des abscisses
    - M'entraîner : `2c643669` (f toujours positive), `7f325b8d`.
    - Me tester : `7f325b8d` (f négative ou qui change de signe), `681b0b6a` (aire en cm²).
16. Aire entre deux courbes, position relative connue
    - M'entraîner : `164edf6b`.
    - Me tester : `82cc2740`.
17. Aire entre deux courbes, position relative à trouver
    - M'entraîner et Me tester : `5aaf3add` (domaine fermé, intersections à trouver), `eb859e56` (courbes qui se croisent dans
      l'intervalle).

**Valeur moyenne et problèmes : validé par David le 2026-12-31.** 2 modèles à créer, 4 en tout.

18. Valeur moyenne d'une fonction
    - M'entraîner : `76843d15`.
    - Me tester : `809475a2`.
19. Estimer graphiquement une valeur moyenne
    - M'entraîner : `b9d542d5`.
    - Me tester : `3ee56c96`.
20. Encadrer une valeur moyenne
    - M'entraîner : `7a0b795c` (f croissante), `0793afad`.
    - Me tester : `577feaad` (f monotone, donnée par son expression), `0793afad` (f non monotone).
21. Grandeur à l'aide d'une intégrale
    - M'entraîner : `f26151ff`, `ef513335`.
    - Me tester : `99b5f784` (quantité accumulée) ; **à créer** : quantité finale à partir d'une quantité initiale et d'une vitesse
      de variation (tiré de `0e4c6696`, sans sa v2, qui demande une primitive de √t ; avec une exponentielle à la place).
22. Grandeur moyenne
    - M'entraîner : `298e2335`, `ef513335`.
    - Me tester : `5ea93b9e`.
23. Indice de Gini
    - M'entraîner : `fdbc6cb0` (v0 et v3 : reconnaître et lire une courbe de Lorenz ; déjà dans deux séries du chapitre Convexité de
      Tle complémentaires).
    - Me tester, **à créer** : L donnée par son expression, formule de l'indice rappelée (tiré de ses v1 et v2). Les erreurs :
      l'intégrale seule, le facteur 2 oublié.

`ef513335` mêle grandeurs (v0, v2), moyennes (v1, v3) et indice de Gini (v4) : il sert à l'entraînement de 21 et de 22. Écartés :
`c537dba8` et `3e7d47c6`, questions de cours.

## Étape 3 : les 4 modèles neufs (2026-12-31)

- `scripts/questions/tcomp-objectifs-integration/` : O6a (rectangles), O10c (2uu′), O21b (quantité finale), O23a (Gini). Un seul
  dossier, puisqu'il n'y en a que quatre. Générateur : [gen.py](questions/objectifs-tcomp-integration/gen.py), par `tour.sh`.
- Specs vertes, 557 formules sans problème, 40 tirages par modèle. Vu à l'écran (largeur iPhone, un tirage par variation) :
  13 variations sur 13, énoncé et correction ; 32 mesures de largeur, aucune correction coupée. Coups de pouce et messages
  d'erreur non vus à l'écran, seulement dans les specs.
- `form: off` sur O10c et O21b : sans lui, une réponse développée juste était refusée pour sa forme.
- Trouvé en sondant les modèles publiés repris dans les paquets (inscrit au registre des écarts) : `1f41cc57`, `e1633c5c` (v0) et
  `809475a2` (v1, v2) refusent des écritures justes pour leur forme ; `e1633c5c` (v1) juge fausse 2ln(e + 3) − 2ln 4.

## Rangement et V446 (2026-12-31)

- Brouillons créés en prod par David : O6a `8a658adf`, O10c `5438645b`, O21b `967f4afc`, O23a `d8e19028`. Rangement : PR #4933,
  migration `20261231010007` ; test vert, rouge sans la migration ; revue de sécurité sans bloquant.
- O6a et O23a refusaient l'écriture décimale (0,6 pour 3/5) : `form: off` ajouté dans les JSON, avec specs. Les brouillons de
  prod sont à mettre à jour par David (`create-questions.ts … --mettre-a-jour --publier`). Ne plus relancer `gen.py` : il efface les ids
  et ces deux réglages.
- V446, sonde des modèles « Me tester » du chapitre à réponse calculée (écritures justes, avec et sans `form: off`) :
  - valeurs avec e ou ln refusées, toutes acceptées avec le réglage : `54554fef` (v2), `87f801c1`, `83c9a816`, `1f41cc57`,
    `e1633c5c`, `681b0b6a`, `809475a2` ;
  - écriture décimale d'une fraction refusée (10,5 pour 21/2), acceptée avec le réglage : `bc4350df`, `fd37d5ee`, `eb859e56`,
    `54554fef` (v0) ;
  - rien à corriger d'après la sonde : `82cc2740`, `577feaad`, `7f325b8d`, `a54f0df0` (seules des écritures inhabituelles y sont refusées) ;
  - une fraction non simplifiée (42/4) reste signalée « à simplifier » dans tous les cas.

## Étape 4 : le fichier des objectifs (2026-12-31)

- `scripts/objectifs/chapitres/T_COMP-integration.json`, généré depuis la liste et les paquets ci-dessus : 23 objectifs, 60 modèles,
  les 4 neufs utilisés. Simulation : 4 refus, les 4 modèles neufs encore en brouillon.
- Séries à retirer à l'étape 5 (accord de David à demander) : les 8 « Applications » et « Interpréter en contexte · Problèmes »,
  déjà ôtées de `scripts/series/chapitres/T_COMP-integration.json`. Restent 15 séries.
