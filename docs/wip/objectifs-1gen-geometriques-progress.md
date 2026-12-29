---
title: Objectifs de « Évoluer au même taux : les suites géométriques » (1re générale)
date: 2026-12-29
status: en cours
---

# Objectifs du chapitre « Évoluer au même taux : les suites géométriques » (1re générale)

## Reprendre ici

- **État** : étape 4 ; les 28 modèles sont validés et publiés (David, 2026-12-29). `1_GEN-geometriques.json` écrit : 14 objectifs,
  62 modèles, section « Les exercices », simulation à 0 refus. Rien d'écrit en prod pour les objectifs.
- **Prochaine action** : accord obtenu → ôter les 6 séries de `scripts/series/chapitres/1_GEN-geometriques.json`, simuler
  `creer-series-chapitre.ts`, PR, merge ; David lance `creer-objectifs-chapitre.ts --publier` puis
  `retirer-series-remplacees.ts --publier`.
- **En attente de David** : l'accord pour retirer les 6 séries Applications et Problèmes (rattachées à ce seul modèle de
  chapitre, ni classe, ni évaluation).
- **Pièges** : termes strictement positifs seulement (BO) : des modèles de 1re spé tirent des termes ou des raisons
  négatifs (`cea65372`, `fcf1057e`, `727fb88a`, `cf51cb93`, `e67b1cbd` v3, `fc921674` v1), ne pas les prendre.
  Notation u(n) avant u_n. Ni logarithme, ni somme de termes, ni algorithme, ni démonstration. Fonctions exponentielles
  et taux moyen : lot voisin `1gen-exponentielles`.
- **Worktree** : `../ubumaths-wt-objectifs-1gen-geometriques`, branche `feat/objectifs-1gen-geometriques-fichier`.

Démarche : skill `/objectifs-chapitre`. Gabarits les plus proches :
[suites (1re spé)](../archive/wip/objectifs-1spe-suites-progress.md) et le lot `1gen-variation-lineaire`.

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre : `c26b9e6b-1987-47a0-bb5f-8656d2a41e23`, en brouillon, aucune classe liée, aucun objectif.
- 12 points du programme, tous attendus, aucun approfondissement.
- Séries : 17 dans [`1_GEN-geometriques.json`](../../scripts/series/chapitres/1_GEN-geometriques.json) et le
  [journal des séries](../archive/wip/series-1gen-geometriques-progress.md).

## Étape 1 : la liste (validée par David le 2026-12-29, telle quelle)

**Suites géométriques**

1. Reconnaître une suite géométrique
2. Trouver la raison d'une suite géométrique
3. Exprimer le terme général d'une suite géométrique en fonction de n
4. Calculer n'importe quel terme d'une suite géométrique
5. Donner le sens de variation d'une suite géométrique
6. Placer les premiers termes d'une suite géométrique sur un graphique
7. Retrouver une suite géométrique à partir de son nuage de points

**Modéliser une évolution exponentielle**

8. Dire si une évolution est linéaire, exponentielle, ou ni l'une ni l'autre
9. Passer d'un pourcentage d'évolution à la raison d'une suite géométrique, et inversement
10. Traduire une situation par une suite géométrique
11. Trouver la formule d'un motif multiplié par le même nombre à chaque étape
12. Calculer la valeur d'un placement à intérêts composés
13. Trouver à partir de quand une évolution exponentielle franchit un seuil
14. Trouver à partir de quand une évolution exponentielle dépasse une évolution linéaire

### Points du programme

| Objectifs | Points (1GEN-)        |
| --------- | --------------------- |
| 1, 2      | 028                   |
| 3         | 029                   |
| 4         | 039, 057              |
| 5         | 030                   |
| 6, 7      | 031, 041, 058         |
| 8         | 038 (partie discrète) |
| 9 à 12    | 056 (partie discrète) |
| 13        | 044, 061, 058 (nuage) |

Les 12 points sont couverts pour les suites ; la partie « continu » de 038, 056, 044 et 061 revient au chapitre des
fonctions exponentielles. L'objectif 14 ne vient d'aucun point : il vient de la situation « modèle de Malthus » du BO.

## Étape 2 : les deux paquets

Les modèles neufs portent un coup de pouce, vu seulement dans « M'entraîner », et la notation u(n). Presque tous les
« Me tester » de 1re spé tirent des termes ou des raisons négatifs : ils ne se reprennent pas.

**Suites géométriques : validé par David le 2026-12-29.** 16 modèles à créer.

1. Reconnaître
   - M'entraîner : `dfa271c2`, `d2067413`, `a43de156`.
   - Me tester, à créer, « coche les suites géométriques » : parmi des listes de premiers termes ; parmi des formules
     explicites ; parmi des relations de récurrence.
2. Raison
   - M'entraîner : `0b5c3db6`, `e8ca3f03`, et les deux modèles neufs.
   - Me tester, à créer : deux termes qui se suivent (raison décimale, souvent plus petite que 1) ; formule explicite.
3. Terme général
   - M'entraîner : `c4887e49`, et les trois modèles neufs.
   - Me tester, à créer : u(0) et la relation de récurrence ; u(1) et la raison ; deux termes qui se suivent.
4. N'importe quel terme
   - M'entraîner : `e0f3ac2f`, `f15045ec`, `a516b799`, et les trois modèles neufs.
   - Me tester : `f15045ec` (formule explicite) ; à créer : relation de récurrence, rang éloigné ; rang plus petit ;
     deux termes donnés, sans la raison.
5. Sens de variation
   - M'entraîner : `569e0140`, et le modèle neuf.
   - Me tester : `acdf2fc5` (premier terme et raison) ; à créer : formule explicite ou relation de récurrence, écrite
     avec une division ou un pourcentage.
6. Placer les premiers termes
   - M'entraîner : `13388e8f`, et les deux modèles neufs.
   - Me tester, à créer : par la formule explicite ; par la relation de récurrence.
7. Du nuage à la suite
   - M'entraîner : `e8f08a19`, et les deux modèles neufs.
   - Me tester, à créer : lire u(0) et la raison, nuage croissant ou décroissant ; écrire u(n) en fonction de n, nuage
     qui commence au rang 1.

Sans `1_GEN` : `a43de156`, `acdf2fc5` (1re spé).

Écartés : `4f8f420a` (une variation arithmétique, des raisons négatives dans les choix), `e5bcf304` (v3 sur les termes
nuls), `fa0fdde8` (deux termes de rangs p et p + 2, raison négative ; non attendu ici).

**Modéliser une évolution exponentielle : validé par David le 2026-12-29.** 12 modèles à créer.

8. Linéaire, exponentielle, ou ni l'une ni l'autre
   - M'entraîner : `bb7ea1ae`, `5dadd081`, `c90fa022`, `70ace26c`, `36ca5001`, `381b8f53`.
   - Me tester, à créer, avec les mots de l'objectif (les modèles de 1re spé disent « arithmétique, géométrique ») :
     associer quatre situations ; tableau de relevés.
9. Pourcentage et raison
   - M'entraîner : `cd8ec0e7`, `b6753dff`, `aeb1389d`.
   - Me tester : `01b03726` (hausse), `ed83b73a` (baisse), `84f9823c` (raison → pourcentage).
10. Traduire une situation
    - M'entraîner : `cb9595d5`, `6473806d`, `aeb1389d`, et les trois modèles neufs.
    - Me tester, à créer : relation de récurrence ; u(n) en fonction de n, départ au rang 0 ; départ au rang 1.
11. Motif
    - M'entraîner : `ed2a560d`, et les deux modèles neufs.
    - Me tester, à créer : nombre d'éléments à l'étape n ; aire ou longueur qui reste à l'étape n.
12. Intérêts composés : `27d77564`, dans les deux paquets.
13. Seuil
    - M'entraîner : `8ece36da`, `d626833d`, `7314d829`, et les trois modèles neufs.
    - Me tester : `0b686e01` (tableau de valeurs) ; à créer, sans donner la formule : situation qui augmente ; situation
      qui diminue ; lu sur un nuage de points.
14. L'exponentielle dépasse la linéaire
    - M'entraîner : `4057b985`, et les deux modèles neufs.
    - Me tester, à créer : par le calcul, en situation (population et ressources) ; lu sur deux nuages de points.

Sans `1_GEN` : `bb7ea1ae`, `5dadd081`, `70ace26c`, `36ca5001`, `381b8f53`, `cd8ec0e7`, `b6753dff`, `aeb1389d`, `01b03726`,
`ed83b73a`, `84f9823c`, `6473806d`, `27d77564`, `4057b985` (1re spé).

Écartés, car un paquet prend un modèle avec toutes ses variations : `6c83bcee` (v8) et `1a82af47` (v1, v2) portent sur
une fonction, au chapitre suivant ; `92120570` et `8222c89c` parlent d'algorithme ; `45da9678` mêle des suites ni
arithmétiques ni géométriques.

## Étape 3 : les modèles neufs (2026-12-29)

- Générateur : `docs/wip/questions/objectifs-1gen-geometriques/` (`g1.py`, `g2.py`, `commun.py`, `verifier.sh`).
- Specs vertes pour les 28, sondes courbes et figures à 0 problème, simulation de création sans refus.
- À l'écran (base locale, format téléphone, Chrome) : les 68 variations, énoncé et réponse ; corrections lues en partie, la
  carte les coupe. Non joués au doigt : placer des points (O6), associer des étiquettes (O8a).
- Corrigé après lecture : tableau de relevés mis en hauteur (la 4e valeur était cachée sur téléphone), « 1 × 2ⁿ » écarté,
  seuil jamais à moins de 2 d'un terme.
