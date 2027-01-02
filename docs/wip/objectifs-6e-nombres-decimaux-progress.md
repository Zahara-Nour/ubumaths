---
title: Objectifs de « Écrire plus précis que l'unité : les nombres décimaux » (6e)
date: 2027-01-02
status: en cours
---

# Objectifs du chapitre « Écrire plus précis que l'unité : les nombres décimaux » (6e)

## Reprendre ici

- **État** : liste et paquets validés ; les 34 modèles neufs sont en brouillon en prod, rangés et tagués (PR #5005,
  migration `20270102103103` appliquée le 2027-01-02).
- **Prochaine action** : lire les verdicts de David (`question_template_reviews`), corriger, simuler la publication des
  quatre dossiers et lui donner la commande ; puis étape 4 (fichier des objectifs).
- **En attente de David** : la relecture dans `/dev/modeles`, deux adresses :
  `https://www.chiph.re/dev/modeles?statut=draft&noeud=6~c1718129-d89c-4291-8015-905e41307b0d` (24 modèles) et
  `https://www.chiph.re/dev/modeles?statut=draft&noeud=6~8bd9867e-2828-4155-9027-31de2bedffe8` (10 modèles).
- **Pièges** : l'objectif 8 touche au point 6-106, relié au chapitre « Calculer une part : fractions et pourcentages »
  (lot `6e-fractions-et-pourcentages`). Le lot `6e-operations-sur-les-decimaux` est en cours dans une autre session :
  la multiplication par 10, 100, 1 000 et par 0,1 est chez lui.
- **Worktree** : aucun (retiré au merge) ; en rouvrir un s'il y a des corrections.

Démarche : skill `/objectifs-chapitre`.

## Relevé en prod (2027-01-02)

- Un seul modèle de chapitre : `43097a09-d04c-47d1-b52d-becd26386393`, en brouillon, aucune classe liée, aucun objectif.
  Section « Les exercices » présente.
- 11 points du programme, tous attendus, aucun approfondissement.
- Séries : [`6-nombres-decimaux.json`](../../scripts/series/chapitres/6-nombres-decimaux.json).

## Étape 1 : la liste (validée par David le 2027-01-02, telle quelle)

**Chiffres et rangs**

1. Donner le chiffre d'un rang dans un nombre entier ou décimal
2. Trouver combien il y a de dizaines, de centaines, de dixièmes… dans un nombre
3. Passer d'une unité de numération à une autre
4. Trouver par combien multiplier ou diviser un nombre pour changer le rang d'un chiffre
5. Recomposer un nombre à partir de ses dizaines, unités, dixièmes, centièmes…

**Lire et écrire les nombres**

6. Écrire en chiffres un nombre décimal donné en lettres
7. Écrire un grand nombre, jusqu'aux milliards, en chiffres ou en lettres
8. Passer d'une fraction décimale à l'écriture à virgule, et inversement
9. Reconnaître un nombre décimal
10. Supprimer les zéros inutiles d'un nombre

**Demi-droite graduée**

11. Trouver ce que vaut un petit intervalle d'une graduation
12. Lire l'abscisse d'un point sur une demi-droite graduée
13. Lire l'abscisse d'un point sur une demi-droite agrandie plusieurs fois
14. Placer un point dont l'abscisse est un nombre décimal

**Comparer, encadrer, arrondir**

15. Comparer deux nombres décimaux
16. Ranger une liste de nombres décimaux
17. Résoudre un problème où il faut comparer des nombres décimaux
18. Encadrer un nombre décimal à l'unité, au dixième ou au centième
19. Intercaler un nombre décimal entre deux nombres décimaux
20. Arrondir un nombre décimal à l'unité, au dixième ou au centième
21. Trouver un nombre décimal à partir de son arrondi

### Points du programme

| Objectifs  | Points (6-)                                                      |
| ---------- | ---------------------------------------------------------------- |
| 1, 2       | 101                                                              |
| 3, 4       | 102                                                              |
| 5          | 101, 102                                                         |
| 6          | 101                                                              |
| 7          | 103                                                              |
| 8          | automatisme de 6e ; 106, relié au chapitre « Calculer une part » |
| 9          | 104                                                              |
| 10         | 101                                                              |
| 11, 12, 13 | 108                                                              |
| 14         | 107                                                              |
| 15, 17     | 109                                                              |
| 16         | 110                                                              |
| 18         | 113                                                              |
| 19         | 202                                                              |
| 20, 21     | 111                                                              |

Les 11 points sont couverts.

## Étape 2 : les deux paquets

Les modèles neufs vont dans les deux paquets ; leur coup de pouce n'est vu que dans « M'entraîner ».

### Chiffres et rangs (validés par David le 2027-01-02, reprise de `25b269de` de CM2 comprise)

1. Chiffre d'un rang
   - M'entraîner : `4d825d44`, `9e3a862a` (labyrinthe), `b7d28fdd` (nombre mystère), et les deux modèles neufs.
   - Me tester : **O1a à créer** (nombre décimal ; erreurs : rang voisin, dizaines et dixièmes confondus), **O1b à créer**
     (grand nombre entier, jusqu'aux milliards ; erreur : mauvaise classe).
2. Combien de dizaines, de dixièmes…
   - M'entraîner : `4bcbbaae`, `ff506390` (que faire), et les deux modèles neufs.
   - Me tester : **O2a à créer** (dizaines, centaines, milliers ; erreur : donner le chiffre seul), **O2b à créer**
     (dixièmes, centièmes ; erreur : ne compter que la partie décimale).
3. D'une unité de numération à une autre
   - M'entraîner : `2c5bae8f`, `25b269de` (CM2), et les deux modèles neufs.
   - Me tester : **O3a à créer** (vers une unité plus petite : 3 dizaines = ? dixièmes), **O3b à créer** (vers une unité
     plus grande, résultat parfois décimal : 45 centièmes = ? unité).
4. Changer le rang d'un chiffre
   - M'entraîner : `67954fbb`, et le modèle neuf.
   - Me tester : **O4a à créer** (choisir entre multiplier et diviser, par 10, 100 ou 1 000 ; `67954fbb` donne déjà le sens).
5. Recomposer
   - M'entraîner : `e831225e`, `111ba9c5` (matériel), et les deux modèles neufs.
   - Me tester : **O5a à créer** (unités données en désordre, avec un rang vide ; erreur : zéro oublié), **O5b à créer**
     (34 dixièmes et 5 millièmes ; erreur : 34 écrit après la virgule).

Neuf modèles neufs. `25b269de` n'a pas `6` dans ses niveaux.

### Lire et écrire les nombres (validés par David le 2027-01-02)

6. Écrire en chiffres un nombre décimal donné en lettres
   - M'entraîner : `8166ccbf`, `036e0ae5` (étapes à ranger), et les deux modèles neufs.
   - Me tester : **O6a à créer** (« douze unités et cinq centièmes » ; erreur : 12,5), **O6b à créer** (« trois-mille-quarante
     virgule zéro sept » ; erreur : zéros de la partie entière oubliés).
7. Grand nombre, en chiffres ou en lettres
   - M'entraîner : `8d7edbde`, `e76ab26f`, `df5b75e6` (classe vide), et les deux modèles neufs.
   - Me tester : **O7a à créer** (des lettres aux chiffres, avec une classe vide ou incomplète ; erreur : zéros oubliés),
     **O7b à créer** (des chiffres aux lettres, choisir la bonne écriture ; erreur : millions et milliards confondus).
8. Fraction décimale et écriture à virgule
   - M'entraîner : `a2ae7206`, et les trois modèles neufs.
   - Me tester : **O8a à créer** (407/100 = ?), **O8b à créer** (4,07 = ?/100), **O8c à créer** (4 + 1/10 + 7/1000 ; erreur :
     rang vide oublié).
9. Reconnaître un nombre décimal
   - M'entraîner : `d7781eed`, `e7bb7be4` (que chercher), et le modèle neuf.
   - Me tester : **O9a à créer** (cocher les nombres décimaux : entier, écriture à virgule, 3/100, 7/20, 1/3 ; erreurs :
     écarter un entier ou 7/20, garder 1/3).
10. Zéros inutiles
    - M'entraîner et Me tester : `d9c8ff67` (un seul type de question, déjà séparé).

Huit modèles neufs. `5077e030` et `48a4d101` (poser la division) restent au chapitre « Mesurer ce qui ne tombe pas juste ».
`a2ae7206` n'est dans aucune série ; le lot `6e-fractions-et-pourcentages` peut aussi le prendre.

### Demi-droite graduée (validés par David le 2027-01-02)

11. Ce que vaut un petit intervalle
    - M'entraîner : `b7c38273` (comment trouver), et les deux modèles neufs.
    - Me tester : **O11a à créer** (partage en 10, entre deux entiers, deux dixièmes ou deux centièmes ; erreur : un rang
      d'écart), **O11b à créer** (partage en 2, 4 ou 5 ; erreurs : 0,1 d'office, traits comptés au lieu des intervalles).
12. Lire une abscisse
    - M'entraîner : `8adac6d1`, et les deux modèles neufs.
    - Me tester : **O12a à créer** (partage en 10, au dixième ou au centième), **O12b à créer** (partage en 2, 4 ou 5).
13. Demi-droite agrandie plusieurs fois
    - M'entraîner : `6dba93c8`, et le modèle neuf.
    - Me tester : **O13a à créer** (deux agrandissements, jusqu'au millième ; erreur : s'arrêter au premier).
14. Placer un point
    - M'entraîner : `0ce253ea`, `030468ec` (que faire au centième), et les deux modèles neufs.
    - Me tester : **O14a à créer** (partage en 10, au dixième ou au centième), **O14b à créer** (partage en 2, 4 ou 5).

Sept modèles neufs. Écarté : `df574c92` (axe vertical d'un diagramme, chapitre « Mesurer la chance »).

### Comparer, encadrer, arrondir (validés par David le 2027-01-02)

15. Comparer deux nombres décimaux
    - M'entraîner : `a1b46489`, `6d2b7f6c` (étapes), `ef73bd99` (quel raisonnement), et les deux modèles neufs.
    - Me tester : **O15a à créer** (4,7 et 4,25 ; erreur : le plus long est le plus grand), **O15b à créer** (3,5, 3,50 et
      3,05 ; erreur : tous les zéros comptent, ou aucun).
16. Ranger une liste
    - M'entraîner et Me tester : `92db5823` (un seul type de question).
17. Problème où il faut comparer
    - M'entraîner : `141acd14` (nombres fixes), et les deux modèles neufs.
    - Me tester : **O17a à créer** (qui a sauté le plus loin, quel prix est le plus bas), **O17b à créer** (classer une
      course ; erreur : le plus grand temps donné premier).
18. Encadrer
    - M'entraîner : `030e3554`, et les deux modèles neufs.
    - Me tester : **O18a à créer** (sans retenue ; erreur : mauvais rang), **O18b à créer** (5,97 au dixième ; erreur :
      « 5,10 »).
19. Intercaler
    - M'entraîner : `2e982062`, `e7df72a6` (que faire).
    - Me tester : `2e982062` (un seul type de question).
20. Arrondir
    - M'entraîner : `e75cb1a3`, `2968507d` (quel chiffre regarder), et les deux modèles neufs.
    - Me tester : **O20a à créer** (à l'unité, au dixième, au centième ; erreur : tronquer), **O20b à créer** (avec un 9 :
      5,97 au dixième ; erreur : retenue oubliée).
21. Retrouver un nombre à partir de son arrondi
    - M'entraîner et Me tester, à créer : **O21a** (cocher les nombres dont l'arrondi au dixième est 3,5), **O21b** (en écrire
      un, différent de 3,5 ; toute réponse juste est acceptée).

Dix modèles neufs. Total du chapitre : 9 + 8 + 7 + 10 = 34.

## Étape 3 : les modèles (2027-01-02)

Quatre dossiers `scripts/questions/6-objectifs-nombres-decimaux-<groupe>/` : `rangs` (9), `ecritures` (8), `droite` (7),
`comparer` (10). Générés par `docs/wip/questions/objectifs-6e-nombres-decimaux/g1.py` à `g4.py`.

- Simulation en prod : 34 modèles acceptés, aucun homonyme. Droites graduées : 2 100 tirages, 0 problème.
- Une variation au moins de chaque modèle photographiée au format téléphone, énoncé et correction.
- Joués dans l'aperçu local, une réponse juste puis une fausse : 32 par `essai-du-lot.ts`, les 2 « placer » par `placer.ts`.
- Espaces : affichés dès 4 chiffres, mais une réponse écrite sans espace est juste. « 6,0 » est accepté quand on arrondit
  ou encadre avec un 9 (O18b, O20b).
- O3b, O11, O12, O13 demandent l'écriture décimale : une fraction y vaut la moitié des points.
- O21b : aucune erreur prévue (le juge ne l'admet pas pour une case à plusieurs bonnes réponses), un seul message.
