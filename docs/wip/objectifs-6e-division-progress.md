# Objectifs du chapitre « Faire des parts égales : la division » (6e)

## Reprendre ici

- **État** : étapes 1 et 2 validées le 2027-01-02. Étape 3 : les 44 modèles sont en prod, en brouillon, rangés et tagués
  (PR #5006 mergée, migration `20270102103146` appliquée). Publication simulée : 44 sur 44. Étape 4 préparée :
  `scripts/objectifs/chapitres/6-division.json` (19 objectifs, section « Les exercices »), refusé tant que les 44 sont en brouillon.
- **Prochaine action** : lire les verdicts (`question_template_reviews`), corriger s'il y en a ; David publie les 4 lots
  (`publier-lot.ts --publier`) ; simuler les objectifs, PR, David lance `creer-objectifs-chapitre.ts --publier`.
- **En attente de David** : la relecture, `/dev/modeles?noeud=6~52e22cd5-41f6-42fc-b5b7-024e84a89e9e&statut=draft` (21) et
  `/dev/modeles?noeud=6~c1a01819-c975-42ac-b756-2d427c826be9&statut=draft` (23). Retrait des 4 séries : à valider à l'étape 5.
- **Pièges** : une fois les ids écrits, ne plus relancer `g1.py` à `g4.py` (ils les effacent). Division posée sur téléphone :
  la grille défile à droite dès que le dividende a 4 chiffres ou des décimales.
- **Worktree** : `../ubumaths-wt-objectifs-6e-division`, branche `feat/objectifs-6e-division-objectifs`.

## Le modèle de chapitre

- `b4817adc-7ae3-4f6c-b9e6-04fd00c67251`, seul modèle de 6e sur ce sujet, en brouillon, lié à aucune classe.
- Points : 6-121, 6-122 (division décimale), 6-123, 6-124 (division euclidienne), tous attendus.
- 13 séries (`scripts/series/chapitres/6-division.json`).
- Exemples officiels : « exemples de mise en œuvre » de 6e (PDF d'Éduscol), pages 3 à 5.

## Étape 1 : la liste (validée par David le 2027-01-02)

**Division euclidienne**

1. Prévoir combien de chiffres aura le quotient d'une division
2. Effectuer une division euclidienne
3. Dire si une égalité est celle d'une division euclidienne, et la corriger
4. Retrouver le nombre de départ quand je connais le diviseur, le quotient et le reste

**Problèmes avec un reste**

5. Trouver combien de groupes complets on peut faire, et combien il reste
6. Trouver combien il faut de boîtes ou de bus pour que tout tienne
7. Trouver combien il manque pour faire un groupe de plus
8. Convertir une durée avec une division (des minutes en heures et minutes, des jours en semaines et jours)
9. Trouver ce qui arrive au bout d'un grand nombre de répétitions (le jour dans 100 jours, la 50e perle d'un motif)

**Diviser un nombre décimal**

10. Diviser de tête un nombre décimal par un nombre entier
11. Diviser un nombre entier en continuant après la virgule
12. Diviser un nombre décimal par un nombre entier inférieur à 10
13. Donner la valeur arrondie d'un quotient qui ne tombe pas juste
14. Retrouver le nombre qui manque dans une division (… ÷ 4 = 2,5)

**Problèmes avec des nombres décimaux**

15. Choisir entre une multiplication et une division
16. Choisir entre une division avec un reste et une division qui continue après la virgule
17. Calculer la valeur d'une part ou le prix d'un objet
18. Calculer un nombre de parts ou une quantité achetée
19. Arrondir le résultat d'un partage comme la situation le demande

Couverture : 6-123 → 1 à 4 ; 6-124 → 5 à 9 et 16 ; 6-121 → 10 à 14 ; 6-122 → 15 à 19.

Laissés de côté : nommer dividende, diviseur, quotient et reste (question de cours) ; diviser par 10, 100, 1 000 et les
ordres de grandeur (chapitre « Prévoir avant de calculer ») ; fraction et quotient, nombre mixte (chapitre des fractions).

## Étape 2 : les paquets

**Division euclidienne : validé par David le 2027-01-02.** 10 modèles à créer. Un modèle publié partagé ne se
découpe pas : `3c9284c5` et `c04b78f8` restent entiers.

1. Prévoir combien de chiffres aura le quotient
   - M'entraîner : `a077fd29` (choix, la réponse est toujours 3 chiffres), O1a, O1b.
   - Me tester, **à créer** : O1a diviseur à un chiffre ; O1b diviseur à deux chiffres. L'élève écrit le nombre.
2. Effectuer une division euclidienne
   - M'entraîner : `3c9284c5` (3 variations, division posée).
   - Me tester, **à créer** : O2a diviseur à un chiffre ; O2b un zéro au quotient ; O2c diviseur à deux chiffres.
3. Dire si une égalité est celle d'une division euclidienne, et la corriger
   - M'entraîner : `595b954a`, `c04b78f8`, O3a.
   - Me tester, **à créer** : O3a choisir la bonne égalité parmi quatre ; O3b corriger une égalité au reste trop grand ;
     O3c dire par quel nombre on divise dans 93 = (12 × 7) + 9 (par 12, pas par 7).
4. Retrouver le nombre de départ
   - M'entraîner et Me tester, **à créer** : O4a avec les nombres seuls ; O4b dans une situation.

**Problèmes avec un reste : validé par David le 2027-01-02.** 11 modèles à créer. `3f4bacc6` mêle les objectifs 5 à 9 :
il reste dans le Bilan et n'entre dans aucun paquet.

5. Groupes complets et reste
   - M'entraîner : `c98c7039` (quelle opération), `1f76360a` (quotient, quotient + 1 ou reste), O5a, O5b.
   - Me tester, **à créer** : O5a combien de groupes de d, et le reste ; O5b partage entre d personnes, et le reste.
6. Combien de boîtes ou de bus pour que tout tienne
   - M'entraîner : `1f76360a`, O6a, O6b.
   - Me tester, **à créer**, même énoncé : O6a il reste quelque chose (quotient + 1) ; O6b la division tombe juste (quotient).
7. Combien il manque pour un groupe de plus
   - M'entraîner, **à créer** : O7b en trois questions (groupes, reste, ce qui manque) ; O7a.
   - Me tester, **à créer** : O7a.
8. Convertir une durée
   - M'entraîner : `156e00d4`, `3e21300d`, `ebdc9d34`, `fc244fa1`.
   - Me tester, **à créer** : O8a minutes en heures et minutes (2 à 9 h) ; O8b heures en jours, jours en semaines.
9. Un grand nombre de répétitions
   - M'entraîner : `c48a6695`, `b407006d` (chapitre des motifs), O9a, O9b.
   - Me tester, **à créer** : O9a le jour dans N jours ; O9b la couleur de la N-ième perle, reste non nul ; O9c même énoncé,
     reste nul (dernière perle du motif).

**Diviser un nombre décimal : validé par David le 2027-01-02.** 11 modèles à créer. `26aceb03` mêle les objectifs 11 à
13 : il reste dans le Bilan et n'entre dans aucun paquet. `dfb52584` et `d6415687` sont des modèles de CM2, pris
seulement dans « M'entraîner » (accepté par David).

10. Diviser de tête
    - M'entraîner : `7f0fbff0` (2,4 ÷ 6), O10a, O10b.
    - Me tester : `7f0fbff0` ; **à créer** : O10a 12,6 ÷ 3 (partie entière non nulle) ; O10b 0,24 ÷ 6 (centièmes).
11. Diviser un nombre entier en continuant après la virgule
    - M'entraîner : `37e0a7f4`, `dfb52584` (CM2), O11a.
    - Me tester, **à créer** : O11a 27 ÷ 4 ; O11b dividende plus petit que le diviseur, 3 ÷ 8.
12. Diviser un nombre décimal par un nombre entier inférieur à 10
    - M'entraîner : `33ea5b73`, `65422e1d`, `d6415687` (CM2), O12a.
    - Me tester, **à créer** : O12a 17,22 ÷ 7 ; O12b un zéro au quotient, 6,12 ÷ 6 ; O12c des zéros à ajouter, 7,3 ÷ 4.
13. Valeur arrondie d'un quotient qui ne tombe pas juste
    - M'entraîner et Me tester, **à créer**, même énoncé : O13a arrondi au-dessus ; O13b arrondi en dessous.
14. Le nombre qui manque dans une division
    - M'entraîner et Me tester, **à créer** : O14a … ÷ 4 = 2,5 ; O14b 10 ÷ … = 2,5.

**Problèmes avec des nombres décimaux : validé par David le 2027-01-02.** 12 modèles à créer. `87cfa41b` mêle les
objectifs 17 et 19 : il reste dans le Bilan et n'entre dans aucun paquet.

15. Choisir entre une multiplication et une division
    - M'entraîner : `521c3ec8`, `607ad9c5` (chapitre des opérations), O15a, O15b.
    - Me tester, **à créer**, mêmes choix partout : O15a le prix d'un objet (÷) ; O15b le prix de plusieurs (×) ; O15c la
      quantité achetée (÷).
16. Choisir entre une division avec un reste et une division qui continue après la virgule
    - M'entraîner : `62178135`, O16a, O16b.
    - Me tester, **à créer**, mêmes choix : O16a le reste a un sens ; O16b on peut partager le reste.
17. La valeur d'une part ou le prix d'un objet
    - M'entraîner et Me tester, **à créer** : O17a dans la même unité ; O17b avec une conversion (1,5 L dans 8 verres, en cL).
18. Un nombre de parts ou une quantité achetée
    - M'entraîner et Me tester, **à créer** : O18a 15,60 € à 3 € le mètre ; O18b des verres de 20 cL dans 1,5 L (7,5).
19. Arrondir comme la situation le demande
    - M'entraîner et Me tester, **à créer** : O19a au plus proche ; O19b en dessous (couper des morceaux) ; O19c au-dessus
      (se cotiser pour payer).
