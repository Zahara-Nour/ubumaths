# Chantier « questions-1spe-programmes » — les programmes Python à écrire de la 1re spé, en modèles de questions

> Suite de `questions-2de-programmes` (clos le 2026-11-29, journal `docs/archive/wip/questions-2de-programmes-progress.md`,
> même démarche, mêmes pièges de la case). Démarche : [couvrir-un-niveau.md](../pratiques/couvrir-un-niveau.md)
> (skill `couvrir-niveau`). Outil : case « programme Python » (bloc ` ```python-a-ecrire `, outil 49, #3318 ; même
> graine pour l'élève et la solution, #3390, en prod depuis la v0.120.0) — [ubumark.md](../systeme/ubumark.md)
> § « Programme Python exécuté ». Bornes : `docs/systeme/programmes/bornes/lycee/1spe.json` (§ Algorithmique :
> listes seulement comme collection) ; BO : `src/lib/server/programmes/transcriptions/`.

## Reprendre ici

_Mis à jour le 2026-11-30, migration de rangement du lot 4 (PR à ouvrir)._

- **État** : lots 1, 2 et 3 publiés (15 modèles). Lot 4 mergé (#3493), brouillons créés en prod par David,
  migration de rangement générée (§ 3 decies), PR sur `feat/questions-1spe-programmes-proba-rangement`.
- **Prochaine action** : merger la PR de rangement ; David lance `db:migrate` ; vérifier en prod (nœud, point,
  `updated_at`) ; relecture dans `/dev/modeles` ; garde des niveaux ; publication par David (`publier-lot.ts`).
- **En attente de David** : `db:migrate` après le merge.
- **Pièges en cours** : écritures en prod → David avec `!` (`create-questions`, `publier-lot.ts` : le mode auto
  refuse même la simulation). `create-questions` lit `.env` (la prod) depuis le dépôt principal ; `--dir` absolu
  du worktree de rangement (il écrit les `id` dans les fichiers, hors `docs/`). Migration de rangement :
  `Doc-inchangée:` dans le commit, sinon le pre-push refuse.
- **Worktree / branche** : `ubumaths-wt-questions-1spe-programmes-proba-rangement` ·
  `feat/questions-1spe-programmes-proba-rangement`.

## 1. Relevé (prod, 2026-11-29)

Hors seconde, **aucun** modèle de questions n'a la case « programme Python » (ni publié ni brouillon). Les 21 points
`algorithme` de 1re spé ont chacun un modèle publié, mais « lire, compléter, faire tourner un programme »
(`questions-1spe-demonstrations`, 13 exemples d'algorithmes ; listes dans `questions-1spe`). Sauf les 6 points de
listes, ce sont des **approfondissements** du BO, « en aucun cas obligatoires » (BO 1re spé p.3).

Les 36 exercices Python (`python_exercises`) ne sont rattachés à aucun point du programme (seuils et termes de
suites surtout).

## 2. Tri — D1 (David, 2026-11-29, « je valide »)

Question posée : pour chaque point, modèle de question (petite fonction de 3 à 8 lignes, valeurs tirées, rattachée
à son point, dans les séries et révisions) ou exercice Python (`/python-exercises`, vrai programme, sans point).

**Modèles de questions (19)** — exemple d'énoncé pour chacun :

| Lot            | Point | Libellé                            | Exemple                                                    |
| -------------- | ----- | ---------------------------------- | ---------------------------------------------------------- |
| 1 listes       | 206   | liste en extension                 | « crée la liste des 5 premiers multiples de 7 »            |
| 1              | 207   | liste en compréhension             | « renvoie la liste des diviseurs de n »                    |
| 1              | 208   | éléments et indices                | « supprime le dernier élément, échange les deux premiers » |
| 1              | 209   | parcourir une liste                | « renvoie le plus grand élément de L »                     |
| 1              | 210   | itérer sur les éléments            | « renvoie la somme des éléments de L »                     |
| 1              | 367   | ajouts successifs                  | « renvoie la liste u₀, …, uₙ avec `append` »               |
| 2 suites       | 236   | terme d'une suite                  | « u₀ = 3, uₙ₊₁ = 2uₙ − 1, renvoie uₙ »                     |
| 2              | 237   | seuil                              | « premier n tel que uₙ > 1000 »                            |
| 2              | 238   | factorielle                        | « renvoie n! »                                             |
| 2              | 239   | Syracuse, Fibonacci                | « renvoie la liste des n premiers termes »                 |
| 2              | 380   | somme de termes                    | « renvoie u₀ + … + uₙ »                                    |
| 3 analyse      | 279   | coefficients des sécantes          | « liste des (f(a+h) − f(a))/h pour h = 1 ; 0,1 ; 0,01 »    |
| 3              | 288   | Newton (cas favorables)            | « f et f′ données ; n fois x ← x − f(x)/f′(x) »            |
| 3              | 298   | Euler pour l'exponentielle         | « y ← y × (1 + h), n fois »                                |
| 3              | 299   | e par (1 + 1/n)ⁿ                   | « premier n tel que (1 + 1/n)ⁿ approche e à 10⁻³ près »    |
| 4 probabilités | 359   | espérance                          | « liste des valeurs et des probabilités → espérance »      |
| 4              | 431   | variance, écart type               | même départ → variance ou écart type                       |
| 4              | 344   | Monte-Carlo, aire sous la parabole | ligne du hasard donnée, même graine (comme 2de)            |
| 4              | 427   | Monte-Carlo, π                     | idem                                                       |

**Exercices Python (2), hors de ce chantier** : 309 (π par Archimède : récurrence des périmètres trop longue pour
une case) ; 360 (fréquence des lettres d'un texte : un vrai texte, 26 compteurs sans dictionnaire). Les exercices
Python n'ont pas de lien vers les points : à créer à part, ou ces deux points restent sans exercice « écrire ».
**Déjà tranché** (`questions-1spe`) : 362, 365 (simuler avec Python ou un tableur) → exercices Python.

## 3. Questions de forme à poser (recos = décisions D1 et D2 de la seconde)

- **Q1 — Forme.** Un modèle par point, 3 variations, énoncé en mots, début de fonction fourni, `exiger: boucle`
  quand le point est une boucle (seuil, sommes, Newton, Euler) ; niveau du modèle : au-dessus des « lire un
  programme » du même nœud ?
- **Q2 — Rangement.** Sur le nœud du point, aucun nœud neuf.
- **Q3 — Accès** : « qui pourra lire quoi, qu'il ne pouvait pas lire avant ? » — personne avant la publication
  (brouillons, migration de nœud et de tags) ; à la publication, les élèves de 1re spé voient les modèles.
- Info, pas à trancher : la case n'entre ni en évaluation notée ni en combat.

**D2 (David, 2026-11-29, les trois recos)** : Q1 comme en seconde ; Q2 sur le nœud du point, aucun nœud neuf ;
Q3 personne de plus avant la publication, à la publication les élèves de 1re spé voient les modèles.

## 3 bis. Lot 1 : listes (2026-11-29)

Script `docs/wip/questions-1spe-programmes/lot-1spe-programmes-1.py` → `scripts/questions/1spe-programmes-1/`
(6 modèles, 3 variations chacun, `rangement` posé ; gabarit et vérification du lot 1 de seconde). Nœuds relevés
en prod (MCP) : tous sous Algorithmique › Listes ; niveau = un au-dessus des modèles « lire » du nœud.

| Modèle                                               | Point | Nœud (› Listes ›)      | Niv. | Variations                                                |
| ---------------------------------------------------- | ----- | ---------------------- | ---- | --------------------------------------------------------- |
| Écrire une liste en extension en Python              | 206   | créer une liste        | 3    | 4 premiers multiples ; milieu `[x, y]` ; `[1, x, x², x³]` |
| Écrire une liste en compréhension en Python          | 207   | liste en compréhension | 2    | diviseurs ; carrés de 0 à n ; termes a × qᵏ               |
| Modifier les éléments d'une liste en Python          | 208   | éléments et indices    | 2    | échanger les deux premiers ; remplacer le dernier ; `del` |
| Parcourir une liste par ses indices en Python        | 209   | parcourir une liste    | 3    | maximum ; position (−1 si absent) ; écarts consécutifs    |
| Itérer sur les éléments d'une liste en Python        | 210   | parcourir une liste    | 3    | somme ; nombre d'éléments > a ; produit                   |
| Construire une liste par ajouts successifs en Python | 367   | créer une liste        | 3    | termes de uₖ₊₁ = q·uₖ − r ; sommes cumulées ; positifs    |

`exiger: boucle` pour 209, 210, 367 (consigne : « avec une boucle `for` »), pas pour 207 (compréhension).

Vérifications :

- **Vrai Python** (`verifier`) : sur tous les tirages, la solution répond, le départ et 3 erreurs typiques par
  variation ratent au moins un essai. Trou trouvé et bouché : suite de 367 constante quand u₀ = r/(q − 1)
  (« u jamais mis à jour » passait) → u₀ de 5 à 9.
- **`create-questions` en simulation** : 6/6 importables (après `\dots` → `\ldots`, variable `i` renommée).
- **Base locale + aperçu admin** (Playwright, vrai Pyodide, ordi Chrome, clair et sombre ; essai temporaire
  `e2e/verifs/lot-1spe-programmes.spec.ts` + `lot-1spe-cas.json`, non commités, effacés avec l'accord de David) : les 18
  solutions → « Juste », les 54 erreurs typiques → « Faux » : 72/72 (6,0 min).

## 3 ter. Lot 1 en prod : brouillons et rangement (2026-11-30)

Lot 1 mergé (#3435). Brouillons créés par David (`create-questions --publier`, `--dir` absolu du worktree de
rangement) : 2190563d (206), bfa71107 (207), 372b299a (208), 663021b5 (209), 11d71cdb (210), 359d806a (367) ;
relevés en prod par le générateur et le `security-auditor` (draft, sans nœud ni tag). Migration générée
`20261129230104_questions_1spe_programmes_1_rangement_tags` + fixture ; `migrations-rangement-tags` vert en local
(5 cas du lot) ; `security-auditor` : rien de bloquant (aucune règle d'accès, statut inchangé, gardes tout-ou-rien,
`updated_at` préservé, rollback gardé). Accès : personne de plus (brouillons).

Mergée (#3438). `db:migrate` lancé par David ; vérifié en prod : les 6 brouillons sur leur nœud, chacun avec
son seul point, `updated_at` inchangé.

Relecture : David « je valide les modèles » (2026-11-30). Garde des niveaux verte ; `publier-lot.ts` en
simulation (6/6), publié par David ; vérifié : les 6 `published`.

## 3 quater. Lot 2 : suites (2026-11-30)

Mergé (#3446). Script `docs/wip/questions-1spe-programmes/lot-1spe-programmes-2.py` → `scripts/questions/1spe-programmes-2/`
(5 modèles, 3 variations chacun, `rangement` posé, gabarit du lot 1). Nœuds relevés en prod (MCP) ; niveau = un
au-dessus du modèle « lire » du même point. `exiger: boucle` partout (consigne « boucle `for` » ou « `while` »).

| Modèle                                                           | Point | Nœud                                 | Niv. | Variations                                                      |
| ---------------------------------------------------------------- | ----- | ------------------------------------ | ---- | --------------------------------------------------------------- |
| Calculer un terme d'une suite en Python                          | 236   | Suites › Généralités sur les suites  | 2    | uₙ₊₁ = b·uₙ + c ; uₙ₊₁ = uₙ + b·n + c ; uₙ₊₁ = uₙ² − a          |
| Écrire un algorithme de seuil en Python                          | 237   | Suites › Modèles d'évolution › seuil | 3    | géométrique (essai sur un terme égal à M) ; baisse en % ; 1+…+n |
| Écrire le calcul d'une factorielle en Python                     | 238   | Dénombrement › … › factorielle       | 2    | n! avec `for` ; premier n tel que n! > M ; liste [0!, …, n!]    |
| Écrire les premiers termes de Syracuse ou de Fibonacci en Python | 239   | Suites › Généralités sur les suites  | 5    | liste de Syracuse ; liste de Fibonacci ; terme avec `x, y`      |
| Écrire le calcul d'une somme de termes en Python                 | 380   | Suites › Généralités sur les suites  | 4    | Σ a·qᵏ ; Σ par récurrence ; somme des n premiers impairs        |

Vérifications :

- **Vrai Python** (`verifier`) : sur tous les tirages, la solution répond ; le départ et 3 ou 4 erreurs typiques par
  variation ratent au moins un essai. Seul flottant : la baisse en % (237), résultat entier, essais loin des égalités.
- **`create-questions` en simulation** : 5/5 importables. Aperçus (`question-specs --apercu 30`) : 102 formules,
  accolades équilibrées, 0 refusée par `validateLatex`. Coefficient de la baisse : `eval:1-p/100` s'affichait
  `\dfrac{9}{10}` → chiffre tiré (`d` dans 7|8|9, `0{,}{{d}}`, code `0.{{d}} * u`).
- **Aperçu admin local** (Playwright, vrai Pyodide, ordi Chrome ; essai temporaire `e2e/verifs/lot-1spe-programmes.spec.ts`
  - `lot-1spe-cas.json`, non commités) : les 15 solutions → « Juste », les 65 faux (départs et erreurs typiques) → « Faux » : 80/80 (3,8 min).

## 3 quinquies. Lot 2 en prod : brouillons et rangement (2026-11-30)

Lot 2 mergé (#3446). Brouillons créés par David (`create-questions --publier`, `--dir` absolu du worktree de
rangement) : 47213fe6 (236), 44196bc2 (237), 1534a5f4 (238, Dénombrement › factorielle), cb9886cf (239),
e3835833 (380). Migration générée `20261130070719_questions_1spe_programmes_2_rangement_tags` + fixture ;
`migrations-rangement-tags` vert en local ; `security-auditor` : rien de bloquant (prod lue : 5 `draft` sans nœud
ni tag, points sur le nœud ou sa sous-notion). Accès : personne de plus (brouillons). Mergée (#3449). `db:migrate` lancé par David ; vérifié en prod : les 5
brouillons sur leur nœud, chacun avec son seul point, `updated_at` inchangé.

Relecture : David « je valide la relecture » (2026-11-30), aucun « À revoir » en base. Garde des niveaux et
`publier-lot.ts` lancés par David (le mode auto refuse même la simulation) ; vérifié : les 5 `published`.

## 3 sexies. Lot 3 : tolérance des décimaux (2026-11-30)

Blocage trouvé avant d'écrire le lot : le juge de la case (`reference_solution` du worker) compare les nombres
avec `eps_abs = eps_rel = 0`. Mesuré en Python : Newton `x - (x**2 - 2)/(2*x)` → `1.4142135623730951`,
`(x + 2/x)/2` → `1.414213562373095` ; Euler `y * (1 + h)` → `2.5937424601000023`, `y + h*y` → `2.5937424601` ;
sécantes avec `10**-k` ou `0.1**k` : listes différentes. Trois choix posés (tolérance dans la case, `round(x, 6)`
imposé, résultats entiers seulement) ; David : « je te suis » → la tolérance.

Outil : clé `tolérance:` (ou `tolerance:`, nombre de ]0 ; 0,001], virgule acceptée ; borne baissée de 1 à 0,001 après la revue :
absolue ET relative, elle vaut aussi pour les entiers, 0,01 laissait passer 151 pour 150) du bloc ` ```python-a-ecrire ` →
`spec.tolerance` → réponse attendue (`tolerance`, Zod `positive().max(MAX_TOLERANCE)`, absente : exact comme avant) → le juge
passe `tolerance: { eps_abs: t, eps_rel: t }` au worker (déjà prêt, validé par son schéma). Tests : parseur,
réponse attendue, juge simulé, génération ; vrai Pyodide (`judge-python-case-real`, `RUN_PYODIDE_REAL=1`) :
Newton écrit autrement faux sans tolérance, juste avec, Newton faux toujours faux. Catalogue (réglage + exemple
Newton), `ubumark.md`, `questions.md`, `outils-manquants.md` § 4.

## 3 septies. Lot 3 : analyse (2026-11-30)

Script `docs/wip/questions-1spe-programmes/lot-1spe-programmes-3.py` → `scripts/questions/1spe-programmes-3/`
(4 modèles, 3 variations chacun, `rangement` posé, `tolérance: 1e-9` partout, `exiger: boucle`). Nœuds et
niveaux relevés en prod (MCP) : niveau = un au-dessus du modèle « lire » du même point.

| Modèle                                                       | Point | Nœud                                       | Niv. | Variations                                                            |
| ------------------------------------------------------------ | ----- | ------------------------------------------ | ---- | --------------------------------------------------------------------- |
| Écrire la liste des pentes des sécantes en Python            | 279   | Fonctions › Dérivation › taux de variation | 6    | liste de pas donnée ; pas 1, 0,1, …, 10⁻ⁿ ; pas divisé par 2          |
| Programmer la méthode de Newton en Python                    | 288   | Fonctions › Dérivation › tangente          | 6    | n étapes (x² − c) ; dérivée de x³ − c à écrire ; arrêt \|f(x)\| < eps |
| Programmer la méthode d'Euler pour l'exponentielle en Python | 298   | Fonctions › Fonction exponentielle         | 3    | y après n pas ; liste [y₀, …, yₙ] ; exp(x) en n pas (h = x/n)         |
| Approcher e avec la suite (1 + 1/n)^n en Python              | 299   | Fonctions › Fonction exponentielle         | 9    | uₙ par n multiplications ; premier n avec e − uₙ < eps ; u₁, u₁₀, …   |

Vérifications :

- **Vrai Python** (`verifier`, même règle que le worker avec `tolérance: 1e-9`) : sur tous les tirages, la
  solution répond ; le départ et 3 ou 4 erreurs typiques par variation ratent ; **2 variantes justes** par
  variation (autre écriture) passent. Contre-épreuve à tolérance nulle : ces variantes sont refusées sur 279,
  288 et 298 (Newton `(x + c/x)/2`, Euler `y * (1 + h)`, `0.1**k`…) : la tolérance sert.
- **`create-questions` en simulation** (base locale) : 4/4 importables. Aperçus (`question:specs --apercu 30`) :
  1 235 formules (97 distinctes), accolades équilibrées, 0 refusée par `validateLatex`.
- **Aperçu admin local** (Playwright, vrai Pyodide, ordi Chrome ; essai temporaire `e2e/verifs/lot-1spe-programmes.spec.ts`
  - `lot-1spe-cas.json`, non commités) : les 12 solutions et 24 variantes justes → « Juste », les 43 erreurs
    typiques → « Faux » : 79/79 (2,9 min).

## 3 octies. Lot 3 en prod : brouillons et rangement (2026-11-30)

`pnpm deploy:prod` (v0.121.0, demandé par David) : tolérance et lot 3 en prod. Brouillons créés par David
(`create-questions --publier`, `--dir` absolu du worktree de rangement) : 4803228a (279), 49060516 (288),
3907ac69 (298), 39028797 (299) ; relevés en prod (draft, sans nœud). Migration générée
`20261130200604_questions_1spe_programmes_3_rangement_tags` + fixture ; `migrations-rangement-tags` vert en local ;
`security-auditor` : rien de bloquant. Accès : personne de plus (brouillons). Mergée (#3486). `db:migrate` lancé par
David ; vérifié en prod : les 4 brouillons sur leur nœud (taux de variation, tangente, Fonction exponentielle ×2),
chacun avec son seul point, `updated_at` inchangé.

Relecture : David « je valide la relecture » (2026-11-30), aucun verdict en base. Garde des niveaux verte
(lancée par moi, lecture seule) ; `publier-lot.ts` refusé au mode auto même en simulation, lancé par David avec
`--publier` ; vérifié : les 4 `published`.

## 3 nonies. Lot 4 : probabilités (2026-11-30)

Script `docs/wip/questions-1spe-programmes/lot-1spe-programmes-4.py` → `scripts/questions/1spe-programmes-4/`
(4 modèles, 3 variations chacun, `rangement` posé, `tolérance: 1e-9` partout, `exiger: boucle`). Nœuds et
niveaux relevés en prod (MCP) : niveau = un au-dessus du modèle « lire » du même point. Monte-Carlo : lignes
`x = random()`, `y = random()` données dans le départ, consigne « Garde telles quelles les lignes qui tirent au
hasard » (comme le lot 2 de la seconde) ; la case refixe la graine 0 avant chaque appel.

| Modèle                                                           | Point | Nœud                                        | Niv. | Variations                                                               |
| ---------------------------------------------------------------- | ----- | ------------------------------------------- | ---- | ------------------------------------------------------------------------ |
| Programmer le calcul d'une espérance en Python                   | 359   | Probabilités › Variables aléatoires         | 6    | listes valeurs/probas ; gain moyen d'un dé ; jeu avec mise               |
| Programmer le calcul d'une variance et d'un écart type en Python | 431   | Probabilités › Variables aléatoires         | 6    | variance (`esperance` donnée) ; écart type, deux boucles ; E(X²) − E(X)² |
| Estimer une aire sous une parabole par Monte-Carlo en Python     | 344   | Statistiques › Échantillonnage › simulation | 3    | carré unité ; rectangle [0 ; a] × [0 ; a²] ; entre y = x et y = x²       |
| Estimer π par la méthode de Monte-Carlo en Python                | 427   | Statistiques › Échantillonnage › simulation | 4    | quart de disque ; disque dans [−1 ; 1]² ; liste de m estimations         |

Vérifications :

- **Vrai Python** (`verifier`, graine 0 avant chaque appel, tolérance 1e-9) : sur tous les tirages, la solution
  répond ; le départ et 4 erreurs typiques par variation ratent ; 2 variantes justes par variation passent.
  Monte-Carlo, pour information : aucune erreur ne passe sur les graines 1 à 29.
- **`create-questions` en simulation** (base locale) : 4/4 importables. Aperçus (`question:specs --apercu 30`) :
  1 107 formules (45 distinctes), accolades équilibrées, 0 refusée par `validateLatex`.
- **Aperçu admin local** (Playwright, vrai Pyodide, ordi Chrome, clair et sombre ; spec et config dans le
  scratchpad, rien dans le dépôt) : 12 solutions et 24 variantes justes → « Juste », 48 erreurs typiques →
  « Faux » : 84/84 (6,7 min). Captures regardées : « $X - \text{mise}$ » collé → « $X$ moins la mise »
  (7/7 rejoués après la retouche).

## 3 decies. Lot 4 en prod : brouillons et rangement (2026-11-30)

Lot 4 mergé (#3493). Brouillons créés par David (`create-questions --publier`, `--dir` absolu du worktree de
rangement) : f526526e (359), 5f74d207 (431), a58eb1f2 (344), 4b209669 (427) ; relevés en prod (draft, sans nœud
ni point). Migration générée `20261130224450_questions_1spe_programmes_4_rangement_tags` + fixture ;
`migrations-rangement-tags` vert en local ; `security-auditor` : rien de bloquant (même SQL que le lot 3 aux données
près, aucune règle d'accès, statut inchangé, gardes tout-ou-rien, `updated_at` préservé, rollback juste ; prod lue :
4 `draft` sans nœud ni tag, points sur leur nœud). Accès : personne de plus (brouillons).

## 4. Chantiers suivants (même travail, un par niveau)

Points `algorithme` sans aucun modèle « écrire » (prod, 2026-11-29) : 1re techno 23, Tle spé 22, Tle techno 13,
Tle complémentaires 13 (aucun modèle du tout), Tle expertes 4 (niveau sans aucun modèle). Ordre proposé : Tle spé,
1re techno, Tle techno ; Tle complémentaires et expertes avec leur chantier `couvrir-niveau`.
