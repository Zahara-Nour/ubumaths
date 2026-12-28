---
title: Objectifs de « Prouver pas à pas, prédire à l'infini » (Tle spé)
date: 2026-12-28
status: étape 4, fichier des objectifs prêt, à écrire en prod par David
---

# Objectifs du chapitre « Prouver pas à pas, prédire à l'infini : récurrence et limites de suites » (Tle spé)

## Reprendre ici

- **État** : étapes 1 à 3 finies. Les 92 modèles neufs (#4763, #4764), validés en bloc par David le 2026-12-28, sont
  publiés le même jour. Étape 4 : `scripts/objectifs/chapitres/T_SPE-suites.json`, 30 objectifs, simulation à 0 refus.
- **Prochaine action** : une fois les objectifs écrits, vérifier en base (30, cinq groupes, section « Les exercices »),
  relancer le script sans `--publier` (« conformes »), puis étape 5.
- **En attente de David** : (1) écrire les objectifs, `creer-objectifs-chapitre.ts --publier`, après le merge ;
  (2) son accord pour retirer les sept séries en double, § « Étape 5 ».
- **Pièges** : plusieurs modèles servent aussi en Tle complémentaires (`T_COMP-suites`) : ne pas les découper sur place.
  `ℓ = f(ℓ)` appartient au chapitre « continuité », plus tard dans l'année.
- **Worktree** : `../ubumaths-wt-objectifs-tspe-suites`, branche `feat/objectifs-tspe-suites-fichier`, retiré au merge.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-28)

- Un seul modèle de chapitre pour ce sujet en Tle spé : `fa176f0d-28a1-41d5-afbb-7d201e75b371`, en brouillon, aucune classe
  liée, aucun document, 26 séries, aucun objectif, 23 points du programme.
- Point « attendu » absent des séries : la négation à deux quantificateurs hors limites (302) ; un modèle publié existe,
  `d3cf8005`.

## Étape 1 : la liste (validée par David le 2026-12-28, telle quelle)

**Raisonner par récurrence**

1. Initialiser une récurrence au bon rang
2. Écrire la propriété à démontrer au rang k + 1
3. Compléter l'hérédité pour démontrer la formule d'une suite
4. Compléter l'hérédité pour démontrer la formule d'une somme
5. Compléter l'hérédité pour démontrer un encadrement ou un sens de variation
6. Compléter l'hérédité pour démontrer une divisibilité
7. Remettre dans l'ordre une démonstration par récurrence

**Calculer une limite**

8. Trouver la limite d'une suite par opérations
9. Reconnaître une forme indéterminée
10. Trouver la limite d'une suite dans le cas d'une forme indéterminée
11. Trouver la limite de qⁿ selon la valeur de q
12. Trouver la limite d'une suite dont la formule contient des puissances qⁿ
13. Trouver la limite d'une somme de termes d'une suite géométrique

**Définition, comparaison et encadrement**

14. Trouver un rang à partir duquel tous les termes d'une suite sont dans un intervalle donné
15. Écrire la négation d'une proposition avec « pour tout » et « il existe »
16. Trouver une limite infinie en comparant deux suites
17. Trouver la limite d'une suite encadrée par deux autres
18. Choisir la méthode adaptée pour étudier la limite d'une suite

**Suites monotones et bornées**

19. Dire si une suite est majorée, minorée ou bornée
20. Étudier le sens de variation d'une suite définie par récurrence
21. Dire si une suite converge à partir de ses variations et de ses bornes
22. Encadrer la limite d'une suite monotone
23. Remettre dans l'ordre la démonstration de la convergence d'une suite définie par récurrence
24. Trouver un contre-exemple à une affirmation fausse sur les suites

**Étudier une évolution**

25. Traduire une évolution par une relation de récurrence
26. Trouver la suite géométrique cachée dans une suite uₙ₊₁ = a uₙ + b
27. Exprimer uₙ en fonction de n quand uₙ₊₁ = a uₙ + b
28. Trouver la limite d'une suite uₙ₊₁ = a uₙ + b
29. Calculer la limite d'un total dans une situation concrète
30. Interpréter une limite dans une situation concrète

### Points du programme

| Objectifs | Points (TSPE-)                    |
| --------- | --------------------------------- |
| 1 à 7     | 304, 386                          |
| 8 à 13    | 382, 383, 385                     |
| 14 à 18   | 302, 378, 379, 380, 381, 385, 570 |
| 19 à 24   | 384, 385, 386, 569                |
| 25 à 30   | 387                               |

Attendus sans objectif : 388 à 390, les trois démonstrations du cours ; un résultat ne les montre pas, la série
« Démonstrations » reste.

Approfondissements, donc jamais objectifs : 392 à 396 et 571 (seuils par algorithme, valeurs approchées, suites
adjacentes, récurrence d'ordre 2, Newton, Héron). Les séries « Algorithmes » et « Pour aller plus loin » restent.

Laissés à un autre chapitre : `ℓ = f(ℓ)` et l'image d'une suite convergente (427, 432, « continuité ») ; croissances
comparées (576, « limites de fonctions »).

## Étape 2 : les deux paquets

(vN = variation N)

**Raisonner par récurrence : validé par David le 2026-12-28.** 22 modèles à créer. Les modèles repris ne servent
qu'en Tle spé, dans ce chapitre.

1. Initialiser au bon rang
   - M'entraîner : `9f7a0091`.
   - Me tester, à créer : rang annoncé par l'énoncé (n ≥ 1, n ≥ 2…), avec le calcul à ce rang ; premier rang à trouver,
     pour une inégalité fausse aux premiers rangs ; hérédité vraie mais initialisation fausse, que conclure.
2. Écrire la propriété au rang k + 1
   - M'entraîner : `618d795c`, `c9a2bbec`, et le modèle neuf « formule ».
   - Me tester, à créer : formule de uₙ ; somme (dernier terme et résultat) ; inégalité.
3. Hérédité, formule d'une suite
   - M'entraîner : `535f9f8e`.
   - Me tester, à créer : uₙ₊₁ = a uₙ + b ; uₙ₊₁ = uₙ + une expression de n ; relation avec un quotient.
4. Hérédité, formule d'une somme
   - M'entraîner : `c9a2bbec`, et un modèle neuf guidé, du terme ajouté à la forme factorisée.
   - Me tester, à créer : somme d'entiers ou de carrés ; somme de puissances ; somme de fractions.
5. Hérédité, encadrement ou sens de variation
   - M'entraîner : `d1aee0b9`, `ff120ec5`.
   - Me tester, à créer : encadrement avec une fonction croissante ; uₙ₊₁ = a uₙ + b avec a > 0 ; avec a < 0 (l'ordre
     change) ; sens de variation (de uₖ ≤ uₖ₊₁ à uₖ₊₁ ≤ uₖ₊₂).
6. Hérédité, divisibilité
   - M'entraîner : `2e08ee45`.
   - Me tester, à créer : aⁿ − 1 ; différence de deux puissances ; expression du type n³ − n.
7. Démonstration à remettre dans l'ordre
   - M'entraîner : `15be2464`.
   - Me tester, à créer, hérédité découpée en plusieurs étapes : inégalité ; divisibilité.

`495d24d5` (récurrence ou calcul direct ?) et `11afe257` (vrai ou faux) ne sont dans aucun paquet : ils restent dans les
séries Méthodes et Cours.

**Calculer une limite : validé par David le 2026-12-28.** 20 modèles à créer. `94e4d691`, `07bce646`, `22d00398`,
`1ebd1c86`, `708f8a08` et `9105f61f` servent aussi en Tle complémentaires : repris tels quels. `22d00398` et `9105f61f`
n'ont que le niveau Tle complémentaires, mais sont déjà dans les séries Cours de ce chapitre.

8. Limite par opérations
   - M'entraîner : `3d7d1d25`, `07bce646`, `94e4d691`.
   - Me tester, à créer : somme ; produit (règle des signes) ; quotient.
9. Reconnaître une forme indéterminée
   - M'entraîner : `07bce646`.
   - Me tester, à créer, « coche les suites dont la limite est une forme indéterminée » : parmi des sommes et des
     produits ; parmi des quotients.
10. Limite dans le cas d'une forme indéterminée
    - M'entraîner : `c611f92b`.
    - Me tester, à créer : polynôme ; n et √n ; quotient, mêmes degrés ; quotient, degrés différents.
11. Limite de qⁿ
    - M'entraîner : `22d00398`, `ea9d2de8`, `77137730`.
    - Me tester, à créer, même question et mêmes choix : q > 1 ; 0 < q < 1 ; −1 < q < 0 ; q ⩽ −1.
12. Formule qui contient des puissances
    - M'entraîner : `1ebd1c86`, et le modèle neuf « différence de deux puissances ».
    - Me tester, à créer : a × qⁿ + b, raison entre −1 et 1 ; a × qⁿ + b, raison plus grande que 1 et a négatif ;
      différence de deux puissances (3ⁿ − 2ⁿ) ; quotient de puissances.
13. Limite d'une somme géométrique
    - M'entraîner : `708f8a08`, `9105f61f`, `df02afc2`.
    - Me tester, à créer : raison entre 0 et 1, premier terme différent de 1 ; raison entre −1 et 0 ; raison plus grande
      que 1.

**Définition, comparaison et encadrement : validé par David le 2026-12-28.** 16 modèles à créer. `98ba277c` sert aussi
en Tle complémentaires : repris tel quel.

14. Rang à partir duquel tous les termes sont dans un intervalle
    - `c0f49b76` (vers +∞), `edb636bf` (vers −∞), `ddaa7529` (convergence), dans les deux paquets. Rien à créer.
15. Négation avec « pour tout » et « il existe »
    - M'entraîner : `d3cf8005`, `1117fe7a`.
    - Me tester, à créer : « pour tout…, il existe… » ; « il existe…, pour tout… » ; phrase sur une suite, avec « à
      partir d'un certain rang ».
16. Limite infinie par comparaison
    - M'entraîner : `747d627a`, `7063979e`, `94ed5e96`.
    - Me tester, à créer, même question et mêmes choix : minorée par une suite qui tend vers +∞ ; majorée par une suite
      qui tend vers −∞ ; inégalité dans le mauvais sens, on ne peut pas conclure ; minoration ou majoration à trouver
      soi-même.
17. Suite encadrée
    - M'entraîner : `98ba277c`, `ab0f98c4`.
    - Me tester, à créer : encadrement donné ; encadrement à trouver (cos n, sin n, (−1)ⁿ) ; deux suites de limites
      différentes, on ne peut pas conclure.
18. Choisir la méthode
    - M'entraîner : `bf6f2cb4`.
    - Me tester, à créer, mêmes six choix partout : opérations ; factorisation ; gendarmes ; comparaison ; limite de qⁿ ;
      suite monotone et bornée.

**Suites monotones et bornées : validé par David le 2026-12-28.** 17 modèles à créer. `f8b8ca36` sert aussi en Tle
complémentaires, et n'a que ce niveau : repris tel quel, il est déjà dans une série Cours de ce chapitre.

19. Majorée, minorée ou bornée
    - M'entraîner : `b59fe450`.
    - Me tester, à créer, mêmes quatre choix : une seule borne ; bornée ; ni majorée ni minorée.
20. Sens de variation d'une suite définie par récurrence
    - M'entraîner : `7830c983`.
    - Me tester, à créer : signe de uₙ₊₁ − uₙ immédiat (uₙ₊₁ = uₙ + uₙ²…) ; signe qui dépend d'une borne donnée ;
      fonction croissante, en comparant u₀ et u₁.
21. Converge ou non, d'après les variations et les bornes
    - M'entraîner : `2bf6edc7`, `5063e393`.
    - Me tester, à créer, mêmes choix : monotone et bornée du bon côté ; monotone et non bornée ; informations
      insuffisantes (croissante et minorée, ou seulement bornée).
22. Encadrer la limite
    - M'entraîner : `89832f0d`, `f8b8ca36`.
    - Me tester, à créer : croissante et majorée ; décroissante et minorée ; inégalité stricte sur les termes, large sur
      la limite.
23. Démonstration de la convergence à remettre dans l'ordre
    - M'entraîner : `ed95b1fe`.
    - Me tester, à créer, étapes plus fines : suite croissante ; suite décroissante.
24. Contre-exemple
    - M'entraîner : `b408ace2`.
    - Me tester, à créer, « choisis la suite qui montre que l'affirmation est fausse » : sur « bornée » et « converge » ;
      sur « croissante » et « tend vers +∞ » ; sur une inégalité entre deux suites.

**Étudier une évolution : validé par David le 2026-12-28.** 17 modèles à créer. `651907b3`, `9f14d672`, `81ff485d`,
`2be2fa38` et `71cf9063` servent aussi en Tle complémentaires : repris tels quels. `78ca54d5` n'a que le niveau 1re spé
(modèle « Me tester » du chapitre `1spe-suites`).

25. Traduire une évolution par une relation de récurrence
    - M'entraîner : `651907b3`, `78ca54d5`.
    - Me tester, à créer : baisse en pourcentage puis ajout ; hausse en pourcentage puis retrait ; échanges entre deux
      groupes dont le total est constant.
26. Suite géométrique cachée
    - M'entraîner : `81ff485d`.
    - Me tester, à créer : trouver le nombre à soustraire ; trouver la raison et le premier terme de vₙ = uₙ − c ; même
      travail avec une constante négative (vₙ = uₙ + c).
27. Exprimer uₙ en fonction de n
    - M'entraîner : `9f14d672`.
    - Me tester, à créer : a entre 0 et 1 ; a > 1 ; a négatif (parenthèses).
28. Limite d'une suite uₙ₊₁ = a uₙ + b
    - M'entraîner : `81ff485d`.
    - Me tester, à créer : a entre 0 et 1 ; a entre −1 et 0 ; a > 1 (le signe dépend de u₀).
29. Limite d'un total en situation
    - M'entraîner : `71cf9063`.
    - Me tester, à créer : total dont la somme n'est pas écrite ; total de deux sommes (descentes et montées d'une balle).
30. Interpréter une limite
    - M'entraîner : `2be2fa38`, `651907b3`.
    - Me tester, à créer : limite finie non nulle, la grandeur se stabilise ; limite nulle ou infinie ; comparer la limite
      à une valeur donnée (« dépassera-t-on un jour 500 ? »).

**Total : 92 modèles à créer** (22, 20, 16, 17, 17).

## Étape 3 : les modèles neufs

- Générateurs : `docs/wip/questions/objectifs-tspe-suites-{recurrence,limites,comparaison,monotones,evolution}.py`. Ne
  jamais corriger un JSON à la main ; relancé, un script garde l'`id` du fichier.
- Rangement : objectif 10 → TSPE-579 ; objectif 17 → TSPE-570 ; objectif 21, cas 2 → TSPE-569.
- Négation (objectif 15) : « … à deux quantificateurs : cas N », pour ne pas porter le titre des modèles de 1re spé.
- Vus au format iPhone, en local : les 216 variations photographiées (énoncé et correction) ; débordements cherchés par un
  script sur plusieurs tirages, tous corrigés. Pièges trouvés à la lecture, specs vertes : `\leqslant` collé à une lettre,
  égalité à trou plus large que l'écran.
- Relecture (92 brouillons, aucun autre mêlé), `https://www.chiph.re/dev/modeles?statut=draft&noeud=T_SPE~<notion>` :
  - Raisonnement par récurrence, 25 : `13aae839-2131-4770-b3b3-9d3c938f9250`
  - Limites de suites, 47 : `3355b3a5-d66a-4409-b02b-21db0e0ddb31`
  - Modèles d'évolution, 17 : `2e8fffa8-99c2-4048-a96a-a3311925645f`
  - Quantificateurs et négation, 3 : `5a6cdff9-5986-4651-935d-394122caacf3`

## Étape 5 : séries à retirer (proposition, pas encore validée)

Tous leurs modèles sont dans au moins un objectif. `seriesRemplacees` reste vide tant que David n'a pas tranché.

- Récurrence et suites · Applications : `968316e4`
- Définition d'une limite · Applications : `47753081`
- Opérations · Applications : `54cf0585`
- Suites géométriques · Applications : `12e376e4`
- Comparaison et encadrement · Applications : `2dc015b3`
- Convergence monotone · Applications : `b52e5625`
- Phénomènes d'évolution · Problèmes : `cb34c9a0`

Restent : Cours, Méthodes, Démonstrations, Algorithmes, Bilans, Pour aller plus loin, Préparation.
