# Chantier « questions-1spe-programmes » — les programmes Python à écrire de la 1re spé, en modèles de questions

> Suite de `questions-2de-programmes` (clos le 2026-11-29, journal `docs/archive/wip/questions-2de-programmes-progress.md`,
> même démarche, mêmes pièges de la case). Démarche : [couvrir-un-niveau.md](../pratiques/couvrir-un-niveau.md)
> (skill `couvrir-niveau`). Outil : case « programme Python » (bloc ` ```python-a-ecrire `, outil 49, #3318 ; même
> graine pour l'élève et la solution, #3390, en prod depuis la v0.120.0) — [ubumark.md](../systeme/ubumark.md)
> § « Programme Python exécuté ». Bornes : `docs/systeme/programmes/bornes/lycee/1spe.json` (§ Algorithmique :
> listes seulement comme collection) ; BO : `src/lib/server/programmes/transcriptions/`.

## Reprendre ici

_Mis à jour le 2026-11-30, lot 1 publié._

- **État** : lot 1 (listes, 6 modèles) publié en prod, vérifié (§ 3 ter). Reste du relevé : lot 2 (suites) et
  suivants (§ 2).
- **Prochaine action** : lot 2 (suites) : nouveau worktree `ubumaths-wt-questions-1spe-programmes-suites`, relevé
  des points et des nœuds en prod, script de lot sur le gabarit du lot 1, vérifications (vrai Python, simulation,
  aperçu), PR.
- **En attente de David** : rien.
- **Pièges en cours** : (de la seconde) un départ `while ...:` boucle sans fin ; aucun Python côté serveur ; cases
  Python hors des corpus de garde (#3348) ; écritures en prod → David avec `!` ; la case refixe la graine 0 avant
  chaque appel. Pas de dictionnaire. La case compare SANS tolérance ; `exiger: boucle` ne voit pas une liste en
  compréhension ; variable `i` ou `e` = nombre du moteur ; `\dots` refusé (`\ldots`).
- **Worktree / branche** : aucun (dépôt principal, `main`).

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

## 4. Chantiers suivants (même travail, un par niveau)

Points `algorithme` sans aucun modèle « écrire » (prod, 2026-11-29) : 1re techno 23, Tle spé 22, Tle techno 13,
Tle complémentaires 13 (aucun modèle du tout), Tle expertes 4 (niveau sans aucun modèle). Ordre proposé : Tle spé,
1re techno, Tle techno ; Tle complémentaires et expertes avec leur chantier `couvrir-niveau`.
