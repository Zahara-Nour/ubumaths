# Objectifs du chapitre « Faire des parts égales : la division » (6e)

## Reprendre ici

- **État** : étape 1 validée le 2027-01-02 (19 objectifs). Étape 2 : paquets du groupe 1 proposés, pas encore validés.
- **Prochaine action** : après la validation du groupe 1, les paquets de « Problèmes avec un reste ».
- **En attente de David** : valider les paquets du groupe 1 (étape 2, en bas).
- **Pièges** : `d6415687` et `dfb52584` (divisions décimales posées) sont des modèles de CM2, déjà dans les séries du
  chapitre ; à signaler avant de les prendre dans un paquet.
- **Worktree** : `../ubumaths-wt-objectifs-6e-division`, branche `feat/objectifs-6e-division`.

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

**Division euclidienne : proposé le 2027-01-02, NON validé.** 10 modèles à créer. Un modèle publié partagé ne se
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
