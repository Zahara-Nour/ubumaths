---
title: Objectifs de « Simuler pour prévoir : les probabilités » (3e)
date: 2027-01-01
status: en cours
---

# Objectifs du chapitre « Simuler pour prévoir : les probabilités » (3e)

## Reprendre ici

_Mis à jour le 2027-01-01._

- **État** : relevé fait ; liste de 17 objectifs proposée (étape 1), pas encore validée.
- **Prochaine action** : après la validation, les paquets du groupe « A et B, A ou B » (étape 2).
- **En attente de David** : la validation de la liste.
- **Pièges** : `b28ed4fa` (Deux épreuves) et `abd1eeb7` (Contraire, réunion, intersection) sont des modèles de 4e, partagés :
  créer à côté, jamais découper sur place.
- **Worktree** : `../ubumaths-wt-objectifs-3e-probabilites`, branche `feat/objectifs-3e-probabilites`.

Démarche : skill `/objectifs-chapitre`. Voisin : [probabilités de 2de](../archive/wip/objectifs-2de-probabilites-progress.md).

## Relevé en prod (2027-01-01)

- Un seul modèle de chapitre de probabilités en 3e : `6ea00eac-5232-417d-8c4e-86231fa6843c`, en brouillon, aucune classe liée.
- 4 points du programme (3-033, 034, 035, 051), tous attendus, aucun approfondissement.
- Séries : [`3-probabilites.json`](../../scripts/series/chapitres/3-probabilites.json).
- Livret d'accompagnement du cycle 4 (p. 38) : en 3e, « ou », « et », « ou exclusif » ; expériences à deux épreuves
  indépendantes avec un arbre de dénombrement ou un tableau.

## Étape 1 : la liste (PROPOSÉE, à valider par David)

**« A et B », « A ou B »**

1. Calculer la probabilité de « A ou B » quand je connais celles de A, de B et de « A et B »
2. Retrouver la probabilité de « A et B », ou celle de A, quand je connais les autres
3. Calculer la probabilité de « A ou B, mais pas les deux »
4. Calculer la probabilité de « A et B » ou de « A ou B » en comptant les issues
5. Calculer la probabilité de « A et B » ou de « A ou B » dans un tableau d'effectifs

**Deux épreuves à la suite**

6. Trouver le nombre d'issues d'une expérience à deux épreuves
7. Calculer une probabilité dans une expérience à deux épreuves
8. Calculer la probabilité d'obtenir « au moins un… » en deux épreuves
9. Dire si deux épreuves sont indépendantes

**Fréquence et probabilité**

10. Estimer une probabilité à partir de résultats observés
11. Choisir l'estimation la plus fiable
12. Prévoir environ combien de fois un évènement se produira
13. Dire si des résultats observés font douter d'une probabilité annoncée

**Simuler avec un programme**

14. Choisir le tirage au hasard qui simule une expérience
15. Dire quelle expérience simule un programme Scratch
16. Compléter un programme Scratch qui simule une expérience et compte un évènement
17. Trouver de quelle probabilité s'approche la fréquence affichée par une simulation

### Points du programme

| Objectifs      | Points (3-)                                      |
| -------------- | ------------------------------------------------ |
| 1, 2, 3, 4, 5  | 033                                              |
| 6, 7, 8        | 033 (livret : deux épreuves, arbres et tableaux) |
| 9, 14          | 034                                              |
| 10, 11, 12, 13 | 035                                              |
| 15, 16         | 034, 051                                         |
| 17             | 034, 035                                         |

Les 4 points sont couverts. Hors de la liste : écrire un évènement comme un ensemble d'issues, évènement contraire, probabilité à
une seule épreuve (4e, dans « Préparation ») ; écrire en entier un programme de simulation (le site ne corrige pas un programme
Scratch qui utilise le hasard : à vérifier à l'étape 2).
