---
title: Objectifs de « Répéter une expérience : l'indépendance » (1re générale)
date: 2026-12-29
status: en cours
---

# Objectifs du chapitre « Répéter une expérience : l'indépendance » (1re générale)

## Reprendre ici

- **État** : étape 1 validée (14 objectifs). Étape 2 : paquets du groupe « Probabilités conditionnelles » proposés, **pas
  encore validés**.
- **Prochaine action** : après l'accord de David, les paquets du groupe « Arbres pondérés ».
- **En attente de David** : valider ou corriger les paquets des objectifs 1 à 4.
- **Pièges** : les modèles « Me tester » écrits pour la 1re spé n'ont pas le niveau `1_GEN` ; ne pas les prendre sans le
  dire à David, ni les modifier sans regarder où ils servent.
- **Worktree** : `../ubumaths-wt-objectifs-1gen-independance`, branche `feat/objectifs-1gen-independance`.

Démarche : skill `/objectifs-chapitre`. Gabarit le plus proche :
[quantifier le hasard, 1re spé](../archive/wip/objectifs-1spe-quantifier-le-hasard-progress.md).

## Relevé en prod (2026-12-29, lecture seule)

- Un seul modèle de chapitre de 1re générale sur ce sujet, d'après les titres :
  `2410d7cc-4c64-4937-b38f-fce28f6cb667`, brouillon, aucune classe liée, aucun document, 19 séries, aucun objectif.
- 9 points du programme reliés, tous attendus : 3 connaissances, 6 savoir-faire. Aucun approfondissement.
- Le chapitre de 1re spé « Quantifier le hasard » (`c7546180`) a déjà des objectifs sur les mêmes notions (ses n° 1 à
  17), avec leurs modèles publiés.

## Les 14 objectifs (validés par David le 2026-12-29)

**Probabilités conditionnelles**

1. Dire quelle probabilité décrit une phrase ou un pourcentage : celle de A, de « A et B », de B sachant A ou de A sachant B
2. Calculer une probabilité conditionnelle dans un tableau croisé
3. Calculer la probabilité de « A et B » quand je connais celle de B sachant A
4. Calculer la probabilité de B sachant A quand je connais celle de « A et B »

**Arbres pondérés**

5. Construire un arbre pondéré à partir d'un énoncé
6. Calculer la probabilité d'un évènement qui apparait au bout de plusieurs branches d'un arbre
7. Calculer la probabilité de A sachant B quand l'arbre donne celle de B sachant A
8. Résoudre un problème concret avec des probabilités conditionnelles

**Indépendance et répétitions**

9. Dire si deux évènements sont indépendants
10. Calculer une probabilité avec deux évènements indépendants
11. Dire si les répétitions d'une épreuve sont indépendantes
12. Compléter l'arbre d'une épreuve de Bernoulli répétée deux, trois ou quatre fois
13. Calculer une probabilité quand on répète une épreuve de Bernoulli, jusqu'à quatre fois
14. Résoudre un problème concret où une épreuve se répète

### Couverture du programme

- Les 9 points sont touchés : probabilité conditionnelle (1 à 8), tableau croisé (2), arbre (5 à 8), indépendance de deux
  évènements (9, 10), répétition d'épreuves de Bernoulli (11 à 14).
- Le n° 11 n'est pas nommé par le programme ; il le suppose (« épreuves identiques et indépendantes »).
- Objectifs de la 1re spé non repris : partition de l'univers ; probabilité manquante dans un arbre ; deux épreuves
  différentes (arbre, tableau, calcul). Aucun des 9 points ne les demande.

## Les deux paquets de chaque objectif (étape 2)

(ids courts)

**Probabilités conditionnelles : PROPOSITION du 2026-12-29, à valider.** Les mêmes paquets que les n° 1 à 4 de la 1re spé, rien à
créer. Les modèles marqués * ont les niveaux `2` et `1_SPE`, sans `1_GEN` ; pris tels quels, sans modifier le modèle.

1. Quelle probabilité décrit une phrase ou un pourcentage
   - M'entraîner : `23b6bb77`, `406224a9`, `31096bae`.
   - Me tester : B sachant A, `f6af5e47`* ; A sachant B, `a694b7f7`* ; A et B, `d641fc64`*.
2. Probabilité conditionnelle dans un tableau croisé
   - M'entraîner : `2745226e`, `4016b05c`, `77d6fedc`, `94b22887`.
   - Me tester : sachant la colonne, `f3e68e4b` ; sachant la ligne, `9afaf63d`* ; tableau sans totaux, `95da97a4`*.
3. P(A et B) quand je connais B sachant A
   - M'entraîner : `8513366b`, `15216ac9`*.
   - Me tester : choisir le bon produit, `c199622b`* ; énoncé en pourcentages, `e4e08488`*.
4. B sachant A quand je connais P(A et B)
   - M'entraîner : `462d5ee0`, `e0517333`*.
   - Me tester : choisir le bon quotient, `77dbd7ee`* ; énoncé en pourcentages, `cd9bec57`*.

Dans aucun paquet : `289a085b` (mélange les n° 3 et 4) et `cf548ea1` (P(A) et P(A et B) dans un tableau, programme de 2de).
