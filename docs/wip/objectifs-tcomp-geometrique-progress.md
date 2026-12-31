---
title: Objectifs de « Prévoir l'attente du premier succès : la loi géométrique » (Tle complémentaire)
date: 2026-12-30
status: en cours
---

# Objectifs du chapitre « Prévoir l'attente du premier succès : la loi géométrique » (Tle complémentaire)

## Reprendre ici

_Mis à jour le 2026-12-30._

- **État** : 18 objectifs écrits en prod et relus (2026-12-31) ; retrait des 6 séries Applications et Problèmes validé par David.
- **Prochaine action** : retrait vérifié en base, puis étape 6 (tableau des lots, journal archivé).
- **En attente de David** : lancer le retrait :
  `pnpm tsx scripts/objectifs/retirer-series-remplacees.ts --fichier scripts/objectifs/chapitres/T_COMP-geometrique.json --publier`.
- **Pièges** : `13e2d419`, `ea8d7ae6`, `76b4061b`, `7d3632bb` servent aussi à la Tle spé, et `fea56448`, `30b597c3` au chapitre de
  la loi binomiale : ne pas les modifier sur place. Ne plus relancer `g1.py` à `g4.py` une fois les `id` écrits sans vérifier qu'ils restent.
- **Worktree** : `../ubumaths-wt-objectifs-tcomp-geometrique`, branche `chore/series-tcomp-geometrique`.

Démarche : skill `/objectifs-chapitre`. Chapitre le plus proche :
[loi binomiale, Tle complémentaire](../archive/wip/objectifs-tcomp-binomiale-progress.md).

## Relevé en prod (2026-12-30, lecture seule)

- Un seul modèle de chapitre sur ce sujet, d'après les titres : `d9e62784-857e-4fb6-b455-2aed529e2000`, en brouillon, aucune classe
  liée, aucun document.
- 9 points du programme : 8 attendus, 1 approfondissement (démonstration TCOMP-307).
- 13 séries : [`T_COMP-geometrique.json`](../../scripts/series/chapitres/T_COMP-geometrique.json).

## Étape 1 : la liste (validée par David le 2026-12-30, telle quelle)

**Reconnaître et représenter une loi géométrique**

1. Dire si une variable aléatoire suit une loi géométrique, et donner son paramètre
2. Choisir entre une loi binomiale, une loi géométrique ou aucune des deux
3. Traduire une phrase comme « il faut plus de 3 essais » par une notation comme P(X > 3)
4. Reconnaître le diagramme en bâtons d'une loi géométrique
5. Lire le diagramme en bâtons d'une loi géométrique pour trouver p ou une probabilité

**Calculer des probabilités**

6. Exprimer P(X = k) en fonction de k
7. Calculer la probabilité que le premier succès arrive exactement au k-ième essai
8. Calculer P(X > k) ou P(X ≥ k) avec une loi géométrique
9. Calculer P(X ≤ k) ou P(X < k) avec une loi géométrique
10. Calculer P(a ≤ X ≤ b) avec une loi géométrique

**Espérance et seuils**

11. Calculer le nombre moyen d'essais jusqu'au premier succès
12. Retrouver p quand on connait le nombre moyen d'essais
13. Utiliser l'espérance d'une loi géométrique pour prévoir un cout ou pour décider
14. Trouver combien d'essais il faut pour que la probabilité d'avoir un succès atteigne une valeur donnée

**Absence de mémoire et problèmes**

15. Calculer une probabilité quand on sait que les premiers essais ont échoué
16. Dire si des échecs passés changent les chances de réussir ensuite
17. Trouver la loi d'une durée de vie sans mémoire
18. Résoudre un problème concret de temps d'attente avec une loi géométrique

### Points du programme et objectifs

| Points         | Objectifs         |
| -------------- | ----------------- |
| TCOMP-293, 368 | 1, 2              |
| TCOMP-364      | 6, 7              |
| TCOMP-298      | 3, 7 à 10, 14, 18 |
| TCOMP-366      | 4, 5              |
| TCOMP-365      | 11, 12, 13        |
| TCOMP-294, 301 | 15, 16, 17        |

Les 8 points attendus ont chacun au moins un objectif. Sans objectif :

- la démonstration TCOMP-307 : approfondissement ; sa série reste ;
- la simulation en Python : aucun point relié au chapitre n'en parle (même choix qu'à la loi binomiale) ; sa série reste.

## Étape 2 : les deux paquets de chaque objectif

vN = variation N du modèle publié, comptée à partir de 1.

**Reconnaître et représenter une loi géométrique : validé par David le 2026-12-30** (modèles de 1re compris). 12 modèles neufs.

1. Dire si une variable aléatoire suit une loi géométrique, et donner son paramètre
   - M'entraîner : `ea8d7ae6`, `b19062d4`.
   - Me tester, **3 à créer**, même question et mêmes choix (oui, de paramètre p ; oui, de paramètre 1 − p ; non, les épreuves ne
     sont pas identiques et indépendantes ; non, X n'est pas le rang du premier succès) : loi géométrique ; tirage sans remise ou
     probabilité qui change ; X compte les échecs, ou le nombre d'essais est limité.
2. Choisir entre une loi binomiale, une loi géométrique ou aucune des deux
   - M'entraîner : `9d72f1fa`, `30b597c3`.
   - Me tester, **3 à créer**, même question et mêmes choix : binomiale ; géométrique ; aucune des deux.
3. Traduire une phrase par une notation
   - M'entraîner : `592249c4`, `3bd19f82`, `9c04693a` (1re spé et techno) ; « quelle notation ? » sur un temps d'attente, avec coup
     de pouce (**à créer**).
   - Me tester, **2 à créer**, sur un temps d'attente : « plus de 3 essais », « au moins 3 essais », « les 3 premiers essais
     échouent » ; « au plus 3 essais », « moins de 3 essais ».
4. Reconnaître le diagramme en bâtons d'une loi géométrique
   - M'entraîner : `162adccd`.
   - Me tester, **1 à créer** : trois diagrammes numérotés (géométrique ; en cloche ; décroissant, mais sans rapport constant),
     l'élève donne le numéro.
5. Lire le diagramme en bâtons d'une loi géométrique
   - M'entraîner : `162adccd`.
   - Me tester, **2 à créer** : trouver p ; calculer une probabilité comme P(X ≤ 2) ou P(X > 2).

**Calculer des probabilités : validé par David le 2026-12-30.** 8 modèles neufs. « Me tester » : situation concrète, loi non
donnée, sans indice.

6. Exprimer P(X = k) en fonction de k
   - M'entraîner : `6ed30b1a`, `4fbb104d`.
   - Me tester, **1 à créer** : pièges de l'exposant k et de p échangé avec 1 − p.
7. Calculer la probabilité que le premier succès arrive exactement au k-ième essai
   - M'entraîner : `6ed30b1a`, `13e2d419`.
   - Me tester, **1 à créer** : valeur exacte (dé, urne) ou valeur arrondie, selon la variation.
8. Calculer P(X > k) ou P(X ≥ k)
   - M'entraîner : `13e2d419`, `4fbb104d`.
   - Me tester, **2 à créer** : « plus de k essais » ; « au moins k essais ».
9. Calculer P(X ≤ k) ou P(X < k)
   - M'entraîner : `13e2d419`, `4fbb104d`.
   - Me tester, **2 à créer** : « au plus k essais » ; « moins de k essais ».
10. Calculer P(a ≤ X ≤ b)
    - M'entraîner, **1 à créer**, avec coup de pouce : aucun modèle publié ne le travaille.
    - Me tester, **1 à créer** : « entre a et b essais, compris », piège de la borne a.

**Espérance et seuils : validé par David le 2026-12-30.** 6 modèles neufs.

11. Calculer le nombre moyen d'essais jusqu'au premier succès
    - M'entraîner : `f9c2527c`, `76b4061b`.
    - Me tester, rien à créer : `76b4061b` (situation concrète, nombres tirés au hasard, aucun indice ; classé Tle spé et comp).
12. Retrouver p quand on connait le nombre moyen d'essais
    - M'entraîner : `f9c2527c`.
    - Me tester, **1 à créer**.
13. Utiliser l'espérance d'une loi géométrique pour prévoir un cout ou pour décider
    - M'entraîner, **1 à créer**, avec coup de pouce, tiré de v2 et v5 de `fea56448`.
    - Me tester, **2 à créer** : prévoir un cout moyen ; choisir entre deux méthodes.
14. Trouver combien d'essais il faut pour que la probabilité d'avoir un succès atteigne une valeur donnée
    - M'entraîner : `9418b1ee`.
    - Me tester, **2 à créer** : « au moins 95 % de chances d'avoir réussi » ; « moins de 1 % de risque de n'avoir aucun succès ».

Écarté : `fea56448`, dont v1, v3 et v4 portent sur les lois binomiale, uniforme et de Bernoulli (déjà écarté au chapitre binomiale).

**Absence de mémoire et problèmes : validé par David le 2026-12-30.** 8 modèles neufs (34 en tout).

15. Calculer une probabilité quand on sait que les premiers essais ont échoué
    - M'entraîner : `7d3632bb`, `ccf9d5b4`.
    - Me tester, **2 à créer**, situation concrète, sans la notation P_{X>m} : « encore plus de n essais » ; « réussir pendant les
      n prochains essais ».
16. Dire si des échecs passés changent les chances de réussir ensuite
    - M'entraîner : `c8e91340`.
    - Me tester, **2 à créer**, même question et mêmes choix (elles augmentent, elles diminuent, elles ne changent pas) : essais
      indépendants ; tirages sans remise, où les échecs changent vraiment les chances.
17. Trouver la loi d'une durée de vie sans mémoire
    - M'entraîner, **1 à créer**, avec coup de pouce : aucun modèle publié ne le travaille.
    - Me tester, **1 à créer** : trouver p d'après une probabilité de survie, puis calculer une probabilité.
18. Résoudre un problème concret de temps d'attente avec une loi géométrique
    - M'entraîner : `3f48b2c0`.
    - Me tester, **2 à créer** : durée moyenne, probabilité et conclusion à critiquer (crue, panne) ; nombre d'essais à prévoir,
      puis probabilité après des échecs.

## Étape 3 : les modèles neufs (2026-12-30)

Dossiers `scripts/questions/tcomp-objectifs-geometrique-reconnaitre/` (12 : n° 1 à 5), `…-calculer/` (8 : n° 6 à 10), `…-esperance/`
(6 : n° 12 à 14) et `…-memoire/` (8 : n° 15 à 18), écrits par `g1.py` à `g4.py` ([dossier](questions/objectifs-tcomp-geometrique/)).

- Specs vertes ; simulation de création en prod : 34 à créer, 0 refus.
- Essai en base locale : les 87 variations vues au format iPhone, énoncé et correction ; 272 mesures de largeur, aucune correction
  trop large. Les réponses n'ont pas été tapées à l'écran : elles sont jugées par les specs.
- N° 1, troisième cas : « nombre d'essais limité » est devenu « nombre d'essais fixé d'avance », plus net.

Création des brouillons, par David, depuis ce worktree :

```bash
cd /Users/david/Coding/js/ubumaths-wt-objectifs-tcomp-geometrique && for d in reconnaitre calculer esperance memoire; do pnpm tsx scripts/create-questions.ts --dir scripts/questions/tcomp-objectifs-geometrique-$d --publier; done
```

Brouillons créés par David le 2026-12-30 (12 + 8 + 6 + 8). Migration de rangement : test rouge sans elle, vert avec ; audit de
sécurité non bloquant ; appliquée en prod, 34 nœuds et 34 tags relus en base.

## Relecture des 34 brouillons (validée par David le 2026-12-31)

`https://www.chiph.re/dev/modeles?statut=draft&noeud=T_COMP~99d61abc-f362-43c1-b745-d3e3da9003dd` (Probabilités). Simulation de
publication verte : 12 + 8 + 6 + 8.

## Étape 4 : le fichier des objectifs

[`gen-objectifs.mts`](questions/objectifs-tcomp-geometrique/gen-objectifs.mts) `<racine> <sortie>` écrit
`scripts/objectifs/chapitres/T_COMP-geometrique.json` : 18 objectifs, 34 modèles neufs tous utilisés, 18 déjà publiés. Il met
d'office les 6 séries Applications et Problèmes dans `seriesRemplacees` : une proposition, à trancher avec David à l'étape 5.
Un seul de leurs modèles n'est dans aucun objectif, `fea56448` ; le Bilan le garde.

## Étape 5 : séries retirées (validé par David le 2026-12-31)

Les 5 séries Applications et la série Problèmes, rattachées à ce seul chapitre, sans évaluation, devoir ni jeu. Elles sont aussi
ôtées de `scripts/series/chapitres/T_COMP-geometrique.json`. Restent 7 séries : Préparation, 2 Cours, Méthodes, Démonstrations,
Algorithmes et Bilan. `fea56448`, dans aucun objectif, reste dans le Bilan.
