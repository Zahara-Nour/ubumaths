---
title: Objectifs de « Simuler pour prévoir : les probabilités » (3e)
date: 2027-01-01
status: en cours
---

# Objectifs du chapitre « Simuler pour prévoir : les probabilités » (3e)

## Reprendre ici

_Mis à jour le 2027-01-02._

- **État** : 18 objectifs et paquets validés le 2027-01-02 ; 35 modèles neufs sur `main` (PR #5003), créés en brouillon en prod
  par David le 2027-01-02, `id` dans les JSON ; migration de rangement `20270102103136` écrite (test vert, rouge sans elle, revue sans blocage).
- **Prochaine action** : PR de rangement mergée, `db:migrate` (lister avant : 3 autres sessions en ont une du même jour), contrôle en
  prod, puis adresses `/dev/modeles` à David.
- **En attente de David** : rien avant le rangement ; ensuite la relecture, puis la publication.
- **Vérifié** : specs vertes, 32 modèles joués en local (juste et faux), 35 vus au format iPhone. **Pas joué** : les 3
  programmes en blocs à assembler (O18a à O18c), à essayer par David.
- **Pièges** : `b28ed4fa` (Deux épreuves) et `abd1eeb7` (Contraire, réunion, intersection) sont des modèles de 4e, partagés :
  créer à côté, jamais découper sur place.
- **Worktree** : `../ubumaths-wt-objectifs-3e-probabilites`, branche `feat/objectifs-3e-probabilites-rangement`, retiré au merge.

Démarche : skill `/objectifs-chapitre`. Voisin : [probabilités de 2de](../archive/wip/objectifs-2de-probabilites-progress.md).

## Relevé en prod (2027-01-01)

- Un seul modèle de chapitre de probabilités en 3e : `6ea00eac-5232-417d-8c4e-86231fa6843c`, en brouillon, aucune classe liée.
- 4 points du programme (3-033, 034, 035, 051), tous attendus, aucun approfondissement.
- Séries : [`3-probabilites.json`](../../scripts/series/chapitres/3-probabilites.json).
- Livret d'accompagnement du cycle 4 (p. 38) : en 3e, « ou », « et », « ou exclusif » ; expériences à deux épreuves
  indépendantes avec un arbre de dénombrement ou un tableau.

## Étape 1 : la liste (validée par David le 2027-01-02, telle quelle)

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
18. Écrire un programme qui simule une expérience aléatoire (ajouté à l'étape 2, validé le 2027-01-02)

### Points du programme

| Objectifs      | Points (3-)                                      |
| -------------- | ------------------------------------------------ |
| 1, 2, 3, 4, 5  | 033                                              |
| 6, 7, 8        | 033 (livret : deux épreuves, arbres et tableaux) |
| 9, 14          | 034                                              |
| 10, 11, 12, 13 | 035                                              |
| 15, 16, 18     | 034, 051                                         |
| 17             | 034, 035                                         |

Les 4 points sont couverts. Hors de la liste : écrire un évènement comme un ensemble d'issues, évènement contraire, probabilité à
une seule épreuve (4e, dans « Préparation ») ; écrire en entier un programme de simulation.

Vérifié le 2027-01-02 : le bloc `calcul` (`niveau: 3e`, outil 125) **corrige** un programme à assembler avec « nombre aléatoire », en
comparant les résultats et leurs chances. Un 18e objectif, « Écrire un programme qui simule une expérience aléatoire », est donc
possible : validé par David le 2027-01-02.

## Étape 2 : les deux paquets

Les modèles neufs vont dans les deux paquets ; leur coup de pouce n'est vu que dans « M'entraîner ».

**« A et B », « A ou B » : validé par David le 2027-01-02.** 13 modèles à créer.

1. « A ou B », les trois autres connues
   - Me tester, à créer : O1a probabilités données ; O1b évènements incompatibles ; O1c situation racontée, en pourcentages.
     Erreurs : « A et B » non retirée, ajoutée, ou retirée deux fois ; produit.
2. « A et B », ou A, les autres connues
   - Me tester, à créer : O2a P(A et B) ; O2b P(A) ; O2c situation racontée (« au moins un des deux »). Erreurs : une seule
     probabilité retirée, soustraction à l'envers, « A et B » oubliée.
3. « A ou B, mais pas les deux »
   - Me tester, à créer : O3a probabilités données ; O3b issues à compter. Erreurs : « A ou B » ordinaire, un seul côté compté.
4. En comptant les issues
   - M'entraîner : `bbbb824e` (les étapes).
   - Me tester, à créer : O4a « A et B » ; O4b « A ou B ». Erreurs : « et » et « ou » confondus, issues communes comptées deux fois.
5. Dans un tableau d'effectifs
   - M'entraîner : `d6143143` (quelles cases additionner).
   - Me tester, à créer : O5a « A et B » ; O5b « A ou B » ; O5c une case à retrouver d'abord. Erreurs : division par le total de
     la ligne ou de la colonne, case commune comptée deux fois.

Écartés, ils restent dans leurs séries : `cd2ffd9b` (mêle 1, 2, 3 et 4 ; sert aussi en 2de et 1re G), `2c0bc696` (mêle 3 et 5 ; idem),
`ff9aafea` (mêle 1 et 2), `51eae167` (4e), `abd1eeb7` (4e, écrire un ensemble).

**Deux épreuves à la suite : validé par David le 2027-01-02.** 9 modèles à créer. Toujours des épreuves indépendantes (avec remise).

6. Nombre d'issues
   - Me tester, à créer : O6a deux objets différents (pièce et dé, menu) ; O6b deux fois le même objet. Erreurs : nombres
     additionnés, (1 ; 2) et (2 ; 1) confondues.
7. Calculer une probabilité
   - M'entraîner : `b28ed4fa`, `805fc434` (4e).
   - Me tester, à créer : O7a deux dés ou deux roues (somme, écart, double) ; O7b une pièce puis une urne, arbre donné ; O7c une
     urne à plusieurs boules de la même couleur. Erreurs : sommes ou couleurs prises pour des issues de même chance, total additionné.
8. « Au moins un… »
   - Me tester, à créer : O8a deux dés ou deux pièces ; O8b deux tirages avec remise. Erreurs : probabilités additionnées,
     exactement un, les deux.
9. Épreuves indépendantes
   - M'entraîner : `56a8a031` (vrai ou faux ; une question sur quatre porte sur la simulation).
   - Me tester, à créer : O9a avec ou sans remise, objets différents ; O9b probabilité au lancer suivant après une série (erreur :
     la pièce « se rattrape »).

Écarté : `bfb21166` (mêle 7 et 8, « et », « ou » ; difficile ; reste dans le Bilan).

**Fréquence et probabilité : validé par David le 2027-01-02, modèles de 2de repris tels quels compris.** 2 modèles à créer ; 5 modèles de 2de repris tels quels (`grades` = 2
seulement, à dire à David ; énoncés sans Python ni notion de 2de, coup de pouce déjà là).

10. Estimer une probabilité
    - Les deux paquets : `d6d14b59` (2de, cas 1). Erreurs : effectif recopié, une chance sur deux.
11. L'estimation la plus fiable
    - M'entraîner : `302655b9`, `84f79eda` (3e), `a3952700` (2de, quelle fréquence vient de la plus longue série), et le suivant.
    - Me tester : `8b97db2e` (2de, cas 2).
12. Prévoir environ combien de fois
    - Les deux paquets : `5015bd66` (probabilité à calculer), `a57e03f2` (à estimer d'abord), tous deux de 2de.
13. Des résultats qui font douter
    - M'entraîner : `818ef381` (6e).
    - Me tester, à créer : O13a pièce, roue ou urne, effectif donné, trois conclusions possibles (trop peu d'essais, rien ne montre,
      sans doute faux) ; O13b deux dés, lequel est suspect. Erreurs : conclure sur une série courte, attendre l'égalité exacte.

Écartés : `6f76aeac` (mêle 10 et 12), `15cb3a83` (2de, mêle 9, 11 et 13), `bb4dc318` et `17a469bb` (4e, dans Préparation),
`b13443bb` (cours).

**Simuler avec un programme : validé par David le 2027-01-02, objectif 18 compris.** 11 modèles à créer.

14. Choisir le tirage au hasard
    - M'entraîner : `57d6c759`.
    - Me tester, à créer : O14a une épreuve (roue, urne, évènement de probabilité donnée) ; O14b deux épreuves. Erreurs : une borne
      de trop, issues de chances différentes, un seul tirage de 2 à 12 pour deux dés.
15. Quelle expérience simule un programme Scratch
    - M'entraîner : `9f4ddef8`.
    - Me tester, à créer : O15a un tirage et un « si » ; O15b deux tirages. Erreurs : somme de deux dés et double d'un dé confondus.
16. Compléter un programme Scratch
    - M'entraîner : `2e131398`, `982e0271` (4e).
    - Me tester, à créer : O16a un tirage (bornes ou condition) ; O16b deux tirages (condition). Erreurs : « au moins » lu
      « plus de », condition sur un seul dé.
17. De quelle probabilité s'approche la fréquence
    - M'entraîner : `10e7dfde`.
    - Me tester, à créer : O17a un tirage par tour ; O17b deux tirages par tour. Erreurs : contraire, face cherchée recopiée.
18. Écrire un programme qui simule une expérience aléatoire (ajouté le 2027-01-02)
    - Me tester, à créer, bloc `calcul` `niveau: 3e` : O18a une épreuve, avec « si » ; O18b deux épreuves ; O18c compter un
      évènement, nombre de lancers choisi. `essai-du-lot.ts` ne sait pas les jouer : David les essaie à la relecture.

Écartés : `c7928fc7` (mêle 14 et 17), `017bb29c` et `f5fad2c2` (4e).
