# Objectifs du chapitre « Situer et encadrer un nombre : les nombres réels » (2de)

## Reprendre ici

- **État** : étape 3. Les 74 modèles neufs sont en brouillon en prod, rangés et tagués le 2026-12-30 (PR #4855 et #4862, migration
  jouée, 74 contrôlés).
- **Prochaine action** : lire les verdicts en prod (`question_template_reviews`), corriger les « À revoir », puis simuler
  `publier-lot.ts` sur les 5 dossiers `scripts/questions/2de-objectifs-reels-*` ; David publie. Ensuite étape 4 (fichier des objectifs).
- **En attente de David** : relecture des 74 brouillons :
  `/dev/modeles?statut=draft&noeud=2~9bf01295-e760-4f2d-9054-55abe581a376` (Ensembles, 38),
  `/dev/modeles?statut=draft&noeud=2~06ff2476-e4f4-4aab-9673-fc88c4f7aac1` (Logique, 5),
  `/dev/modeles?statut=draft&noeud=2~0049d7a3-e462-42b5-b270-b8a15fcda402` (Valeur absolue, 16 à nous sur 18),
  `/dev/modeles?statut=draft&noeud=2~c1718129-d89c-4291-8015-905e41307b0d` (Numération, 15 à nous sur 19).
  Juger aussi deux coups de pouce déjà en ligne : `30585711` variation 3, `e7db99fc` variation 1.
- **Pièges** : le BO limite la valeur absolue à la distance et aux intervalles de centre donné, « toute autre
  utilisation est hors programme ».
- **Worktree** : retiré après le merge ; en ouvrir un pour la suite (branche `feat/objectifs-2de-nombres-reels-ecriture`).

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre : `ce0c5746-a661-42fa-9cd2-9e5f38aaec5e`, brouillon, 2de, aucune classe liée, aucun
  document, 26 séries, aucun objectif. Pas de doublon en 2de.
- Sections : Préparation, Le cours, Les exercices, Méthodes, Résumé, Bilan.
- Approfondissements, donc jamais des objectifs : balayage de √2 (2-257), développement décimal illimité (2-258) et
  périodique (2-259).

## Étape 1 : la liste (validée par David le 2026-12-29, telle quelle)

**Ensembles et symboles**

1. Choisir le bon symbole entre ∈, ∉, ⊂ et ⊄
2. Écrire la liste des éléments d'un ensemble
3. Trouver la réunion et l'intersection de deux ensembles
4. Reconnaître un ensemble vide

**Ensembles de nombres**

5. Trouver tous les ensembles de nombres auxquels un nombre appartient
6. Trouver le plus petit ensemble de nombres qui contient un nombre
7. Dire si une fraction est un nombre décimal
8. Écrire un nombre décimal sous la forme d'une fraction irréductible
9. Donner la valeur exacte d'une longueur et dire si elle est rationnelle ou irrationnelle
10. Compléter un raisonnement par l'absurde

**Droite graduée et intervalles**

11. Lire l'abscisse d'un point sur une droite graduée
12. Placer un nombre sur une droite graduée
13. Passer d'une inégalité à un intervalle, et inversement
14. Représenter un intervalle sur une droite graduée
15. Dire si un nombre appartient à un intervalle
16. Trouver la réunion et l'intersection de deux intervalles
17. Trouver les nombres qui vérifient deux inégalités reliées par « et » ou par « ou »

**Valeur absolue et distance**

18. Calculer la distance entre deux nombres
19. Calculer une valeur absolue
20. Lire une valeur absolue comme une distance
21. Trouver les nombres situés à une distance donnée d'un nombre
22. Résoudre une inéquation du type |x − a| ⩽ r
23. Écrire un intervalle à l'aide d'une valeur absolue

**Encadrer, arrondir, estimer**

24. Encadrer un nombre par deux décimaux, avec une amplitude donnée
25. Arrondir un nombre
26. Arrondir un résultat avec le bon nombre de chiffres significatifs
27. Estimer un ordre de grandeur
28. Dire si un résultat est vraisemblable

Laissés hors de la liste : |x − a| > r (`37b3a637`), compter les entiers d'un intervalle (`c6634cf8`, possible dans
« M'entraîner » du n° 15), encadrer entre deux puissances de 10 (`9f01ca57`, « M'entraîner » du n° 27), et les
démonstrations « 1/3 n'est pas décimal » et « √2 est irrationnel », qui restent dans la série Démonstrations.

## Étape 2 : les deux paquets

Rien n'est découpé sur place : les « Me tester » sont des modèles neufs, à côté. (vN = variation N)

**Ensembles et symboles : validé par David le 2026-12-29**, coups de pouce compris. 10 modèles à créer.

1. Choisir le bon symbole
   - M'entraîner : `e41081cc`, `c22d387e`, `5062197a`.
   - Me tester, à créer, mêmes quatre choix (∈, ∉, ⊂, ⊄) : un nombre et un ensemble fini ; un ensemble écrit entre
     accolades et un ensemble fini (singleton compris) ; deux ensembles de nombres (ℕ et ℤ).
2. Liste des éléments
   - M'entraîner : `99af2696`.
   - Me tester, à créer : entiers entre deux bornes, l'une comprise, l'autre non ; diviseurs d'un entier ; multiples
     inférieurs à un nombre (0 en est un).
3. Réunion et intersection
   - M'entraîner : `9724dc3d`, `0598a535`.
   - Me tester, à créer, réunion et intersection demandées ensemble : ensembles donnés par leur liste ; ensembles
     décrits par une phrase.
4. Ensemble vide
   - M'entraîner : `e7db99fc`.
   - Me tester, à créer : cocher les ensembles vides parmi plusieurs ({0} n'en est pas un) ; écrire un ensemble qui peut
     être vide.

Un coup de pouce à ajouter : les 7 modèles publiés ci-dessus n'en ont aucun. `9724dc3d`, `0598a535`,
`e7db99fc` et `e41081cc` servent aussi à « Term Spé · Préparation · Ensembles ».

**Ensembles de nombres : validé par David le 2026-12-29**, coups de pouce compris. 15 modèles à créer.

5. Tous les ensembles
   - M'entraîner : `5b20321f`.
   - Me tester, à créer, même question et mêmes cinq cases à cocher : fraction qui n'est pas un entier (décimale ou non) ;
     fraction qui se simplifie en un entier, positif ou négatif ; racine carrée, d'un carré parfait ou non.
6. Le plus petit ensemble
   - M'entraîner : `bfcbf381`, `da94a049`.
   - Me tester, à créer, même question et mêmes cinq choix : fraction ; racine carrée ; résultat d'un calcul.
7. Fraction décimale ou non
   - M'entraîner : `d7392618`, `a1a20304`.
   - Me tester, à créer, cocher les nombres décimaux : fractions irréductibles ; fractions à simplifier d'abord.
8. Décimal en fraction irréductible
   - M'entraîner : `b6ece43a`.
   - Me tester, à créer : un chiffre après la virgule, signe compris ; deux ou trois chiffres, avec un zéro.
9. Longueur exacte, rationnelle ou non
   - M'entraîner : `30585711`.
   - Me tester, à créer, la longueur puis « rationnelle ou irrationnelle » : hypoténuse d'un triangle rectangle ; côté d'un
     carré d'aire donnée ; périmètre d'un cercle.
10. Raisonnement par l'absurde
    - M'entraîner : `d9a627e4`.
    - Me tester, à créer, avec d'autres propriétés : choisir la phrase de départ ; remettre les étapes dans l'ordre.

Un coup de pouce à ajouter : `da94a049`, `d7392618`, `b6ece43a`, `30585711`, `d9a627e4`.

**Droite graduée et intervalles : validé par David le 2026-12-29**, coups de pouce compris. 18 modèles à créer.

11. Lire l'abscisse d'un point
    - M'entraîner : `a692569a`.
    - Me tester, à créer, nombres négatifs compris : graduation en dixièmes ; en tiers, quarts ou cinquièmes (réponse en
      fraction) ; graduation fine entre deux décimaux.
12. Placer un nombre
    - M'entraîner : `3b0a04c0`.
    - Me tester, à créer : un décimal négatif ; une fraction, positive ou négative.
13. Inégalité et intervalle
    - M'entraîner : `b720edd7`.
    - Me tester, à créer : encadrement → intervalle ; une seule inégalité → intervalle avec l'infini ; intervalle →
      inégalité.
14. Représenter un intervalle
    - M'entraîner : `2069ac7e` (sa v5 représente |x − a| ⩽ r, vu au groupe suivant).
    - Me tester, à créer : intervalle borné ; intervalle avec l'infini.
15. Appartenir à un intervalle
    - M'entraîner : `98eee50d`, `c6634cf8`.
    - Me tester, à créer, cocher les nombres de l'intervalle : entiers et décimaux, bornes comprises ; fractions, racines
      carrées et π.
16. Réunion et intersection
    - M'entraîner : `8c31675a` (sa v3 porte sur le complémentaire).
    - Me tester, à créer, les deux demandées ensemble : intervalles qui se chevauchent ; intervalles disjoints ou l'un
      dans l'autre ; intervalles avec l'infini.
17. « Et », « ou »
    - M'entraîner : `219c9470`, `1e9a534f`, `6c3ee9e6`, `55341e85`.
    - Me tester, à créer, même énoncé : « et », sens contraires ; « ou », sens contraires ; deux inégalités de même sens.

Un coup de pouce à ajouter : `8c31675a`, `98eee50d`, `219c9470`, `1e9a534f`, `6c3ee9e6`, `55341e85`.

**Valeur absolue et distance : validé par David le 2026-12-29**, coups de pouce compris. 16 modèles à créer.

18. Distance entre deux nombres
    - M'entraîner : `a0018475`.
    - Me tester, à créer, même question : signes contraires ; deux négatifs ; fractions.
19. Calculer une valeur absolue
    - M'entraîner : `d540f96e`, `d03e49c0`, `896125d8`, `6ece66a6`.
    - Me tester, à créer : un calcul entre les barres ; un nombre avec √ ou π.
20. Lire une valeur absolue comme une distance
    - M'entraîner : `ee7593cb`, `a0018475`.
    - Me tester, à créer : |x + a| ou |x − a|, distance entre x et quel nombre ; écrire la distance entre x et un nombre ;
      traduire une phrase en inéquation.
21. Nombres à une distance donnée
    - M'entraîner : `939153b6`, `62b99aa7`.
    - Me tester, à créer : la question en phrase ; l'équation |x − a| = r, centre négatif compris.
22. |x − a| ⩽ r
    - M'entraîner : `f4a12cab`, `87f8412c`, `7af29344` (sa v2 porte sur ⩾).
    - Me tester, à créer : |x − a| ⩽ r ; |x + a| < r ; représenter les solutions sur une droite graduée.
23. Intervalle → valeur absolue
    - M'entraîner : `f4a12cab` (v3) et un modèle neuf avec coup de pouce, centre et rayon d'abord.
    - Me tester, à créer : donner a et r ; écrire l'inéquation entière, centre négatif ou décimal.

Un coup de pouce à ajouter : `d540f96e`, `6ece66a6`, `939153b6`, `62b99aa7`, `f4a12cab`. Dans aucun paquet : `226e5b3b` (trop
facile), `d6a810f4` (|x + a| selon le signe, hors programme), `37b3a637`.

**Encadrer, arrondir, estimer : validé par David le 2026-12-29**, correction de `22b0a9d6` et coup de pouce compris. 15 modèles
à créer (74 en tout).

24. Encadrer par deux décimaux
    - M'entraîner : `c99ae1e8`, `7d411132`.
    - Me tester, à créer : amplitude 10⁻ⁿ, nombre positif ; nombre négatif ; √n entre deux entiers consécutifs.
25. Arrondir
    - M'entraîner : `10a51999`.
    - Me tester, à créer : un décimal, au rang demandé ; un arrondi avec retenue (2,996 au centième) ; une racine carrée ou un
      quotient, à la calculatrice.
26. Chiffres significatifs
    - M'entraîner : `22a0b1d5`, `abdbdf17`, `da2446fe`, `22b0a9d6` (v3 à corriger d'abord).
    - Me tester, à créer : arrondir à un nombre donné de chiffres significatifs ; résultat d'une mesure physique ; longueur ou
      aire en géométrie.
27. Ordre de grandeur
    - M'entraîner : `76fad8ba`, `9f01ca57`.
    - Me tester, à créer : produit ; quotient ; nombres écrits avec des puissances de 10.
28. Vraisemblable ou non
    - M'entraîner : `ca1a1201`, `c1efaedb`, `5f2ba24a`.
    - Me tester, à créer, un choix parmi quatre : le calcul dont le résultat affiché est faux ; la valeur vraisemblable d'une
      grandeur ; le résultat impossible (probabilité, moyenne, longueur).

Un coup de pouce à ajouter : `22b0a9d6`. Sa v3 est à corriger : elle annonce des mesures à trois chiffres significatifs, mais 3,5 h
et 4,5 h n'en ont que deux ; et 70 et 90 devraient s'écrire 70,0 et 90,0.

## Étape 3 : les modèles (écrits le 2026-12-29)

- Dossiers `scripts/questions/2de-objectifs-reels-<groupe>/` : ensembles (10), nombres (15), intervalles (18), valeur-absolue
  (16), encadrer-arrondir (15). Générateurs : `docs/wip/questions/objectifs-2de-reels-*.py` (relancer garde les `id` ; passer
  ensuite prettier).
- Publiés : `scripts/questions/2de-objectifs-reels-publies/` (24), coup de pouce ajouté à chaque variation, et v3 de
  `22b0a9d6` corrigée ; migration `20261229222256_questions_2de_objectifs_reels_publies_contenu.sql`.
- Vérifié : specs 74/74, simulation de création contre la prod sans refus, test d'intégration de la migration.
- Vu à l'écran (format iPhone, base locale) : l'énoncé et la correction de chaque variation des 74 modèles, un tirage chacune.
  **Pas vu** : la saisie au doigt, les coups de pouce ouverts, les 24 publiés avec leur coup de pouce.
- Paquet : O23a (centre et rayon) va dans « M'entraîner » seulement ; « Me tester » de l'objectif 23 = O23b et O23c.
