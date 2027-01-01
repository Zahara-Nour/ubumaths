---
title: Objectifs de « Décrire un glissement : translations et vecteurs » (3e)
date: 2027-01-01
status: en cours
---

# Objectifs du chapitre « Décrire un glissement : translations et vecteurs » (3e)

## Reprendre ici

- **État** : étapes 1 et 2 validées. Étape 3 : les 35 modèles sont en prod, en brouillon, rangés et tagués (#4986, #4992, migration
  appliquée le 2027-01-01, relue en base).
- **Prochaine action** : après la relecture, simuler puis faire publier les quatre dossiers (`publier-lot.ts`, David lance) ; étape 4,
  le fichier des objectifs (nouveau worktree).
- **En attente de David** : la relecture des 35 brouillons (validation 3), `https://www.chiph.re/dev/modeles?point=<code>&statut=draft`
  avec `3-024` (13 modèles), `3-025` (8), `3-026` (11), `3-027` (3).
- **Pièges** : les modèles de 4e sur la translation (`e7ef2835`, `0150ef82`…) n'ont pas le niveau 3e ; `1191f8d2`, `d157dfb2`,
  `787cc937`, `ff3bd841`, `fd7b5085`, `c30aba98` servent aussi au chapitre de 2de : ne pas les modifier.
- **Worktree** : aucun (retiré au merge de la #4992) ; en rouvrir un pour l'étape 4.

Démarche : skill `/objectifs-chapitre`.

## Relevé en prod (2027-01-01)

- Un seul modèle de chapitre de 3e sur ce sujet : `8a50c265-45bf-4a78-830b-c321b00a7e70`, en brouillon, aucune classe liée,
  17 séries, aucun document, aucun objectif. La section « Les exercices » existe.
- 4 points du programme, tous attendus : 3-024, 3-025, 3-026, 3-027.
- Gestes déjà employés en 2de : l'élève place un point (`placer:`), trace une flèche (`tracer: vecteur`).

## Étape 1 : la liste (validée par David le 2027-01-01, telle quelle)

**Utiliser une translation**

1. Construire l'image d'un point par une translation
2. Construire l'image d'une figure par une translation
3. Calculer les coordonnées de l'image d'un point par une translation
4. Trouver une longueur, un angle ou une aire grâce à une translation
5. Reconnaître un parallélogramme à partir d'une translation

**Reconnaître et utiliser des vecteurs égaux**

6. Reconnaître des vecteurs égaux sur une figure
7. Reconnaître des vecteurs opposés sur une figure
8. Placer un point défini par une égalité de vecteurs
9. Passer d'une égalité de vecteurs à un parallélogramme, et inversement
10. Traduire « I est le milieu de [AB] » par une égalité de vecteurs

**Ajouter des vecteurs**

11. Trouver l'image d'un point par deux translations à la suite
12. Construire la somme de deux vecteurs
13. Trouver sur une figure un vecteur égal à une somme
14. Simplifier une somme de vecteurs avec la relation de Chasles
15. Compléter une égalité avec la relation de Chasles

**Résoudre un problème avec des translations ou des vecteurs**

16. Trouver l'image d'un motif dans une frise ou un pavage
17. Trouver la translation qui transforme un motif en un autre
18. Remplacer plusieurs déplacements par un seul, ou trouver celui qui ramène au départ
19. Calculer la distance entre le départ et l'arrivée après deux déplacements
20. Prouver avec des vecteurs qu'un quadrilatère est un parallélogramme ou qu'un point est un milieu

### Points du programme

| Objectifs       | Points (3-) |
| --------------- | ----------- |
| 1 à 5, 16, 17   | 024         |
| 6 à 10, 20      | 025         |
| 11 à 13, 18, 19 | 026         |
| 14, 15, 18, 20  | 027         |

- Les 4 points sont couverts ; le vecteur nul passe par les n° 14, 15 et 18.
- Le n° 4 reprend une propriété de 4e (4-032). Le n° 19 utilise le théorème de Pythagore.
- Hors liste : coordonnées d'un vecteur, produit par un nombre, norme (programme de 2de) ; fractales (prolongement).

## Étape 2 : les deux paquets

Un modèle à créer est dans les deux paquets, sauf mention contraire : « Me tester » cache le coup de pouce.

**Utiliser une translation : validé par David le 2027-01-01, modèles de 4e compris.** 10 modèles à créer.

1. Construire l'image d'un point par une translation
   - M'entraîner : `a24bb462` (quelle démarche), O1a, O1b.
   - Me tester, à créer, même énoncé, l'élève construit : O1a, sur quadrillage ; O1b, sur papier uni, au compas (`verifier: point M' =
translation(M, vecteur=(A, B))`).
2. Construire l'image d'une figure par une translation
   - M'entraîner : `0150ef82` (4e, choisir l'image), O2a, O2b.
   - Me tester, à créer, l'élève trace sur quadrillage : O2a, la flèche est dessinée à côté de la figure ; O2b, la translation transforme un
     sommet de la figure en un point donné (image qui peut chevaucher la figure).
3. Calculer les coordonnées de l'image d'un point
   - M'entraîner : `c30aba98`, `ac665f1e` (bateaux, tapis roulant), O3a.
   - Me tester : `c30aba98` (points lus dans un repère) ; à créer : O3a, coordonnées données sans figure, négatives comprises.
4. Trouver une longueur, un angle ou une aire grâce à une translation
   - M'entraîner : `e7ef2835`, `8b30506f`, `c06a09ce` (4e), O4a à O4c.
   - Me tester, à créer, figure et image, données en trop : O4a, une longueur (piège : la longueur du glissement) ; O4b, un angle
     (piège : un autre angle du triangle) ; O4c, un périmètre ou une aire.
5. Reconnaître un parallélogramme à partir d'une translation
   - M'entraîner : `c8306505`, O5a, O5b.
   - Me tester, à créer : O5a, sans figure, « quel quadrilatère est un parallélogramme ? » (piège : ABCD pour ABDC) ; O5b, sur une figure,
     « coche tous les parallélogrammes ».

`0150ef82`, `e7ef2835`, `8b30506f` et `c06a09ce` sont des modèles de 4e, sans le niveau 3e ; les deux premiers sont déjà dans des séries de
ce chapitre. Aucun modèle publié n'est modifié. `0b5e8250` (pavage) va au n° 16. Pas pris : `5cc5aa3b`, `115afed6` (méthode, 4e), `a32c8fee`
(tortue, 4e), cartes et vrai ou faux de cours.

**Reconnaître et utiliser des vecteurs égaux : validé par David le 2027-01-01, modèles de 2de compris.** 5 modèles à créer.

Quatre modèles de 2de, écrits pour les objectifs de ce niveau, posent exactement ces questions avec des mots de 3e (coups de pouce, corrections et
messages relus dans les JSON) : repris tels quels plutôt que recopiés.

6. Reconnaître des vecteurs égaux sur une figure
   - M'entraîner : `ff3bd841`, `c6109b7d`, `8042b194` (2de).
   - Me tester : `c6109b7d` (flèches sur un quadrillage), `8042b194` (réseau de parallélogrammes). Rien à créer.
7. Reconnaître des vecteurs opposés sur une figure
   - M'entraîner : `ff3bd841`, O7a, O7b.
   - Me tester, à créer, « coche tous les vecteurs opposés à… » : O7a, flèches sur un quadrillage (piège : vecteur égal) ; O7b, réseau de
     parallélogrammes, vecteurs nommés par leurs points (AB et BA compris).
8. Placer un point défini par une égalité de vecteurs
   - M'entraîner : `fd7b5085`, `21a47698`, `900581a8` (2de).
   - Me tester : `21a47698` (CD = AB), `900581a8` (DC = AB), l'élève place le point. Rien à créer.
9. Passer d'une égalité de vecteurs à un parallélogramme, et inversement
   - M'entraîner : `35f4b5cb`, `ff3bd841`, O9a, O9b.
   - Me tester, à créer, sans figure : O9a, une égalité donnée, quel quadrilatère est un parallélogramme ; O9b, un parallélogramme donné,
     « coche toutes les égalités vraies » (piège : l'ordre des lettres).
10. Traduire « I est le milieu de [AB] »
    - M'entraîner : `35f4b5cb`, O10a.
    - Me tester, à créer : O10a, « coche toutes les égalités qui veulent dire que… », sans produit par un nombre (pièges : AI = BI, longueurs
      égales, AI + IB = AB). `ea7e2613` et `58e50dc0` (2de) emploient 2 AI et 1/2 AB : pas pris.

Le vecteur nul est dans `ff3bd841` (AB = 0) ; il revient au groupe 3.

**Ajouter des vecteurs : validé par David le 2027-01-01.** 10 modèles à créer.

11. Trouver l'image d'un point par deux translations à la suite
    - M'entraîner : `787cc937`, `9373d0ae` (coordonnées), O11a, O11b.
    - Me tester, à créer : O11a, flèches u et v sur un quadrillage, l'élève place le point ; O11b, réseau de parallélogrammes, vecteurs nommés par
      leurs points, choisir le point d'arrivée.
12. Construire la somme de deux vecteurs
    - M'entraîner : `b6f715bb` (méthode), `787cc937`, O12a à O12c.
    - Me tester, à créer, même énoncé (« Trace le vecteur u + v à partir du point A »), l'élève trace : O12a, v part de l'extrémité de u ; O12b, vecteurs
      dessinés à deux endroits ; O12c, même origine (parallélogramme). `1326c777` et `56348109` (2de) disent « représentant » : pas pris.
13. Trouver sur une figure un vecteur égal à une somme
    - M'entraîner : `787cc937`, O13a, O13b.
    - Me tester, à créer, réseau de parallélogrammes, « coche tous les vecteurs égaux à… » : O13a, deux vecteurs bout à bout ; O13b, deux vecteurs de même
      origine ou séparés, un vecteur à remplacer par un vecteur égal.
14. Simplifier une somme avec la relation de Chasles
    - M'entraîner : `89f3b8dd` (méthode), `d157dfb2`, `f824c16e` (2de), O14a, O14b.
    - Me tester : `f824c16e` (vecteurs à remettre dans l'ordre, sans différence) ; à créer, mêmes énoncé et présentation : O14a, somme égale au vecteur nul ;
      O14b, somme que Chasles ne simplifie pas (AB + AC, piège : BC). `858f22c4` et `65a221d8` (2de) ont des différences : pas pris.
15. Compléter une égalité avec la relation de Chasles
    - M'entraîner : `89f3b8dd`, `1191f8d2`, O15a.
    - Me tester : `1191f8d2` (la lettre qui manque) ; à créer : O15a, « coche toutes les sommes égales à AC » (pièges : AM + CM, MA + MC).

`f824c16e` : un de ses messages d'erreur dit « remplace « enlever un vecteur » par « ajouter son opposé » » ; il ne sort que si l'élève répond « on ne peut pas
simplifier ».

**Résoudre un problème avec des translations ou des vecteurs : validé par David le 2027-01-01.** 10 modèles à créer.

16. Trouver l'image d'un motif dans une frise ou un pavage
    - M'entraîner : `c8306505`, `0b5e8250`, O16a.
    - Me tester : `0b5e8250` (pavage) ; à créer : O16a, une frise où certains motifs sont retournés.
17. Trouver la translation qui transforme un motif en un autre
    - M'entraîner : `5cc5aa3b` (4e, reconnaître une translation), O17a, O17b.
    - Me tester, à créer : O17a, pavage, « coche tous les vecteurs qui conviennent » (piège : le sens) ; O17b, quadrillage, écrire le nombre de carreaux
      (piège : compter l'espace entre les motifs).
18. Remplacer plusieurs déplacements par un seul, ou trouver celui qui ramène au départ
    - M'entraîner : `cfa9e691`, O18a, O18b.
    - Me tester, à créer, nombres à écrire : O18a, trois déplacements à remplacer par un seul ; O18b, le déplacement qui ramène au départ (piège : le
      déplacement total au lieu de son opposé).
19. Calculer la distance entre le départ et l'arrivée après deux déplacements
    - M'entraîner : `cfa9e691`, O19a, O19b.
    - Me tester, à créer, même question : O19a, directions perpendiculaires (Pythagore, résultat exact) ; O19b, même direction, même sens ou sens
      contraires. Piège commun : ajouter les longueurs.
20. Prouver avec des vecteurs qu'un quadrilatère est un parallélogramme ou qu'un point est un milieu
    - M'entraîner : `35f4b5cb`, O20a à O20c.
    - Me tester, à créer, même question (« Que peut-on prouver ? ») et mêmes sortes de choix, « rien » compris : O20a, un parallélogramme, avec deux égalités
      à enchaîner ; O20b, un milieu. O20c, une preuve dont l'élève range les étapes : à créer, « M'entraîner » seulement.

`cfa9e691` mélange les n° 18 et 19 ; il sert à deux séries : pas découpé, « M'entraîner » seulement.

Total des quatre groupes : 35 modèles à créer.

## Étape 3 : les modèles (2027-01-01)

- Quatre dossiers `scripts/questions/3e-objectifs-vecteurs-{translation,egalite,somme,problemes}/` (10, 5, 10, 10 modèles), générés par
  `docs/wip/questions/objectifs-3e-vecteurs/g1.py` à `g4.py`. ⚠️ Une fois les `id` écrits, ne plus relancer ces scripts.
- Vérifié : simulation contre la prod (0 refus), figures et tirages, chaque variation photographiée à la largeur d'un téléphone.
- Joué dans le navigateur, une réponse juste et une fausse par modèle (`essai-du-lot.ts`) ; les constructions d'images (O1, O2), quatre
  tirages de chaque : `objectifs-3e-vecteurs/essai-translation.ts <dossier local> <sortie> <port>`.
- `tirages.py <dossier>` mesure la part de tirages valides (17 % au moins ici).
- La sonde des écritures ne prouve rien pour ce lot : toutes les réponses à taper sont des entiers.
- Pas plus de quatre navigateurs à la fois sur un même serveur de dev : au-delà, les pages ne répondent plus et les photos échouent.
