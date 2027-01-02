---
title: Objectifs de « Tracer à distance égale : le cercle » (6e)
date: 2027-01-02
status: en cours
---

# Objectifs du chapitre « Tracer à distance égale : le cercle » (6e)

## Reprendre ici

- **État** : 18 objectifs et paquets validés ; 39 modèles neufs en brouillon en prod, rangés et tagués le 2027-01-02 (#5011, #5015,
  migration `20270102111321` appliquée, 39/39 contrôlés en base).
- **Prochaine action** : lire les verdicts (`question_template_reviews`), corriger, puis publication par David (`publier-lot.ts`, trois
  dossiers, après ma simulation) ; ensuite le fichier des objectifs (étape 4 du skill).
- **En attente de David** : relire les 39 brouillons dans `/dev/modeles?statut=draft&point=` `6-160` (6), `6-161` (7), `6-162` (13),
  `6-163` (6), `6-164` (7) ; surtout O10a, O12a et O12b, changés après sa validation.
- **Pièges** : modèle de chapitre en brouillon, lié à aucune classe. Ne plus relancer `g1.py` à `g3.py` (ils effacent les `id`).
- **Worktree** : aucun (retiré au merge de #5015) ; en ouvrir un pour les corrections ou l'étape 4.

Démarche : skill `/objectifs-chapitre`.

## Relevé en prod (2027-01-02)

- Un seul modèle de chapitre de 6e sur ce sujet : `8f1859d2-1577-4b24-b6be-e87e2c4a160b`, en brouillon, aucune classe liée,
  16 séries, aucun document, aucun objectif. La section « Les exercices » existe.
- 5 points du programme, tous attendus : 6-160 à 6-164, sous le même nœud « cercle ».
- 20 modèles publiés sur ces points, tous de 6e : 7 cartes ou vrai ou faux de cours, 6 méthodes, 7 d'exercices
  (`4a86db27`, `3ec74bbc`, `b8939937`, `c9bc598a`, `10d20825`, `48524505`, `2f3da9ce`), dont les variations mélangent
  souvent plusieurs objectifs.
- Gestes déjà employés : tracer un cercle au compas, placer un milieu à la règle graduée.

## Étape 1 : la liste (validée par David le 2027-01-02, telle quelle)

**Utiliser les distances et les milieux**

1. Calculer une longueur quand un point est sur un segment
2. Comparer un trajet direct et un trajet qui fait un détour
3. Dire si un point est sur un segment quand on connaît trois longueurs
4. Calculer une longueur grâce au milieu d'un segment
5. Dire si un point est le milieu d'un segment
6. Placer le milieu d'un segment

**Décrire et tracer un cercle**

7. Reconnaître un rayon, un diamètre, une corde sur une figure
8. Calculer le diamètre quand on connaît le rayon, et inversement
9. Tracer un cercle dont on connaît le centre et le rayon ou le diamètre
10. Tracer un cercle dont un segment donné est un diamètre
11. Retrouver la description d'un cercle déjà tracé
12. Suivre un programme de construction avec plusieurs cercles

**Utiliser un cercle ou un disque pour résoudre un problème de distances**

13. Dire si un point est sur un cercle, à l'intérieur ou à l'extérieur, d'après sa distance au centre
14. Trouver tous les points situés à une distance donnée d'un point, ou plus près
15. Décrire une zone coloriée avec des distances
16. Trouver les points situés à des distances données de deux points
17. Trouver une longueur sur une figure formée de cercles
18. Résoudre un problème de la vie courante avec des distances à un point

### Points du programme

| Objectifs | Point (6-) |
| --------- | ---------- |
| 1 à 3     | 160        |
| 4 à 6     | 161        |
| 7 à 12    | 162        |
| 13 à 15   | 163        |
| 16 à 18   | 164        |

- Les 5 points sont couverts.
- Hors liste : médiatrice, cercle circonscrit, périmètre du disque (autres chapitres de 6e) ; « une corde peut-elle mesurer… ? »
  (`b8939937`), conséquence non citée par le programme.

## Étape 2 : les deux paquets

Un modèle à créer est dans les deux paquets, sauf mention contraire : « Me tester » cache le coup de pouce. Les sept modèles d'exercices
publiés servent à des séries (`3ec74bbc` aussi en 5e et en 4e) et mélangent plusieurs objectifs : ni découpés ni modifiés, « M'entraîner »
seulement. Aucun objectif d'un autre chapitre ne les emploie.

**Utiliser les distances et les milieux : validé par David le 2027-01-02.** 13 modèles à créer.

1. Calculer une longueur quand un point est sur un segment
   - M'entraîner : `4a86db27`, O1a, O1b.
   - Me tester, à créer, sans figure : O1a, les deux morceaux donnés, trouver le tout ; O1b, le tout et un morceau donnés, trouver l'autre
     (piège : additionner).
2. Comparer un trajet direct et un trajet qui fait un détour
   - M'entraîner : `4a86db27`, O2a, O2b.
   - Me tester, à créer : O2a, sur une figure, comparer AC + CB et AB, C sur le segment ou non ; O2b, AC et CB donnés, C hors du segment, « coche
     toutes les longueurs possibles pour AB » (piège : la somme elle-même).
3. Dire si un point est sur un segment quand on connaît trois longueurs
   - M'entraîner : `bdad4a19` (méthode), `4a86db27`, O3a, O3b.
   - Me tester, à créer : O3a, distances de quatre points à A et à B, « coche tous les points du segment [AB] » (piège : point aligné, mais hors du
     segment) ; O3b, trois longueurs, « quel point est entre les deux autres ? », « aucun » compris.
4. Calculer une longueur grâce au milieu d'un segment
   - M'entraîner : `3ec74bbc`, O4a à O4c.
   - Me tester, à créer, sans figure : O4a, le segment donné, trouver sa moitié ; O4b, la moitié donnée, trouver le segment. O4c, milieu d'une
     moitié (deux étapes) : à créer, « M'entraîner » seulement.
5. Dire si un point est le milieu d'un segment
   - M'entraîner : `2a37e79d` (méthode), `3ec74bbc`, O5a, O5b.
   - Me tester, à créer : O5a, quatre figures codées ou cotées, « coche toutes les figures où I est le milieu de [AB] » ; O5b, sans figure, oui, non ou
     « on ne peut pas savoir » (piège : IA = IB seulement).
6. Placer le milieu d'un segment
   - M'entraîner : `30122acc` (méthode), O6a, O6b.
   - Me tester, à créer, l'élève place le point : O6a, à la règle graduée, longueur avec des millimètres ; O6b, sur quadrillage, segment en biais.

Pas pris : `4ad75841` (milieu au compas, avec la médiatrice : autre chapitre), cartes et vrai ou faux de cours.

**Décrire et tracer un cercle : validé par David le 2027-01-02.** 13 modèles à créer.

7. Reconnaître un rayon, un diamètre, une corde sur une figure
   - M'entraîner : `b8939937`, O7a à O7c.
   - Me tester, à créer, même figure (cinq ou six segments) et même énoncé, « coche tous les segments qui sont… » : O7a, des rayons (piège : un
     segment qui part du centre sans atteindre le cercle) ; O7b, des diamètres (piège : une corde proche du centre) ; O7c, des cordes (piège :
     oublier que le diamètre en est une).
8. Calculer le diamètre quand on connaît le rayon, et inversement
   - M'entraîner : `b8939937`, O8a, O8b.
   - Me tester, à créer, sans figure : O8a, le rayon donné ; O8b, le diamètre donné (moitié avec des millimètres).
9. Tracer un cercle dont on connaît le centre et le rayon ou le diamètre
   - M'entraîner : `40b6689d` (méthode), `c9bc598a`, O9a, O9b.
   - Me tester, à créer, l'élève trace : O9a, le rayon donné ; O9b, le diamètre donné (piège : ouvrir le compas du diamètre).
10. Tracer un cercle dont un segment donné est un diamètre
    - M'entraîner : `2ba9aca2` (méthode), `c9bc598a`, O10a.
    - Me tester, à créer, l'élève trace : O10a, segment en biais (piège : piquer le compas sur une extrémité).
11. Retrouver la description d'un cercle déjà tracé
    - M'entraîner : `10d20825`, O11a, O11b.
    - Me tester, à créer, « coche toutes les phrases qui décrivent ce cercle » : O11a, par son centre et un point, ou par un diamètre ; O11b, par une
      longueur écrite sur la figure (piège : rayon et diamètre échangés).
12. Suivre un programme de construction avec plusieurs cercles
    - M'entraîner : `c9bc598a`, O12a à O12c.
    - Me tester, à créer, l'élève trace : O12a, deux cercles de rayons donnés ou passant par un point ; O12b, un cercle de diamètre donné par un
      segment, puis un second cercle. O12c, choisir la figure qui suit le programme : à créer, « M'entraîner » seulement.

`2e15c33a` (tracer un cercle de rayon donné) est de CM1-CM2 et sert à la Préparation : pas pris, O9a demande une ouverture au millimètre.

**Utiliser un cercle ou un disque pour résoudre un problème de distances : validé par David le 2027-01-02.** 13 modèles à créer.

13. Dire si un point est sur un cercle, à l'intérieur ou à l'extérieur, d'après sa distance au centre
    - M'entraîner : `48524505`, O13a, O13b.
    - Me tester, à créer, sans figure : O13a, rayon donné, quatre points, « coche tous les points du disque » (piège : oublier le point qui est sur le
      cercle) ; O13b, diamètre donné, « où est le point M ? » (piège : comparer au diamètre).
14. Trouver tous les points situés à une distance donnée d'un point, ou plus près
    - M'entraîner : `48524505`, O14a, O14b.
    - Me tester, à créer : O14a, à une distance exacte, l'élève trace le cercle ; O14b, « à 3 cm ou moins », quatre figures numérotées, choisir la bonne
      (pièges : le cercle seul, l'extérieur, le disque de diamètre 3 cm).
15. Décrire une zone coloriée avec des distances
    - M'entraîner : `48524505`, `2f3da9ce`, O15a, O15b.
    - Me tester, à créer, « coche toutes les phrases vraies pour un point M de la zone » : O15a, un seul cercle, zone intérieure ou extérieure ; O15b, deux
      cercles, couronne ou partie commune de deux disques.
16. Trouver les points situés à des distances données de deux points
    - M'entraîner : `7fe66b05` (méthode), `2f3da9ce`, O16a à O16c.
    - Me tester, à créer : O16a, l'élève construit un point au compas ; O16b, combien de points conviennent, 0, 1 ou 2 (piège : toujours 2) ; O16c, « au
      plus », choisir la zone parmi des figures numérotées (piège : la réunion des deux disques).
17. Trouver une longueur sur une figure formée de cercles
    - M'entraîner : O17a, O17b. Aucun modèle publié.
    - Me tester, à créer : O17a, cercles de centres A et B qui se coupent en C, trouver un côté ou le périmètre du triangle ABC ; O17b, centres et points
      alignés, ajouter ou enlever des rayons (piège : diamètre pris pour rayon).
18. Résoudre un problème de la vie courante avec des distances à un point
    - M'entraîner : `2f3da9ce`, O18a, O18b.
    - Me tester, à créer : O18a, une condition (portée d'une antenne, arroseur, corde), « coche tout ce qui convient » ; O18b, deux conditions à la fois,
      « moins de… » et « plus de… » (piège : n'en vérifier qu'une).

Total des trois groupes : 39 modèles à créer.

## Étape 3 : les modèles (2027-01-02)

- 39 modèles, 13 par groupe. Specs, sondes et simulation vertes ; toutes les variations vues à l'écran ; réponse juste et
  réponse fausse jouées pour chacun (`essai-du-lot.ts`, et `essai-regle-compas.ts` pour les 9 constructions).
- Trois modèles s'écartent un peu des paquets validés, à cause d'un défaut du site : règle graduée posée, un cercle piqué
  ailleurs qu'au 0 s'accroche au millimètre et non au point touché, sans réglage possible (inscrit au registre des écarts).
  - O10a : segment en biais sur quadrillage, deux points marqués, l'élève reconnaît le centre puis trace (il ne le place plus).
  - O12a, cas 1 : cercle de centre A passant par B, puis cercle de centre B de rayon donné.
  - O12b : le milieu I est donné, l'élève trace les deux cercles au compas seul.
- Pièges neufs, à fondre dans la skill à l'étape 6 : rayon en cm et « passant par » seulement dans une figure composée ; figure à
  construire de 14 cm de large au plus ; un cercle rempli de blanc cache les segments (zone en deux moitiés) ; « point + cercle »
  refusé sur quadrillage, un cercle seul y est permis.
