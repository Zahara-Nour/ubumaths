# Objectifs du chapitre « Modéliser un phénomène discret : les suites » (1re spé)

## Reprendre ici

- **État** : étapes 1 et 2 validées par David le 2026-12-28. Étape 3 : les 86 modèles neufs sont écrits
  (`scripts/questions/1spe-objectifs-suites-<groupe>/`, produits par `docs/wip/questions/objectifs-suites-<groupe>.py`),
  specs vertes, simulation contre la prod sans refus, 86 modèles vus à l'écran en base locale (172 variations, une
  réponse juste jouée pour six types de saisie).
- **Prochaine action** : PR #4756 mergée et migration de rangement en prod (2026-12-28, 86 modèles rangés, tagués, en
  brouillon). Lire les verdicts dans `question_template_reviews`, corriger les « À revoir » (`--mettre-a-jour`), simuler
  `publier-lot.ts` sur les six dossiers, puis étape 4 (fichier d'objectifs).
- **En attente de David** : la relecture des 86 brouillons, trois adresses :
  [Suites](https://www.chiph.re/dev/modeles?statut=draft&verdict=sans&noeud=1_SPE~bfe69202-e5bb-4f9b-9f5e-6ce92f176542) (77, plus un ancien brouillon),
  [Logique](https://www.chiph.re/dev/modeles?statut=draft&verdict=sans&noeud=1_SPE~06ff2476-e4f4-4aab-9673-fc88c4f7aac1) (6),
  [Listes Python](https://www.chiph.re/dev/modeles?statut=draft&verdict=sans&noeud=1_SPE~f104427e-c80c-4880-b58a-c7364d3eeaa2) (3).
- **À dire à la relecture** : O32b coche les phrases qui veulent dire « pour tout » ou « il existe » au lieu de les
  associer (le bloc `associer` exige trois étiquettes).
- **Pièges** : le modèle de chapitre est lié à 2 classes, les objectifs y arriveront non publiés (David les publie).
  Beaucoup de modèles servent aussi en 1re générale et en 1re techno : ne pas les découper sur place.
- **Worktree** : `../ubumaths-wt-objectifs-1spe-suites`, branche `feat/objectifs-1spe-suites`.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-28)

- Un seul modèle de chapitre : `8a9cb8f3-8f01-467f-ae02-67f90f3bc9e1`, publié, 1re spé, 2 classes liées, 5 PDF,
  36 séries, aucun objectif. Pas de doublon en 1re spé.
- Points « attendus » absents de toute série du chapitre : listes Python (206 à 210, 367), quantification implicite
  et négation (203, 204). Des modèles publiés existent pour chacun.

## Étape 1 : la liste (validée par David le 2026-12-28, telle quelle)

**Générer une suite**

1. Calculer un terme d'une suite définie par une formule explicite
2. Calculer un terme d'une suite définie par récurrence
3. Trouver la valeur calculée par un algorithme qui génère une suite
4. Exprimer le terme suivant d'une suite en fonction de n
5. Trouver la formule d'une suite définie par un motif
6. Traduire une situation par une suite

**Graphique, variations et limite**

7. Placer les premiers termes d'une suite sur un graphique
8. Lire un terme d'une suite sur un graphique
9. Associer un nuage de points à la formule d'une suite
10. Étudier le sens de variation d'une suite
11. Choisir la méthode la plus rapide pour étudier le sens de variation d'une suite
12. Trouver à partir de quel rang une suite est croissante ou décroissante
13. Conjecturer la limite d'une suite

**Suites arithmétiques**

14. Reconnaître une suite arithmétique
15. Trouver la raison d'une suite arithmétique
16. Exprimer le terme général d'une suite arithmétique en fonction de n
17. Calculer n'importe quel terme d'une suite arithmétique
18. Donner le sens de variation d'une suite arithmétique
19. Relier une suite arithmétique à une fonction affine
20. Calculer une somme de termes consécutifs d'une suite arithmétique

**Suites géométriques**

21. Reconnaître une suite géométrique
22. Trouver la raison d'une suite géométrique
23. Exprimer le terme général d'une suite géométrique en fonction de n
24. Calculer n'importe quel terme d'une suite géométrique
25. Donner le sens de variation d'une suite géométrique
26. Calculer une somme de termes consécutifs d'une suite géométrique

**Modéliser une évolution**

27. Dire si une situation se modélise par une suite arithmétique, géométrique, ou ni l'une ni l'autre
28. Passer d'un pourcentage d'évolution à la raison d'une suite géométrique, et inversement
29. Calculer la valeur d'un placement à intérêts simples ou composés
30. Calculer un total dans une situation concrète, avec une somme de termes
31. Comparer une évolution à accroissement constant et une évolution à taux constant

**Logique et listes en Python**

32. Repérer un « pour tout » ou un « il existe » sous-entendu dans une phrase
33. Écrire la négation d'une proposition avec « pour tout » ou « il existe »
34. Créer une liste en Python
35. Modifier les éléments d'une liste en Python
36. Parcourir une liste en Python pour compter, additionner ou chercher un élément

### Points du programme

| Objectifs | Points (1SPE-)                                |
| --------- | --------------------------------------------- |
| 1 à 6     | 211, 212, 222, 223, 368 à 370, 375 à 378, 435 |
| 7 à 13    | 219, 220, 221, 231                            |
| 14 à 20   | 213, 215, 224, 226, 228, 371, 372             |
| 21 à 26   | 216, 218, 225, 227, 229, 373                  |
| 27 à 31   | 214, 217, 230, 379                            |
| 32 à 36   | 203, 204, 206 à 210, 367                      |

Attendus sans objectif :

- 232 à 235, les quatre démonstrations : une démonstration n'est pas montrée par un résultat ; les deux séries
  « Démonstrations » restent.
- 374, lien avec la fonction exponentielle : elle n'est pas encore vue ; au chapitre « fonction exponentielle ».

Approfondissements, donc jamais objectifs : 236 à 242, 380, 381 (algorithmes de termes, de sommes, de seuil, de
factorielle, Syracuse et Fibonacci, Hanoï, sommes de carrés et de cubes, emprunt). **Le seuil** n'est au programme que
par ce point : pas d'objectif, les séries « Seuil » restent (liste validée ainsi par David le 2026-12-28).

## Étape 2 : les deux paquets

Relevé du 2026-12-28 : presque tous les modèles du chapitre servent aussi ailleurs (1re générale, préparation de Tle spé,
Tle complémentaires). Donc rien n'est découpé sur place : les « Me tester » sont des modèles neufs, à côté.

**Générer une suite : validé par David le 2026-12-28.** 19 modèles à créer. (vN = variation N)

1. Terme, formule explicite
   - M'entraîner : `7703e625`.
   - Me tester, à créer : second degré avec signes ; quotient ; puissance de −1.
2. Terme, récurrence
   - M'entraîner : `79d69593` (u₁ seulement), `1239554b`, `f36ce3ff`.
   - Me tester, à créer : au + b, jusqu'à u₃ ; relation où n intervient ; premier terme u₁, avec un carré.
3. Valeur calculée par un algorithme
   - M'entraîner : `4a51f887`, `31a77ba9`, `81322162`.
   - Me tester, à créer : nombre de tours de boucle (`range(n)`, `range(1, n)`, `range(n + 1)`) ; compteur utilisé
     dans le calcul.
4. Terme suivant en fonction de n
   - M'entraîner : `158ecaa4`, et le modèle neuf avec une puissance.
   - Me tester, à créer : an + b ; avec n² ; quotient ; puissance (a × qⁿ).
5. Motif
   - M'entraîner : `9cbe0e49`, `89594aa7`, `41100a51`, `05edc72b`.
   - Me tester, à créer, avec d'autres motifs : récurrence, ajout constant ; récurrence, ajout qui dépend de n ;
     formule explicite, ajout constant ; formule explicite avec n².
6. Situation
   - M'entraîner : `37c78d5e`, `45da9678`.
   - Me tester, à créer : prix ou quantité au bout de n (formule explicite) ; premier terme u₁ (décalage de rang) ;
     pourcentage puis ajout ou retrait (récurrence).

**Graphique, variations et limite : validé par David le 2026-12-28.** 19 modèles à créer.

7. Placer les premiers termes
   - M'entraîner : `b2aead94`.
   - Me tester, à créer : formule explicite ; récurrence.
8. Lire un terme : `a430a698` (nuage) et `baefb288` (escalier), dans les deux paquets.
9. Nuage et formule
   - M'entraîner : `4f8f420a`.
   - Me tester : `4f8f420a` (nuage → formule explicite) ; à créer : formule → nuage ; nuage → récurrence.
10. Étudier le sens de variation
    - M'entraîner : `9371f836`, `1bbfa5f2`, `ecba8a9e`, `cdb5a1cf`, `bf3e3211`, `77cbab8d`, et le modèle neuf « fonction
      associée ».
    - Me tester, à créer, même énoncé et mêmes choix : formule avec n² ; récurrence uₙ₊₁ = uₙ + … ; produit ou quotient
      avec une puissance ; fonction associée (racine carrée, inverse) ; ni croissante ni décroissante.
11. Choisir la méthode
    - M'entraîner : `102fd5f2`.
    - Me tester, à créer, mêmes trois choix : différence ; quotient ; fonction associée.
12. Rang à partir duquel une suite est monotone
    - M'entraîner : `63791bb6`.
    - Me tester, à créer : formule avec n² ; récurrence.
13. Conjecturer la limite
    - M'entraîner : `43f277b2`, `849aabbc`, `494426b8`, `146a7c79`.
    - Me tester, à créer, même question et mêmes choix : par la formule, limite infinie, limite finie, pas de limite ;
      par un tableau de valeurs ; par un nuage de points.

`97ef3367` (fonction associée) n'est dans aucun paquet : deux variations sur trois donnent f′, et la dérivation vient
après les suites dans l'année. Il reste dans la préparation de Tle spé.

**Suites arithmétiques : validé par David le 2026-12-28.** 16 modèles à créer.

14. Reconnaître
    - M'entraîner : `61e2ac1f`, `f63408c5`, `d2943133`, `55bb8507`, `86db3cc4`, `2e6b5733`.
    - Me tester, à créer (les oui / non se devinent), « coche les suites arithmétiques » : parmi des formules
      explicites ; parmi des relations de récurrence ; parmi des listes de premiers termes.
15. Raison
    - M'entraîner : `1315d326`, `c23840b6`, `8d4e5302`.
    - Me tester : `c23840b6` (deux termes éloignés), `8d4e5302` (graphique) ; à créer : par la formule explicite.
16. Terme général
    - M'entraîner : `65e96f31`, `373fc5b4`, `0af4bf32`.
    - Me tester, à créer : u₀ et la récurrence ; un terme de rang p ≥ 1 et la raison ; deux termes.
17. N'importe quel terme
    - M'entraîner : `7247dbb0`, `337d31c3`, `8ed02829`, `a8b51d16`.
    - Me tester : `8ed02829` (rang plus grand) ; à créer : rang plus petit ; deux termes donnés, sans la raison.
18. Sens de variation
    - M'entraîner : `5cb7f6ce`.
    - Me tester, à créer : premier terme et raison de signes contraires ; formule explicite b − an.
19. Fonction affine
    - M'entraîner : `bd27e002`.
    - Me tester, à créer : de la fonction à u₀ et r ; de la suite à l'équation de la droite.
20. Somme
    - M'entraîner : `ef807ee9`, `252e85d9`, `d5f82a95`, `44b32cad`.
    - Me tester : `ef807ee9` (1 + 2 + … + n) ; à créer : de u₀ à uₙ ; de uₚ à uₘ ; somme écrite avec ses termes.

**Suites géométriques : validé par David le 2026-12-28.** 17 modèles à créer.

21. Reconnaître
    - M'entraîner : `fcf1057e`, `cea65372`, `84114cb2`, `d1010214`, `a43de156`, `e5bcf304`.
    - Me tester, à créer, « coche les suites géométriques » : parmi des formules explicites ; parmi des relations de
      récurrence ; parmi des listes de premiers termes.
22. Raison
    - M'entraîner : `349e1be5`, `85afd455`.
    - Me tester : `349e1be5` (deux termes qui se suivent) ; à créer : deux termes de rangs p et p + 2, signe de la
      raison donné ; par la formule explicite.
23. Terme général
    - M'entraîner : `e67b1cbd`, `eca755e6`, `fc921674`, `95c38330`.
    - Me tester, à créer : u₀ et la récurrence ; un terme de rang p ≥ 1 et la raison ; deux termes qui se suivent.
24. N'importe quel terme
    - M'entraîner : `ab4d55f7`, `279cf28f`, `727fb88a`, `cf51cb93`.
    - Me tester, à créer : rang plus grand ; rang plus petit ; deux termes donnés, sans la raison.
25. Sens de variation
    - M'entraîner : `5042401b`, `2938b16b`, `97088e3d`.
    - Me tester, à créer, même question partout : premier terme positif ; premier terme négatif ; raison négative.
26. Somme
    - M'entraîner : `e7cfe442`, `252e85d9`, `df2538e5`, `b72fae4a`.
    - Me tester : `e7cfe442` (1 + q + … + qⁿ) ; à créer : de u₀ à uₙ ; de uₚ à uₘ ; somme écrite avec ses termes.

**Modéliser une évolution : validé par David le 2026-12-28.** 6 modèles à créer.

27. Nature de la suite d'une situation
    - M'entraîner : `bb7ea1ae`, `5dadd081`, `c90fa022`, `70ace26c`.
    - Me tester, à créer : associer quatre situations à « arithmétique », « géométrique », « ni l'une ni l'autre » (les
      trois présentes) ; tableau de relevés.
28. Pourcentage et raison
    - M'entraîner : `cd8ec0e7`, `aeb1389d`, `b6753dff`.
    - Me tester, à créer : hausse → raison ; baisse → raison ; raison → pourcentage de hausse ou de baisse.
29. Placement : `103cf8d9` (intérêts simples) et `27d77564` (composés), dans les deux paquets.
30. Total en situation
    - M'entraîner : `87a4c384`, `81fd9797`.
    - Me tester : les deux mêmes ; à créer : total avec une évolution en pourcentage.
31. Comparer deux évolutions
    - M'entraîner : `98c3f740`, `4057b985`.
    - Me tester : `4057b985`.

`70e682f9` et `f3100c29` (oui / non) ne servent pas : `c90fa022` pose la même question avec trois choix.

**Logique et listes en Python : validé par David le 2026-12-28.** 9 modèles à créer. Le code écrit par l'élève est
corrigé par le site (exécuté dans le navigateur).

32. « Pour tout », « il existe » sous-entendus
    - M'entraîner : `61d0571e`, `24fd6a10`, `dd9a33b7`.
    - Me tester, à créer : même sens qu'une phrase « si…, alors… » ; associer des phrases à « pour tout » ou « il
      existe » ; phrase « si…, alors… » fausse, choisir le contre-exemple.
33. Négation
    - M'entraîner : `0ab3faa5`.
    - Me tester, à créer : « pour tout » ; « il existe » ; « pour tout…, si…, alors… ».
34. Créer une liste
    - M'entraîner : `344a2248`, `63849c41`, `5d17692b`.
    - Me tester, en écrivant le code : `2190563d` (extension), `359d806a` (ajouts), `bfa71107` (compréhension).
35. Modifier : `de42b303` (lire) et `372b299a` (écrire), dans les deux paquets.
36. Parcourir
    - M'entraîner : `051ff81f`, `2f7d637b`, `11d71cdb`, `663021b5`.
    - Me tester, à créer, en écrivant le code : compter ; additionner ; chercher.
