# Chantier « questions-tspe-programmes » — les programmes Python à écrire de la Tle spé, en modèles de questions

> Suite de `questions-1spe-programmes` (clos le 2026-12-01, journal `docs/archive/wip/questions-1spe-programmes-progress.md`,
> scripts des lots à côté ; même démarche, mêmes pièges de la case). Démarche : [couvrir-un-niveau.md](../pratiques/couvrir-un-niveau.md)
> (skill `couvrir-niveau`). Outil : case « programme Python » (bloc ` ```python-a-ecrire `, outil 49 ; `tolérance:`
> depuis la v0.121.0) — [ubumark.md](../systeme/ubumark.md) § « Programme Python exécuté ». Bornes :
> `docs/systeme/programmes/bornes/lycee/tspe.json` (Algorithmique : aucune notion nouvelle par rapport à la 2de et à
> la 1re, listes seulement) ; BO : `src/lib/server/programmes/transcriptions/`.

## Reprendre ici

_Mis à jour le 2026-12-01, lot 4 rangé en prod, relecture demandée._

- **État** : lots 1-3 publiés. Lot 4 rangé en prod (`db:migrate` par David, vérifié : 7 `draft`, chacun sur son
  nœud, un seul point, `updated_at` inchangé).
- **Prochaine action** : verdict de David sur la relecture → garde des niveaux + `publier-lot.ts --dir
scripts/questions/tspe-programmes-4` en simulation → David `--publier` → vérifier les 7 `published` → clôture du
  chantier (versement). Dernier lot.
- **En attente de David** : relecture `/dev/modeles?statut=draft&titre=Python` (les 7 seuls brouillons « Python »).
- **Pièges en cours** : `check:migrations --pr` depuis le worktree ; `db:migrate` pousse TOUTES les migrations en
  attente (`migration list --linked` avant).
- **Worktree / branche** : aucun (rangement mergé ; publication depuis le dépôt principal).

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

## 4. Lot 1 : dénombrement (2026-12-01)

Script `docs/wip/questions-tspe-programmes/lot-tspe-programmes-1.py` → `scripts/questions/tspe-programmes-1/`
(3 modèles, 3 variations chacun, `rangement` posé, `exiger: boucle` partout, pas de `tolérance:` : résultats entiers ou
listes). Niveau = un au-dessus du modèle « lire » du même point.

| Modèle                                                     | Point | Nœud (Dénombrement ›)                       | Niv. | Variations                                                     |
| ---------------------------------------------------------- | ----- | ------------------------------------------- | ---- | -------------------------------------------------------------- |
| Construire le triangle de Pascal en Python                 | 323   | Combinaisons › triangle de Pascal           | 4    | ligne suivante ; ligne n depuis `[1]` ; liste des lignes 0 à n |
| Programmer des permutations en Python                      | 324   | Arrangements et permutations › permutations | 5    | tirage sans remise ; mélange par échanges ; permutations de 3  |
| Écrire les parties à 2 ou 3 éléments d'une liste en Python | 325   | Combinaisons › combinaisons                 | 3    | paires i < j ; triplets ; paires de {1, …, n} de somme donnée  |

Hasard (324, deux variations) : `randint` donné dans le départ, consigne « Garde telles quelles les lignes qui tirent au
hasard », graine 0 refixée par la case avant chaque appel.

Vérifications :

- **Vrai Python** (`verifier`) : sur chaque variation, la solution répond ; le départ et 4 erreurs typiques ratent ;
  2 variantes justes passent. Hasard : aucune erreur ne passe sur les graines 1 à 29.
- **`create-questions` en simulation** (base locale) : 3/3 importables. Formules : 70, accolades équilibrées, 0 refusée
  par `validateLatex` (`mathlive/ssr`).
- **Aperçu admin local** (Playwright, vrai Pyodide, ordi Chrome, clair et sombre ; spec et config dans le scratchpad,
  rien dans le dépôt) : 9 solutions et 18 variantes justes → « Juste », 36 erreurs typiques → « Faux » : 63/63.
  Trouvé : une liste en compréhension seule est refusée par `exiger: boucle` (« Ta fonction doit utiliser une boucle »),
  conforme aux consignes qui demandent des boucles `for` ; les 4 variantes justes en compréhension remplacées par des
  boucles. Une erreur 500 passagère du serveur de dev (aperçu non chargé) : cas rejoué, vert.
- Mergé (#3509, revue : aucune, contenu).

## 4 bis. Lot 1 en prod : brouillons et rangement (2026-12-01)

Brouillons créés par David le 2026-12-01 (`create-questions --publier`, `--dir` absolu du worktree de rangement) : 42ff780b (323),
dd401ba7 (324), 176ccc33 (325) ; relevés en prod (draft, sans nœud ni tag). Migration générée
`20261201001122_questions_tspe_programmes_1_rangement_tags` + fixture ; `migrations-rangement-tags` vert en local ;
`security-auditor` : rien de bloquant (même SQL que le lot 4 de 1re spé aux données près, aucune règle d'accès, statut
et `updated_at` inchangés, gardes tout-ou-rien, rollback juste ; prod lue : 3 `draft` sans nœud ni tag, chaque point
sur son nœud). Accès : personne de plus (brouillons).

Mergée (#3514). `db:migrate` lancé par David ; vérifié en prod : les 3 brouillons sur leur nœud, chacun avec son seul
point, `updated_at` inchangé (égal à `created_at`). Relecture : `/dev/modeles?statut=draft&titre=Python` (seuls brouillons
« Python » en prod : les 3 du lot).

Relecture : David « je valide » (2026-12-01), aucun verdict en base. Garde des niveaux verte ; `publier-lot.ts` en
simulation (3/3), publié par David ; vérifié : les 3 `published`.

## 5. Lot 2 : approximations (2026-12-01)

Script `docs/wip/questions-tspe-programmes/lot-tspe-programmes-2.py` → `scripts/questions/tspe-programmes-2/`
(5 modèles, 3 variations chacun, `rangement` posé, `exiger: boucle` partout, `tolérance: 1e-9` partout). Niveaux
des modèles « lire » relus en prod (MCP) le 2026-12-01 : 392 → 2, 393 → 4, 433 → 4, 434 → 5, 592 → 6 ; le modèle
« lire » de la sécante utilise la forme à deux points `(a, b)`, reprise ici.

| Modèle                                                                    | Point | Nœud                                                | Niv. | Variations                                                                            |
| ------------------------------------------------------------------------- | ----- | --------------------------------------------------- | ---- | ------------------------------------------------------------------------------------- |
| Programmer un seuil pour une suite convergente en Python                  | 392   | Suites › Modèles d'évolution › seuil                | 3    | uₙ₊₁ = 0,5uₙ + 3, \|uₙ − 6\| < 10⁻ᵖ ; uₙ₊₁ = √(uₙ + 2), eps ; somme géométrique → ℓ   |
| Calculer des valeurs approchées de e, du nombre d'or et de ln 2 en Python | 393   | Suites › Limites de suites                          | 5    | Σ 1/k! (terme `t = t / k`) ; uₙ₊₁ = 1 + 1/uₙ ; Σ (−1)ᵏ⁺¹/k                            |
| Programmer la méthode de dichotomie en Python                             | 433   | Fonctions › Continuité › encadrement d'une solution | 5    | x³ + x − c croissante ; nombre d'étapes ; e⁻ˣ − x/c décroissante (produit f(a)f(m))   |
| Programmer la méthode de Newton avec un test d'arrêt en Python            | 434   | Fonctions › Continuité › encadrement d'une solution | 6    | eˣ − c, arrêt \|xₙ₊₁ − xₙ\| < eps ; ln x + x − c, dérivée à écrire ; nombre de termes |
| Programmer la méthode de la sécante en Python                             | 592   | Fonctions › Continuité › encadrement d'une solution | 7    | x² − c, n étapes ; eˣ − c, arrêt \|b − a\| < eps ; x³ − c, liste des valeurs          |

Choix d'écriture : les `eps` des essais ne sont jamais dyadiques (0,1, 0,001…), donc une longueur ou un écart ne
tombe jamais pile sur `eps` et `>` comme `>=` sont justes ; les fonctions de la dichotomie ont une solution
irrationnelle (`f(m)` jamais nul) ; aucune variable affichée en dénominateur ne vaut 1.

Vérifications :

- **Vrai Python** (`verifier`, tolérance 1e-9) : sur tous les tirages, la solution répond ; le départ et 4 ou 5
  erreurs typiques par variation ratent (62) ; 2 variantes justes par variation passent (30).
- **`create-questions` en simulation** (base locale) : 5/5 importables. Aperçus (`question:specs --apercu 30`) :
  1 681 formules (122 distinctes), accolades équilibrées, 0 refusée par `validateLatex` (`mathlive/ssr`). Relus :
  `\dfrac{2}{1}` (somme géométrique, d = 2) et `\dfrac{x}{1}` (dichotomie, c = 1) → valeurs retirées.
- **Aperçu admin local** (Playwright, vrai Pyodide, ordi Chrome, clair et sombre ; spec et config dans `.captures/`
  du worktree, rien dans le dépôt) : 15 solutions et 30 variantes justes → « Juste », 62 erreurs typiques → « Faux » :
  107/107 (4,9 min). Captures regardées : « DÉCROISSANTE » en capitales → « **décroissante** » en gras.
- Mergé (#3523, revue : aucune, contenu).

## 5 bis. Lot 2 en prod : brouillons et rangement (2026-12-01)

Brouillons créés par David le 2026-12-01 (`create-questions --publier`) : 4981126a (392), 96b59ee9 (393), a48f550e
(433), f8d3aff1 (434), f310b803 (592) ; relevés en prod (draft, sans nœud ni tag, `updated_at` = `created_at`). Les
`id` écrits dans les fichiers du dépôt principal sont portés sur la branche de rangement. Migration générée
`20261201013100_questions_tspe_programmes_2_rangement_tags` + fixture ; `migrations-rangement-tags` vert en local ;
`security-auditor` : rien de bloquant (même SQL que le lot 1 aux données près, aucune règle d'accès, statut et
`updated_at` inchangés, gardes tout-ou-rien, rollback juste ; prod lue : 5 `draft` sans nœud ni tag, chaque point
sur son nœud). Accès : personne de plus (brouillons).

Mergée (#3526) ; `check:migrations --pr` vert ; seule migration en attente en prod au relevé. Jouée par David
(`db:migrate`, 2026-12-01) ; vérifié en prod : 5 `draft`, chacun sur son nœud, un seul point (392, 393, 433, 434,
592), `updated_at` inchangé.

Relecture : David « je valide » (2026-12-01). Garde des niveaux verte (2879 modèles tagués, aucun niveau manquant) ;
`publier-lot.ts` lancé par David (simulation puis `--publier`) ; vérifié : les 5 `published`.

## 6. Lot 3 : intégration (2026-12-01)

Script `docs/wip/questions-tspe-programmes/lot-tspe-programmes-3.py` → `scripts/questions/tspe-programmes-3/`
(7 modèles, 3 variations chacun, `rangement` posé, `exiger: boucle` partout, `tolérance: 1e-9` partout). Niveaux
des modèles « lire » relus en prod (MCP) le 2026-12-01 : 450 → 3, 474 → 1, 498 → 2, 610 → 3, 611 → 4, 499 → 3,
500 → 5. Nœud = celui du point (D2) : 450 sur « Fonctions > Logarithmes » et 499 sur « Intégration > Intégrale et
aire » (notions), alors que leurs modèles « lire » sont sur une sous-notion (propriétés algébriques, aire algébrique).

| Modèle                                                            | Point | Nœud                                                       | Niv. | Variations                                                                 |
| ----------------------------------------------------------------- | ----- | ---------------------------------------------------------- | ---- | -------------------------------------------------------------------------- |
| Programmer l'algorithme de Briggs pour le logarithme en Python    | 450   | Fonctions › Logarithmes                                    | 4    | n racines puis 2ⁿ(y − 1) ; tant que \|x − 1\| ⩾ eps ; liste des 2ᵏ(yₖ − 1) |
| Programmer la méthode d'Euler en Python                           | 474   | Équations différentielles › Généralités › méthode d'Euler  | 2    | y′ = ay + b, n pas ; y′ = f(x), y puis x ; y′ = ay, liste [y₀, …, yₙ]      |
| Programmer la méthode des rectangles en Python                    | 498   | Intégration › Calcul d'intégrales › méthode des rectangles | 3    | à gauche (x² + c) ; à droite (1/x) ; encadrement de ∫ eˣ, une seule boucle |
| Programmer la méthode des milieux en Python                       | 610   | idem                                                       | 4    | milieux(a, b, n) ; π par ∫₀¹ 4/(1 + x²) ; premier n à eps près de ln 2     |
| Programmer la méthode des trapèzes en Python                      | 611   | idem                                                       | 5    | trapèze par trapèze ; formule regroupée (e^(−x²)) ; image gardée dans `y`  |
| Programmer la méthode de Monte-Carlo pour une intégrale en Python | 499   | Intégration › Intégrale et aire                            | 4    | ∫₀¹ eˣ ; ∫₀ᵇ x² ; π par le quart de disque (tirages donnés, graine 0)      |
| Programmer l'algorithme de Brouncker pour ln 2 en Python          | 500   | Intégration › Calcul d'intégrales › méthode des rectangles | 6    | Sₙ ; premier n tel que ln 2 − Sₙ < 10⁻ᵖ ; liste [S₁, …, Sₙ]                |

Vérifications :

- **Vrai Python** (`verifier`, tolérance 1e-9, 45 s) : sur tous les tirages, la solution répond ; le départ et 4 ou 5
  erreurs typiques par variation ratent (87) ; 2 variantes justes par variation passent (42). Hasard (499) : aucune
  erreur ne passe sur les graines 1 à 29.
- **`create-questions` en simulation** (base locale) : 7/7 importables. Aperçus (`question:specs --apercu 30`) :
  2 418 formules (127 distinctes), accolades équilibrées, 0 refusée par `validateLatex` (`mathlive/ssr`). Relu :
  `y = x^{1/2^n}` rendu en exposant `\dfrac` empilé → formule retirée de l'énoncé de Briggs.
- **Aperçu admin local** (Playwright, vrai Pyodide, ordi Chrome, clair et sombre ; spec, config et `cas.py` dans
  `.captures/lot3/` du worktree, rien dans le dépôt ; config : `webServer` introuvable depuis `.captures/`, serveur
  lancé à la main sur 5178) : 21 solutions et 42 variantes justes → « Juste », 87 erreurs typiques → « Faux » :
  150/150 (8,2 min). Monte-Carlo : le hasard de Pyodide donne les mêmes tirages que CPython (graine 0). Captures
  regardées : la capture « départ » est prise avant le rendu des formules (vides), celle d'après « Valider » les
  montre.
- Mergé (#3539, revue : aucune, contenu).

## 6 bis. Nœuds de 450 et 499 — D3 (David, 2026-12-01, « je te suis »)

Chaque modèle « écrire » va sur le **même nœud que le modèle « lire »** de son point, pour que les deux se suivent au
même endroit (D2 visait surtout « aucun nœud neuf ») : 450 Briggs → « Fonctions > Logarithmes > propriétés
algébriques », 499 Monte-Carlo → « Intégration > Intégrale et aire > aire algébrique ». Tag inchangé (le point) ; la
garde accepte un point posé sur la notion du nœud du modèle. Les 5 autres modèles du lot y sont déjà. À poser dans
la PR de rangement (`rangement.noeud` des JSON 01 et 06, et le script du lot), avant de générer la migration.

## 6 ter. Lot 3 en prod : brouillons et rangement (2026-12-01)

D3 posé (JSON 01 et 06, script du lot ; le script régénère les mêmes fichiers, à prettier près). Brouillons créés par
David le 2026-12-01 (`create-questions --publier`, `--dir` absolu du worktree de rangement) : a1d2cb60 (450),
5dfda1d8 (474), 894e6a02 (498), 49aaf323 (610), 6d82f15f (611), dc5ae580 (499), 4f95bcc7 (500) ; relevés en prod
(draft, sans nœud ni tag, `updated_at` = `created_at`). Migration générée
`20261201082656_questions_tspe_programmes_3_rangement_tags` + fixture. Accès : personne de plus (brouillons).
`migrations-rangement-tags` vert en local ; `security-auditor` : rien de bloquant (même SQL que le lot 2 aux données
près, aucune règle d'accès, statut et `updated_at` inchangés, gardes tout-ou-rien, rollback juste ; prod lue :
7 `draft` sans nœud ni tag, 450 et 499 posés sur la notion de leur nœud, les 5 autres sur la sous-notion).

Mergée (#3547) ; `check:migrations --pr` vert ; seule migration en attente en prod au relevé. Jouée par David
(`db:migrate`, 2026-12-01) ; vérifié en prod : 7 `draft`, chacun sur son nœud, un seul point (450, 474, 498, 499,
500, 610, 611), `updated_at` inchangé.

Relecture : David « je valide » (2026-12-01). Garde des niveaux verte (2889 modèles tagués, aucun niveau manquant) ;
`publier-lot.ts` en simulation (7/7), publié par David ; vérifié : les 7 `published`.

## 7. Lot 4 : probabilités (2026-12-01)

Script `docs/wip/questions-tspe-programmes/lot-tspe-programmes-4.py` → `scripts/questions/tspe-programmes-4/`
(7 modèles, 3 variations chacun, `rangement` posé, `exiger: boucle` partout, `tolérance: 1e-9` partout, aucune
variable du moteur : valeurs écrites dans les essais). Niveaux et nœuds des modèles « lire » relus en prod (MCP) le
2026-12-01 : 513 → 4, 514 → 3, 515 → 4, 534 → 3, 624 → 4, 535 → 5, 536 → 2. Nœud = celui du modèle « lire » (D3) :
513 est sur « Loi binomiale > schéma de Bernoulli » (et pas sur la notion seule, comme le disait le relevé § 1).

| Modèle                                                              | Point | Nœud (Probabilités ›)                                             | Niv. | Variations                                                                      |
| ------------------------------------------------------------------- | ----- | ----------------------------------------------------------------- | ---- | ------------------------------------------------------------------------------- |
| Programmer la planche de Galton en Python                           | 513   | Loi binomiale › schéma de Bernoulli                               | 5    | effectifs de N billes (`galton` donnée) ; loi B(n ; ½) avec `comb` ; penchée p  |
| Programmer le problème de la surréservation en Python               | 514   | Loi binomiale › intervalle de fluctuation                         | 4    | F(n, p, k) ; plus petit k, P(X > k) ⩽ α ; plus grand nombre de billets          |
| Programmer la simulation d'un échantillon en Python                 | 515   | Sommes et concentration › échantillons                            | 5    | liste de n valeurs ; moyenne (dé) ; loi à trois valeurs sur un seul `u`         |
| Programmer la probabilité d'un écart à np en Python                 | 534   | Sommes et concentration › Bienaymé-Tchebychev                     | 4    | P(\|Sₙ − np\| > √n) ; P(\|Sₙ − np\| ⩾ d) ; V(Sₙ) par la somme                   |
| Programmer la comparaison avec Bienaymé-Tchebychev en Python        | 624   | Sommes et concentration › Bienaymé-Tchebychev                     | 5    | [probabilité, p(1 − p)] ; n minimal pour la fréquence ; majoration − proba      |
| Programmer une marche aléatoire en Python                           | 535   | Probabilités conditionnelles › épreuves indépendantes successives | 6    | retours en 0 ; position maximale ; temps de sortie de ]−a ; a[ (`pas()` donnée) |
| Programmer les moyennes d'échantillons et leur écart type en Python | 536   | Sommes et concentration › loi des grands nombres                  | 3    | (Q2) liste des N moyennes ; écart type s ; proportion à moins de k·s de μ       |

Choix d'écriture : `>` / `>=` jamais à égalité par hasard (n non carré pour √n) ou bien égalité exacte en flottants
(p = 0,5, 0,25, 0,75 et écarts entiers) pour que l'inégalité large compte ; ordre des intervalles dicté quand
l'élève lit la valeur de X sur `u` (sinon une simulation juste, découpée autrement, serait refusée) ; la
planche penchée dicte le test `random() < p`.

Vérifications :

- **Vrai Python** (`verifier`, tolérance 1e-9, 7 min) : la solution répond ; le départ et 4 ou 5 erreurs typiques
  par variation ratent (104) ; 2 variantes justes par variation passent (42). Hasard : à la graine 0 de la case,
  toutes les erreurs ratent. Sur les graines 1 à 29, rien ne passe pour 513, 515 et 536, mais des erreurs de la
  marche aléatoire passent par hasard (21 passages) : tous les essais d'un même appel partent de la même graine,
  donc du même chemin (`range(n - 1)` passe quand le chemin ne revient pas en 0 au dernier pas d'un essai ;
  `x < a` passe quand le pion sort par +a pour chaque a). Sans effet dans la case (graine 0 fixe).
- **`create-questions` en simulation** (base locale) : 7/7 importables. Formules (pas de variable : tirées des
  JSON) : 84 distinctes, accolades équilibrées, 0 refusée par `validateLatex` (`mathlive/ssr`).
- **Aperçu admin local** (Playwright, vrai Pyodide, ordi Chrome, clair et sombre ; spec, config et `cas.py` dans
  `.captures/lot4/` du worktree, serveur lancé à la main sur 5178) : 21 solutions et 42 variantes justes → « Juste »,
  104 erreurs typiques → « Faux » : 167/167 (5,8 min). Captures (`.captures/lot4/captures/`) regardées le 2026-12-01 : énoncés, formules,
  code et cadres juste/faux lisibles en clair et en sombre. Seul détail, hors du lot : le rendu coupe la ligne après
  « l' » (« D'après l' / inégalité », 05-bienayme), le texte source est juste.

## 7 bis. Lot 4 en prod : brouillons et rangement (2026-12-01)

Fichiers mergés (#3550). Brouillons créés par David le 2026-12-01 (`create-questions --publier`, `--dir` absolu du
worktree de rangement) : 36248788 (513), 5035383b (514), c1e35c06 (515), 49c9884c (534), 198aa4d1 (624), 8319bfce
(535), 2575597d (536) ; relevés en prod (MCP) : 7 `draft`, sans nœud ni tag, `updated_at` = `created_at`. Migration
générée `20261201105627_questions_tspe_programmes_4_rangement_tags` + fixture. Accès : personne de plus (brouillons,
Q5).
`migrations-rangement-tags` vert en local (360 passés) ; `security-auditor` : rien de bloquant (même SQL que le
lot 3 aux données près, aucune règle d'accès, statut et `updated_at` inchangés, gardes tout-ou-rien, rollback juste ;
prod lue : 7 `draft` sans nœud ni tag, chemins et points actifs).

Mergée (#3553) ; `check:migrations --pr` vert ; seule migration en attente en prod au relevé. Jouée par David
(`db:migrate`, 2026-12-01) ; vérifié en prod : 7 `draft`, chacun sur son nœud, un seul point (513, 514, 515, 534,
535, 536, 624), `updated_at` inchangé.
