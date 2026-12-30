---
title: Objectifs de « Ne pas se laisser piéger par un test : les probabilités conditionnelles » (2de)
date: 2026-12-30
status: en cours
---

# Objectifs du chapitre « Ne pas se laisser piéger par un test : les probabilités conditionnelles » (2de)

## Reprendre ici

_Mis à jour le 2026-12-30._

- **État** : 29 objectifs et paquets validés par David le 2026-12-30. Les 47 modèles neufs sont en prod, en brouillon, rangés et
  rattachés à leur point (#4899, #4905, migrations appliquées et vérifiées) ; coups de pouce de `994437aa` et `5676627b` posés.
- **Prochaine action** : relecture finie → corriger s'il le faut (JSON, puis `create-questions.ts --publier --mettre-a-jour`,
  David), simuler `publier-lot.ts` dossier par dossier, David publie ; puis étape 4 du skill (fichier
  `scripts/objectifs/chapitres/2-probabilites.json`).
- **En attente de David** : la relecture des 47 brouillons, `https://www.chiph.re/dev/modeles?statut=draft&noeud=2~<notion>` :
  - Expériences aléatoires (11) : `ef42f135-69a9-41ce-a7d5-9b2c5df5d0cb` ;
  - Cardinal (1) : `5384bd2c-38a3-4689-83c8-f9caac606736` ;
  - Échantillonnage (14) : `392180f1-d2ad-492b-bec2-6a70380a9818` ;
  - Probabilités conditionnelles (21) : `87b911ae-e40a-4459-b9cc-a6fd1115c8b2`.
- **Pièges** : la formule des probabilités totales n'est pas un attendu de 2de (dit par le BO) : la probabilité d'être malade
  quand le test est positif passe par un tableau d'effectifs. Beaucoup de modèles servent aussi en 1re spé
  (`1_SPE-quantifier-le-hasard`) et en 1re générale : créer à côté. Chapitre voisin pris par une autre session :
  `2de-tableaux-croises`.
- **Pièges (suite)** : le juge Python repart de la graine 0 à chaque essai : le seuil ou la probabilité est un paramètre que les
  essais font varier. Une fois les `id` écrits, corriger les JSON, ne plus relancer `g1.py` à `g5.py`. O11b, variation `tir()` : la
  dernière ligne de l'éditeur ne se voit qu'en faisant défiler.
- **Worktree** : retiré après #4905 ; en rouvrir un sur `origin/main`, branche `feat/objectifs-2de-probabilites-objectifs`.

Démarche : skill `/objectifs-chapitre`. Pilote : [second degré de 1re spé](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-30)

- Un seul modèle de chapitre en 2de sur ce sujet : `bdd185ce-4efd-42dd-8d02-ee05c68b4548`, en brouillon, aucune classe liée,
  aucun document, aucun objectif, 31 séries. Section « Les exercices » présente.
- 23 points du programme, tous attendus, aucun approfondissement.
- Séries : [`2-probabilites.json`](../../scripts/series/chapitres/2-probabilites.json).

## Étape 1 : la liste (validée par David le 2026-12-30, telle quelle)

**Calculer une probabilité**

1. Dire si un nombre peut être une probabilité
2. Calculer une probabilité quand toutes les issues ont la même chance
3. Calculer une probabilité en additionnant celles des issues
4. Calculer la probabilité de l'évènement contraire
5. Donner le complémentaire d'un ensemble et son nombre d'éléments

**Fréquences et simulations**

6. Estimer une probabilité à partir de résultats observés
7. Prévoir environ combien de fois un évènement se produira
8. Dire ce qu'on peut prévoir, ou non, quand on répète une expérience un grand nombre de fois
9. Dire quelle expérience aléatoire simule une fonction Python
10. Écrire une fonction Python qui simule une expérience aléatoire
11. Écrire une fonction Python qui répète une expérience et renvoie une fréquence
12. Trouver de quel nombre s'approche la fréquence renvoyée par une simulation

**Probabilités conditionnelles**

13. Dire quelle probabilité décrit une phrase ou un pourcentage : celle de A, de « A et B », de B sachant A ou de A sachant B
14. Dire par une phrase ce que signifie une notation de probabilité
15. Calculer la probabilité de « A et B » quand je connais celle de B sachant A
16. Calculer la probabilité de B sachant A quand je connais celle de « A et B »
17. Construire un tableau croisé d'effectifs à partir d'un énoncé
18. Calculer la probabilité de A ou de « A et B » dans un tableau croisé
19. Calculer une probabilité conditionnelle dans un tableau croisé

**Arbres pondérés**

20. Construire un arbre pondéré à partir d'un énoncé
21. Dire quelle probabilité est écrite sur une branche
22. Trouver la probabilité qui manque sur une branche
23. Calculer la probabilité d'un chemin
24. Retrouver la probabilité d'une branche quand je connais celle du chemin
25. Calculer une probabilité quand on fait deux tirages à la suite

**Tests de dépistage**

26. Reconnaître la sensibilité, la spécificité, les faux positifs et les faux négatifs d'un test
27. Construire le tableau d'effectifs d'un test de dépistage
28. Calculer la probabilité d'être malade quand le test est positif
29. Dire si une affirmation confond « B sachant A » et « A sachant B »

### Points du programme

| Objectifs  | Points (2-)   |
| ---------- | ------------- |
| 1          | 497           |
| 2          | 500, 207      |
| 3          | 499           |
| 4          | 498           |
| 5          | 406, 206, 207 |
| 6, 7, 8    | 389           |
| 9          | 228, 230      |
| 10         | 234           |
| 11         | 230, 234, 228 |
| 12         | 392           |
| 13         | 395           |
| 14         | 488           |
| 15, 16     | 390           |
| 17, 27     | 394           |
| 18, 19     | 396           |
| 20         | 393           |
| 21, 22     | 398           |
| 23         | 399, 391      |
| 24         | 397, 399      |
| 25         | 391           |
| 26, 28, 29 | 400           |

Les 23 points sont couverts.

## Étape 2 : les deux paquets

Les modèles neufs vont dans les deux paquets ; leur coup de pouce n'est vu que dans « M'entraîner ».

**Calculer une probabilité : validé par David le 2026-12-30.** 12 modèles à créer ; un coup de pouce à ajouter à
`994437aa` et `5676627b`, qui ne servent que dans ce chapitre.

1. Dire si un nombre peut être une probabilité
   - M'entraîner : les deux modèles neufs.
   - Me tester, à créer : choisir, parmi quatre nombres, celui qui peut ou ne peut pas être une probabilité ; dire si le
     résultat d'un calcul est possible (erreurs : 0 et 1 refusés, pourcentage au-dessus de 100, fraction plus grande que 1,
     nombre négatif).
2. Toutes les issues ont la même chance
   - M'entraîner : `e73b947f` (4e), et les trois modèles neufs.
   - Me tester, à créer : l'évènement est décrit par une propriété du numéro ; effectifs donnés, total à calculer ;
     « A ou B », « A et B » (issues communes comptées deux fois).
3. Additionner les probabilités des issues
   - M'entraîner : `1b8ae7a8`, et les trois modèles neufs.
   - Me tester, à créer : évènement lu dans le tableau d'une loi ; une probabilité manque ; deux issues ont la même
     probabilité inconnue.
4. Évènement contraire
   - M'entraîner : `247fddd1`, `5827512a` (4e), et les trois modèles neufs.
   - Me tester, à créer : la probabilité est donnée (décimal, fraction ou pourcentage) ; elle est à calculer d'abord ;
     « au moins un », contraire « aucun ».
5. Complémentaire d'un ensemble
   - M'entraîner : `994437aa`, `5676627b`, et le modèle neuf.
   - Me tester : `994437aa`, `5676627b` ; à créer : calculer Card(Ā) avec Card(E) et Card(A).

Écartés, ils restent dans leurs séries : `78dcb478` (mêle 1 et des calculs de 6e), `52796a6c` (mêle 2, un effectif à retrouver
et une comparaison d'urnes ; sert en Terminale), `776c4918` (A privé de B), `0a1ff14f` (cardinal d'une réunion).

**Fréquences et simulations : validé par David le 2026-12-30.** 14 modèles à créer.

6. Estimer une probabilité à partir de résultats observés
   - M'entraîner : `302655b9` (3e), `84f79eda` (3e), et les deux modèles neufs.
   - Me tester, à créer : effectifs donnés, fréquence à calculer (erreurs : effectif recopié, une chance sur deux) ; plusieurs
     séries d'essais, garder la plus longue.
7. Prévoir environ combien de fois un évènement se produira
   - M'entraîner : les deux modèles neufs.
   - Me tester, à créer : la probabilité se calcule (dé, urne) ; elle s'estime d'abord par une fréquence.
8. Ce qu'on peut prévoir, ou non, sur un grand nombre de répétitions
   - M'entraîner : `7953dcfc`, et les deux modèles neufs.
   - Me tester, à créer : retrouver la fréquence qui vient de la plus longue série ; choisir l'affirmation juste (erreurs :
     fréquence égale à la probabilité, pièce qui « se rattrape », dé jugé truqué trop vite).
9. Quelle expérience simule une fonction Python
   - M'entraîner : `57d6c759` (3e), et les deux modèles neufs.
   - Me tester, à créer : choisir l'expérience simulée ; donner la probabilité que la fonction renvoie une valeur (`randint`,
     `random`).
10. Écrire une fonction qui simule une expérience
    - M'entraîner : les deux modèles neufs.
    - Me tester, à créer, programme à compléter : avec `randint` et une condition ; avec `random` et une probabilité donnée.
11. Écrire une fonction qui répète et renvoie une fréquence
    - M'entraîner : `1ade63d6`, et les deux modèles neufs.
    - Me tester, à créer, programme à compléter : l'expérience est écrite dans la boucle ; elle est dans une autre fonction, à
      appeler.
12. De quel nombre s'approche la fréquence d'une simulation
    - M'entraîner : les deux modèles neufs.
    - Me tester, à créer : un seul tirage par tour ; deux tirages par tour (deux dés, deux pièces).

Écartés, ils restent dans leurs séries : `6f76aeac` (moitié 6, moitié 7), `92efdd46` (mêle 10, un gain total et une boucle
`while` ; sert en Terminale complémentaire), `82607a3c` (moyenne, effectif, maximum), `c7928fc7` (3e, mêle 9 et 12),
`478b0a73` et `b13443bb` (vrai ou faux de cours). `302655b9`, `84f79eda`, `57d6c759` (3e) et `7953dcfc` (1re techno) servent
ailleurs : ne pas y toucher.

**Probabilités conditionnelles : validé par David le 2026-12-30.** 6 modèles à créer. 13, 15, 16 et 19 reprennent les
modèles des paquets de 1re spé, tous de niveau 2de ; dans 13 et 19, quelques-uns sont écartés (voir plus bas).

13. Quelle probabilité décrit une phrase ou un pourcentage
    - M'entraîner : `73bbca44`, `406224a9`.
    - Me tester : `f6af5e47`, `a694b7f7`, `d641fc64`.
14. Dire par une phrase ce que signifie une notation
    - M'entraîner : les deux modèles neufs.
    - Me tester, à créer, choisir la phrase juste : P(A ∩ B), P_A(B) ou P_B(A) ; avec un évènement contraire (P(Ā), P_A(B̄)).
15. P(A ∩ B) quand je connais P_A(B)
    - M'entraîner : `8513366b`, `15216ac9`.
    - Me tester : `c199622b`, `e4e08488`.
16. P_A(B) quand je connais P(A ∩ B)
    - M'entraîner : `462d5ee0`, `e0517333`.
    - Me tester : `77dbd7ee`, `cd9bec57`.
17. Construire un tableau croisé d'effectifs
    - M'entraîner : `23ceafb0`, et les deux modèles neufs.
    - Me tester, à créer : l'énoncé donne des effectifs ; il donne des pourcentages « parmi » (erreur : pourcentage pris sur
      le total général).
18. P(A) ou P(A ∩ B) dans un tableau croisé
    - M'entraîner : `cf548ea1`, et les deux modèles neufs.
    - Me tester, à créer : probabilité d'un évènement, total de ligne ou de colonne à calculer ; probabilité de « A et B »
      (erreur : diviser par le total de la ligne).
19. Probabilité conditionnelle dans un tableau croisé
    - M'entraîner : `2745226e`, `4016b05c`, `77d6fedc`.
    - Me tester : `f3e68e4b`, `9afaf63d`, `95da97a4`.

Écartés : `31096bae` (une variation sur cinq mêle traduction et calculs longs ; une autre est de l'objectif 14), `289a085b`
(mêle 15 et 16), `f1a41dfa` (cours ; à revoir au groupe « Arbres pondérés »), `2c0bc696` (3e, « ou »), `d4e19afb` et
`6fc7ef68` (chapitre `2de-tableaux-croises`). `23b6bb77` et `94b22887` (tests de dépistage) : à revoir au dernier groupe.
Aucun modèle publié n'est modifié.

**Arbres pondérés : validé par David le 2026-12-30.** 7 modèles à créer. Aucun modèle publié n'est modifié.

20. Construire un arbre pondéré
    - M'entraîner : `1317fe6f`, `b28f4a68`.
    - Me tester : `1317fe6f`, `4bea8daf`, `73bd7b5d` (comme en 1re spé).
21. Quelle probabilité est écrite sur une branche
    - M'entraîner : `832ca79c`, et le modèle neuf.
    - Me tester : `832ca79c` (choisir la notation) ; à créer : en situation, choisir la phrase juste (erreurs : « et » au lieu
      de « sachant », conditionnement inversé).
22. Probabilité qui manque sur une branche
    - M'entraîner : `9d7c4d98`, et le modèle neuf.
    - Me tester : `9d7c4d98` (deux branches) ; à créer : un nœud à trois branches.
23. Probabilité d'un chemin
    - M'entraîner : `253004ec`, `1cfc575d`, et le modèle neuf.
    - Me tester : `1cfc575d` ; à créer : en situation, arbre donné, question posée par une phrase sans notation.
24. Retrouver la probabilité d'une branche
    - M'entraîner : `d7507e78`, et les deux modèles neufs.
    - Me tester, à créer : la branche cherchée est au second niveau ; elle est au premier niveau (erreur : multiplier au lieu
      de diviser).
25. Deux tirages à la suite
    - M'entraîner : `38fe4cd5`, et les deux modèles neufs.
    - Me tester, à créer : sans remise (erreur : mêmes probabilités au second tirage) ; avec remise. Un seul chemin à chaque
      fois : additionner plusieurs chemins n'est pas un attendu de 2de.

`d7507e78` a une variation sur trois de simple lecture : seulement pour s'entraîner. Écartés : `6ddd7dfc` (une variation sur
quatre en fonction de n ; sert en Terminale), `f11b9fd9` et `f1a41dfa` (cours), `6dd2f133` (probabilités totales, pas de
niveau 2de).

**Tests de dépistage : validé par David le 2026-12-30.** 8 modèles à créer. Aucun modèle publié n'est modifié.

26. Sensibilité, spécificité, faux positifs, faux négatifs
    - M'entraîner : `f571d3a5`, et les deux modèles neufs.
    - Me tester, à créer : un pourcentage est donné par une phrase, dire ce qu'il mesure ; tableau d'effectifs donné, trouver
      le nombre de faux positifs ou de faux négatifs.
27. Construire le tableau d'effectifs d'un test
    - M'entraîner : les deux modèles neufs.
    - Me tester, à créer : test médical, sensibilité et spécificité données ; autre situation (alarme, contrôle, fraude), avec
      le pourcentage d'alertes à tort (erreur : pourcentage pris sur toute la population).
28. Probabilité d'être malade quand le test est positif
    - M'entraîner : `9e85acd7`, `94b22887`, `6e1f606a`, et les deux modèles neufs.
    - Me tester, à créer : le tableau est donné ; seuls les pourcentages sont donnés, une seule question, sans étapes
      (erreur : donner la sensibilité).
29. Une affirmation confond-elle « B sachant A » et « A sachant B »
    - M'entraîner : `23b6bb77`, et les deux modèles neufs.
    - Me tester, à créer : une donnée, puis une conclusion : juste ou non, et pourquoi (mêmes choix à chaque question) ; un
      tableau, choisir l'affirmation vraie.

Écartés : `b90cefd3` (cours, avec un calcul de l'objectif 16), `209861fb` et `a9c71276` (probabilités totales).

**Total : 47 modèles à créer, 2 modèles publiés à retoucher (coup de pouce).**
