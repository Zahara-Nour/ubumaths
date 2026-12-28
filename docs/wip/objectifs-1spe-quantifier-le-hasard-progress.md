# Objectifs du chapitre « Quantifier le hasard : les probabilités » (1re spé)

## Reprendre ici

- **État** : étapes 1 et 2 finies (validées par David le 2026-12-28). Étape 3 : les 61 modèles sont en prod en
  **brouillon**, rangés et tagués (#4752, #4755, migration `20261228060321` appliquée et vérifiée le 2026-12-28).
- **Prochaine action** : lire les verdicts de David (`question_template_reviews`), corriger ce qui est « À revoir », simuler
  puis faire publier les 6 lots par David (`publier-lot.ts --publier`) ; ensuite étape 4.
- **En attente de David** : la relecture des 61 brouillons, en quatre adresses :
  - conditionnelles et arbres à compléter (13) : <https://www.chiph.re/dev/modeles?statut=draft&noeud=2~87b911ae-e40a-4459-b9cc-a6fd1115c8b2>
  - probabilités totales, indépendance, répétitions (24) : <https://www.chiph.re/dev/modeles?statut=draft&noeud=1_SPE~87b911ae-e40a-4459-b9cc-a6fd1115c8b2>
  - variables aléatoires, lois, espérance (17) : <https://www.chiph.re/dev/modeles?statut=draft&noeud=1_SPE~40a7c860-8472-4303-a39d-34980fa8a200>
  - simulations et échantillons (7) : <https://www.chiph.re/dev/modeles?statut=draft&noeud=1_SPE~392180f1-d2ad-492b-bec2-6a70380a9818>
- **Pièges** : le modèle de chapitre est publié et suivi par 2 classes, les objectifs y arriveront **non publiés**
  (David les publie). Des modèles du chapitre n'ont pas le niveau 1re spé dans leurs `grades` (voir plus bas).
- **Worktree** : retiré au merge ; en rouvrir un du même nom (`../ubumaths-wt-objectifs-1spe-quantifier-le-hasard`) pour
  la suite. Démarche : skill `/objectifs-chapitre`, gabarit
  [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-28, lecture seule)

- Un seul modèle de chapitre de 1re spé sur ce sujet, d'après les titres : `c7546180-0422-4526-a2ec-bf0470f3acfe`,
  publié, 2 classes liées, 4 documents, 22 séries, aucun objectif. Sections : Préparation, Le cours, Les exercices,
  Méthodes, Résumé, Bilan.
- « Répéter une expérience : l'indépendance » (`2410d7cc`, brouillon) est le chapitre de 1re générale : il partage
  sans doute des modèles de questions avec celui-ci (à relever à l'étape 2).
- 41 points du programme reliés : 33 attendus, 8 approfondissements.
- `grades` sans `1_SPE` (2de et 1re générale seulement), liste non exhaustive : `f3e68e4b`, `4016b05c`, `cf548ea1`,
  `77d6fedc`, `289a085b`, `94b22887`, `23b6bb77`, `406224a9`, `31096bae`, `2745226e`, `8513366b`, `462d5ee0`,
  `1317fe6f`. Tous sont déjà dans les séries de ce chapitre.

## Les 33 objectifs (validés par David le 2026-12-28)

**Probabilités conditionnelles**

1. Dire quelle probabilité décrit une phrase ou un pourcentage : celle de A, de « A et B », de B sachant A ou de A sachant B
2. Calculer une probabilité conditionnelle dans un tableau croisé
3. Calculer la probabilité de « A et B » quand je connais celle de B sachant A
4. Calculer la probabilité de B sachant A quand je connais celle de « A et B »

**Arbres pondérés et probabilités totales**

5. Construire un arbre pondéré à partir d'un énoncé
6. Reconnaître une partition de l'univers
7. Calculer la probabilité d'un évènement qui apparait au bout de plusieurs branches d'un arbre
8. Retrouver une probabilité manquante dans un arbre
9. Calculer la probabilité de A sachant B quand l'arbre donne celle de B sachant A
10. Résoudre un problème concret avec des probabilités conditionnelles

**Indépendance et répétitions**

11. Dire si deux évènements sont indépendants
12. Calculer une probabilité avec deux évènements indépendants
13. Représenter deux épreuves indépendantes par un arbre
14. Représenter deux épreuves indépendantes par un tableau
15. Calculer une probabilité dans une succession de deux épreuves indépendantes
16. Compléter l'arbre d'une épreuve de Bernoulli répétée trois ou quatre fois
17. Calculer une probabilité quand on répète une épreuve de Bernoulli, jusqu'à quatre fois

**Variables aléatoires et lois**

18. Donner les valeurs possibles d'une variable aléatoire
19. Passer d'une phrase à une notation comme P(X ≤ 3), et inversement
20. Déterminer la loi d'une variable aléatoire à partir d'un énoncé
21. Calculer la probabilité d'un évènement comme X ≥ 2 à partir de la loi de X
22. Compléter une loi où il manque des probabilités

**Espérance, variance et écart type**

23. Calculer l'espérance d'une variable aléatoire
24. Dire ce que signifie une espérance dans une situation concrète
25. Calculer l'espérance de aX + b quand je connais celle de X
26. Dire si un jeu est favorable, équitable ou défavorable au joueur
27. Trouver la mise ou le prix qui rend un jeu équitable
28. Calculer la variance d'une variable aléatoire
29. Calculer l'écart type d'une variable aléatoire

**Simulations avec Python**

30. Écrire une fonction Python qui simule une variable aléatoire
31. Écrire une fonction Python qui renvoie la moyenne d'un échantillon
32. Calculer l'écart entre la moyenne d'un échantillon et l'espérance
33. Calculer la proportion d'échantillons dont la moyenne est proche de l'espérance

### Couverture du programme

- Les 33 points attendus sont touchés. Deux connaissances ne le sont qu'en partie, car une réponse ne les montre pas :
  la formule de König-Huygens (1SPE-352 ; n° 28 accepte toute méthode) et la variable aléatoire comme fonction
  (1SPE-347 ; n° 18). Elles restent dans les séries de Cours.
- Pas d'objectif pour les 8 approfondissements : Monte-Carlo (1SPE-344, 427), plus de deux épreuves différentes
  (1SPE-345), marches aléatoires (1SPE-346), algorithmes de l'espérance, de la variance et de l'écart type (1SPE-359,
  431), fréquence des lettres (1SPE-360), fonction x ↦ E((X − x)²) (1SPE-361).
- N° 9 n'est pas nommé par le programme de l'année ; il prolonge « distinguer P_A(B) et P_B(A) » et a déjà ses modèles.

## Les deux paquets de chaque objectif (étape 2)

(vN = variation N ; ids courts)

**Probabilités conditionnelles : validé par David le 2026-12-28.** Les 12 modèles existants de ce groupe servent aussi
en 2de et en 1re générale, plusieurs en Terminale : aucun ne se découpe, les 11 nouveaux se créent à côté.

1. Quelle probabilité décrit une phrase ou un pourcentage
   - M'entraîner : `23b6bb77`, `406224a9`, `31096bae`.
   - Me tester, **3 à créer**, même énoncé et mêmes quatre choix (A ; A et B ; B sachant A ; A sachant B) : la phrase donne
     B sachant A ; A sachant B ; A et B.
2. Probabilité conditionnelle dans un tableau croisé
   - M'entraîner : `2745226e`, `4016b05c`, `77d6fedc`, `94b22887`.
   - Me tester : sachant la colonne, `f3e68e4b` ; **2 à créer** : sachant la ligne ; « parmi les… », tableau sans totaux.
3. P(A et B) quand je connais B sachant A
   - M'entraîner : `8513366b` ; **à créer** décimaux et fractions, avec indice (d'après v1 et v3 de `289a085b`).
   - Me tester, **2 à créer** : P(A), P(B) et une conditionnelle donnés, choisir le bon produit ; énoncé en pourcentages
     (d'après v5 de `289a085b`).
4. B sachant A quand je connais P(A et B)
   - M'entraîner : `462d5ee0` ; **à créer** décimaux et fractions, avec indice (d'après v2 et v4 de `289a085b`).
   - Me tester, **2 à créer** : P(A), P(B) et P(A et B) donnés, choisir le bon quotient ; énoncé en pourcentages.

Dans aucun paquet : `289a085b` (mélange les n° 3 et 4 ; reste dans le Bilan) et `cf548ea1` (P(A) et P(A et B) dans un
tableau, programme de 2de).

**Arbres pondérés et probabilités totales : validé par David le 2026-12-28.** Tous les modèles existants servent aussi en
1re générale ou en Terminale, sauf `e0520082` : les 11 nouveaux se créent à côté.

5. Construire un arbre pondéré à partir d'un énoncé
   - M'entraîner : `1317fe6f`, `6dd2f133` (ne corrige que P(D), pas l'arbre).
   - Me tester : que mettre au premier niveau, `1317fe6f` ; **2 à créer**, compléter les pondérations de l'arbre : données
     directes ; une donnée porte sur le contraire (« ne prennent pas… »).
6. Reconnaître une partition de l'univers
   - M'entraîner : `e0520082` (v4 : P(C) par complément).
   - Me tester, **3 à créer** d'après v1 à v3 de `e0520082`, même énoncé et mêmes choix : partition ; deux évènements se
     recoupent ; une issue oubliée.
7. Évènement au bout de plusieurs branches
   - M'entraîner : `ca014a7e`, `57847ca4`, `5ba712bc`.
   - Me tester, **2 à créer** : arbre à deux branches de départ ; à trois branches de départ.
8. Probabilité manquante dans un arbre
   - M'entraîner : `12b902e5`, `0bcf9fae` (v5 sort un peu du sujet : quelle égalité est vraie).
   - Me tester, **2 à créer** : P(A) inconnue au premier niveau (v2) ; inconnue au second niveau (v4).
9. A sachant B quand l'arbre donne B sachant A
   - M'entraîner : `209861fb`, `69a05f98`.
   - Me tester, **2 à créer** : P_B(A) ; sachant le contraire de B.
10. Problème concret
    - M'entraîner et me tester : `2c116f4d` (données directes), `a9c71276` (donnée sur le contraire, faux positifs),
      `201e64fd` (P(A et B) donnée ou demandée). Rien à créer.

**Indépendance et répétitions : validé par David le 2026-12-28.** Tous les modèles existants servent aussi en 1re
générale : les 15 nouveaux se créent à côté. `3b882e87` et `f213edb3` n'ont que `1_GEN` et ne sont pas encore dans ce
chapitre.

11. Dire si deux évènements sont indépendants
    - M'entraîner : `3b882e87`, `ebe7e788` (oui / non), `ab35bb06`.
    - Me tester : tableau d'effectifs, `ab35bb06` ; **3 à créer**, même énoncé (calculer P(A) × P(B), puis conclure) :
      indépendants ; non indépendants ; incompatibles.
12. Calculer avec deux évènements indépendants
    - M'entraîner : `f213edb3`, `36010981`.
    - Me tester : intersection et réunion, `36010981` ; **2 à créer** : retrouver P(B) ; avec un évènement contraire.
13. Deux épreuves indépendantes, arbre
    - M'entraîner : `fe6f5606`.
    - Me tester : deux épreuves différentes, `fe6f5606` ; **à créer** deux tirages avec remise.
14. Deux épreuves indépendantes, tableau
    - M'entraîner : `82e6baff`.
    - Me tester, **2 à créer** : tableau des issues ; tableau des probabilités.
15. Probabilité dans une succession de deux épreuves
    - M'entraîner : `2f4f4ae0`, `22332630`, `d5780995`.
    - Me tester : deux fois et au moins une fois, `d5780995` ; **2 à créer** : exactement une fois, sans arbre donné ; somme
      de deux dés, tableau à faire soi-même.
16. Arbre d'une épreuve de Bernoulli répétée
    - M'entraîner : `42bb2d66`.
    - Me tester, **2 à créer** : trois épreuves, compléter les pondérations ; quatre épreuves, compter les chemins qui
      donnent k succès (vérifier à l'écran si un arbre à 16 chemins tient sur un téléphone).
17. Probabilité d'une répétition, jusqu'à quatre fois
    - M'entraîner : `f2ed0ea0`, `d8c9cb60`.
    - Me tester, **3 à créer** : succès et échecs dans un ordre donné ; exactement k succès ; au moins un succès.

**Variables aléatoires et lois : validé par David le 2026-12-28.** Plusieurs modèles existants servent aussi en
Terminale (Préparation) : les 13 nouveaux se créent à côté.

18. Valeurs possibles d'une variable aléatoire
    - M'entraîner : `477016d2`, `97a4df30`.
    - Me tester, **2 à créer** : gain dont il faut retirer la mise ; gain cumulé sur deux épreuves. Ne pas dire combien il
      y a de valeurs, si une réponse en liste le permet (`97a4df30` montre trois cases).
19. Phrase et notation
    - M'entraîner : `3bd19f82`, `9c04693a`.
    - Me tester, **3 à créer** : « au moins, au plus » vers la notation ; « plus de, moins de » vers la notation ; notation
      vers la phrase.
20. Déterminer une loi
    - M'entraîner : `a362079f`, `97b3a376`, `d683e906`, `505ee05a`.
    - Me tester, **3 à créer**, tableau à compléter : gain après une mise ; nombre de succès en deux épreuves ;
      plusieurs issues donnent la même valeur (deux dés).
21. Évènement comme X ≥ 2 à partir de la loi
    - M'entraîner : `448894f3`, `570f91d5`.
    - Me tester, **3 à créer**, même énoncé : inégalité large ; inégalité stricte ; encadrement.
22. Compléter une loi
    - M'entraîner : `b83f1392`, `f3addbe3`, `7e9b9b32`.
    - Me tester, **2 à créer** : une probabilité manque ; plusieurs s'écrivent avec p (p, 2p, 3p…).

**Espérance, variance et écart type : validé par David le 2026-12-28.** Beaucoup de modèles existants ne posent qu'un
type de question, sans indice écrit : ils servent tels quels dans « Me tester ». 4 à créer.

23. Calculer une espérance
    - M'entraîner : `52798214`, `8354a0e7`, `6fbc355c`, `eafd17a1`.
    - Me tester : loi donnée, `8354a0e7` ; loi à trouver, `6fbc355c` ; mise à retirer, `eafd17a1`. Rien à créer.
24. Dire ce que signifie une espérance
    - M'entraîner et me tester : `a3f92832`. Rien à créer.
25. Espérance de aX + b
    - M'entraîner : `30594039`, `0417223e` (v3 : retrouver E(X), au-delà de l'objectif).
    - Me tester, **2 à créer** : Y = aX + b donnée ; situation concrète où l'élève trouve lui-même a et b.
26. Jeu favorable, équitable ou défavorable
    - M'entraîner : `ee179d98`, `0718f490`.
    - Me tester, **1 à créer** : calculer E(G), puis conclure (`0718f490` seul se devine une fois sur trois).
27. Mise ou prix qui rend un jeu équitable
    - M'entraîner : `a447767a`, `ad555cb1`, `36f37a30`, `d9f62237` (ces deux-là demandent aussi une espérance).
    - Me tester : la mise, `ad555cb1` ; **1 à créer** : le prix qui annule le bénéfice moyen (d'après v2 de `36f37a30`).
28. Variance
    - M'entraîner : `2af6296f`, `58c55bba` (König-Huygens).
    - Me tester : `2af6296f`, toute méthode. Rien à créer.
29. Écart type
    - M'entraîner et me tester : `bad86bec` (valeur exacte), `35ad8891` (valeur arrondie). Rien à créer.

**Simulations avec Python : validé par David le 2026-12-28.** 7 à créer. L'élève écrit du vrai code (`python-a-ecrire`),
essayé avec les mêmes tirages que la solution : le départ doit fixer `u = random()` et l'énoncé dire quel intervalle donne
quelle valeur, sinon une réponse juste écrite autrement serait refusée.

30. Écrire une fonction qui simule une variable aléatoire
    - M'entraîner : `fba4bd3c` (`1_TECHNO` seulement, pas encore dans ce chapitre), `2bf630e5`.
    - Me tester, **2 à créer** : deux valeurs ; trois valeurs (seuils qui se cumulent).
31. Écrire une fonction qui renvoie la moyenne d'un échantillon
    - M'entraîner : `5192e88a`.
    - Me tester, **1 à créer** : `X()` est donnée, écrire `moyenne(n)`.
32. Écart entre la moyenne d'un échantillon et l'espérance
    - M'entraîner : `006fce09`.
    - Me tester, **2 à créer** : la moyenne est donnée ; les valeurs de l'échantillon sont données.
33. Proportion d'échantillons dont la moyenne est proche de l'espérance
    - M'entraîner : `dacb796f`.
    - Me tester, **2 à créer** : à la main, sur une dizaine de moyennes données ; écrire la fonction Python.

## Étape 3 : décisions d'écriture (2026-12-28)

- Fichiers générés par `docs/wip/questions/objectifs-hasard-<groupe>.py` (outils communs : `objectifs_hasard_commun.py`).
  ⚠️ Relancer un script réécrit les fichiers **sans leur `id`** : après la création, ne plus le relancer sans le remettre.
- Objectif 16, quatre épreuves : l'arbre à 16 chemins n'est pas dessiné, l'élève le trace.
- Objectif 18 : une seule réponse, l'ensemble des valeurs ; l'énoncé ne dit pas combien il y en a.
- Objectif 30 : chaque essai Python repart de la même graine, donc `X()` seule serait toujours jugée sur un seul tirage.
  L'élève complète `echantillon(n)`, où `u = random()` est déjà écrit.
- Points de Seconde (2-390, 2-393, 2-395, 2-396) pour les objectifs 1 à 5 : aucun point de 1re spé sur ces notions ;
  ces modèles ont les niveaux `2` et `1_SPE`.
- Non joués à l'écran : 52 modèles (vus, et jugés par leurs réponses de contrôle, mais sans saisie dans la page).
