---
title: Objectifs de « Écrire plus précis que l'unité : les nombres décimaux » (6e)
date: 2027-01-02
status: en cours
---

# Objectifs du chapitre « Écrire plus précis que l'unité : les nombres décimaux » (6e)

## Reprendre ici

- **État** : étape 1 finie, liste de 21 objectifs en 4 groupes validée le 2027-01-02. Étape 2 en cours.
- **Prochaine action** : dès le groupe « Chiffres et rangs » validé, paquets de « Lire et écrire les nombres ».
- **En attente de David** : la validation des paquets de « Chiffres et rangs ».
- **Pièges** : l'objectif 8 touche au point 6-106, relié au chapitre « Calculer une part : fractions et pourcentages »
  (lot `6e-fractions-et-pourcentages`). Le lot `6e-operations-sur-les-decimaux` est en cours dans une autre session :
  la multiplication par 10, 100, 1 000 et par 0,1 est chez lui.
- **Worktree** : `../ubumaths-wt-objectifs-6e-nombres-decimaux`, branche `feat/objectifs-6e-nombres-decimaux`.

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

### Chiffres et rangs (proposés le 2027-01-02, pas encore validés)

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
