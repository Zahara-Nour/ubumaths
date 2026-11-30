# Chantier « questions-tspe-programmes » — les programmes Python à écrire de la Tle spé, en modèles de questions

> Suite de `questions-1spe-programmes` (clos le 2026-12-01, journal `docs/archive/wip/questions-1spe-programmes-progress.md`,
> scripts des lots à côté ; même démarche, mêmes pièges de la case). Démarche : [couvrir-un-niveau.md](../pratiques/couvrir-un-niveau.md)
> (skill `couvrir-niveau`). Outil : case « programme Python » (bloc ` ```python-a-ecrire `, outil 49 ; `tolérance:`
> depuis la v0.121.0) — [ubumark.md](../systeme/ubumark.md) § « Programme Python exécuté ». Bornes :
> `docs/systeme/programmes/bornes/lycee/tspe.json` (Algorithmique : aucune notion nouvelle par rapport à la 2de et à
> la 1re, listes seulement) ; BO : `src/lib/server/programmes/transcriptions/`.

## Reprendre ici

_Mis à jour le 2026-12-01 : phase 0 validée, lot 1 en cours d'écriture._

- **État** : tri D1 validé (22 modèles, 4 lots). Lot 1 (dénombrement : 323, 324, 325) en écriture dans le worktree.
- **Prochaine action** : script du lot 1, vérification en vrai Python, simulation `create-questions`, aperçu admin local, PR.
- **En attente de David** : rien.
- **Pièges en cours** : la case ne sait pas interdire `math.comb` ni `itertools` (Q3) : `exiger: boucle` seulement.
- **Worktree / branche** : `../ubumaths-wt-questions-tspe-programmes` · `feat/questions-tspe-programmes-1`.

## 1. Relevé (prod, MCP lecture seule, 2026-12-01)

- Les **22 points `algorithme`** de Tle spé ont chacun **un** modèle publié, toujours « lire, compléter ou corriger un
  programme » (`questions-tspe-demonstrations`, lots 5-8). Niveaux de ces modèles : 323 → 3, 324 → 4, 325 → 2,
  392 → 2 (deux modèles), 393 → 4, 433 → 4, 434 → 5, 592 → 6, 450 → 3, 474 → 1, 498 → 2, 610 → 3, 611 → 4,
  499 → 3, 500 → 5, 513 → 4, 514 → 3, 515 → 4, 534 → 3, 624 → 4, 535 → 5, 536 → 2.
- **Aucun** modèle de Tle spé n'a la case « programme Python » (les 28 qui l'ont sont de 2de ou de 1re spé).
- Aucun modèle « écrire » de 1re spé ne peut être tagué à la place : Newton, Euler, Monte-Carlo, e sont rangés sur un
  autre nœud que le point de Tle (ADR 0020 refuse). Seul le seuil de 1re (44196bc2) partage le nœud de TSPE-392, mais
  ses variations sont de 1re (Q4).
- Nœuds des points : 323 Dénombrement › Combinaisons › triangle de Pascal ; 324 › Arrangements et permutations ›
  permutations ; 325 › Combinaisons › combinaisons ; 392 Suites › Modèles d'évolution › seuil ; 393 Suites › Limites
  de suites ; 433, 434, 592 Fonctions › Continuité › encadrement d'une solution ; 450 Fonctions › Logarithmes ; 474
  Équations différentielles › Généralités › méthode d'Euler ; 498, 610, 611, 500 Intégration › Calcul d'intégrales ›
  méthode des rectangles ; 499 Intégration › Intégrale et aire ; 513 Probabilités › Loi binomiale ; 514 › Loi
  binomiale › intervalle de fluctuation ; 515 › Sommes et concentration › échantillons ; 534, 624 › Sommes et
  concentration › Bienaymé-Tchebychev ; 535 › Probabilités conditionnelles › épreuves indépendantes successives ;
  536 › Sommes et concentration › loi des grands nombres.
- Le module `math` marche dans la case (3 modèles en prod s'en servent).

## 2. Tri — D1 (David, 2026-12-01, « je valide »)

22 modèles de questions, aucun exercice Python. « Je valide » a répondu au message entier : tri, lots et
propositions Q1 à Q5 ci-dessous.

| Lot              | Point | Libellé                   | Exemple                                                                        |
| ---------------- | ----- | ------------------------- | ------------------------------------------------------------------------------ |
| 1 dénombrement   | 323   | Pascal                    | « ligne n du triangle de Pascal, depuis `[1]`, par la relation de Pascal »     |
| 1                | 324   | permutations              | tirer une permutation par échanges (hasard donné) ; permutations de 3 éléments |
| 1                | 325   | parties à 2, 3 éléments   | « liste des paires `[L[i], L[j]]` avec i < j » ; triplets                      |
| 2 approximations | 392   | seuil                     | « uₙ₊₁ = 0,5uₙ + 3 → 6 : premier n tel que \|uₙ − 6\| < 10⁻ᵖ »                 |
| 2                | 393   | valeurs approchées        | Σ 1/k! (e) ; uₙ₊₁ = 1 + 1/uₙ (φ) ; Σ (−1)ᵏ⁺¹/k (ln 2)                          |
| 2                | 433   | dichotomie                | « f, [a ; b] : renvoie a et b quand b − a < eps »                              |
| 2                | 434   | Newton                    | arrêt \|xₙ₊₁ − xₙ\| < eps, f avec exp ou ln                                    |
| 2                | 592   | sécante                   | « x ← x − f(x)(x − x′)/(f(x) − f(x′)), n étapes »                              |
| 3 intégration    | 450   | Briggs                    | « n racines carrées de a, puis 2ⁿ(x − 1) »                                     |
| 3                | 474   | Euler y′ = f, y′ = ay + b | « y ← y + h(ay + b), n pas » ; liste des points                                |
| 3                | 498   | rectangles                | (b − a)/n × Σ f(a + kh), à gauche ou à droite                                  |
| 3                | 610   | milieux                   | f(a + (k + ½)h)                                                                |
| 3                | 611   | trapèzes                  | (f(xₖ) + f(xₖ₊₁))/2                                                            |
| 3                | 499   | Monte-Carlo, intégrale    | proportion sous la courbe de exp sur [0 ; 1] × [0 ; e], même graine            |
| 3                | 500   | Brouncker                 | 1/(1·2) + 1/(3·4) + … (n termes)                                               |
| 4 probabilités   | 513   | Galton                    | case d'arrivée après n rangées ; effectifs pour N billes                       |
| 4                | 514   | surréservation            | plus petit k tel que P(X > k) ⩽ α, avec `comb`                                 |
| 4                | 515   | échantillon               | liste de n lancers simulés ; moyenne de l'échantillon                          |
| 4                | 534   | P(\|Sₙ − pn\| > √n)       | somme exacte de termes binomiaux                                               |
| 4                | 624   | Bienaymé-Tchebychev       | renvoie la probabilité et la borne p(1 − p)                                    |
| 4                | 535   | marche aléatoire          | position après n pas ±1 ; nombre de retours en 0                               |
| 4                | 536   | N échantillons            | découpé, une étape par variation (Q2)                                          |

## 3. Forme, rangement, accès — D2 (David, 2026-12-01, « je valide », les propositions)

- **Q1 — Forme** : comme en 1re spé (un modèle par point, 3 variations, consigne en mots, début de fonction fourni,
  `exiger: boucle` quand le point est une boucle, `tolérance: 1e-9` pour les décimaux, hasard : lignes données et
  graine fixe) ; nœud du point, niveau = un au-dessus du modèle « lire » du point ; aucun nœud neuf.
- **Q2 — Points longs** : 536 découpé (simulation fournie ; liste des moyennes, écart type s, proportion à moins de
  k·s de μ) ; 324 limité au tirage d'une permutation et aux permutations de 3 éléments (la génération récursive de
  toutes les permutations reste hors case).
- **Q3 — Raccourcis Python** : pas de réglage « interdire » ; `exiger: boucle` suffit (323, 324, 325).
- **Q4 — 392** : modèle neuf de Tle (suite convergente, écart à la limite) ; le seuil de 1re n'est pas tagué.
- **Q5 — Accès** : personne de plus avant la publication (brouillons, migration de nœud et de tags) ; à la
  publication, les élèves de Tle spé voient les modèles.
- Info : la case n'entre ni en évaluation notée ni en combat.
