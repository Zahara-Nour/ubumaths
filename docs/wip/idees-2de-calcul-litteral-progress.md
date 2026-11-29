# Chantier `idees-2de-calcul-litteral`

## Reprendre ici

_Mis à jour le 2026-11-29, v6 de 834c734f rajoutée, PR à ouvrir._

- **État** : rubrique publiée ; correctif #3399 mergé ; v6 de 834c734f rajoutée sur `feat/idees-2de-calcul-litteral-v6` (migration `20261129170643`, vue à l'écran, `\dots` → `\ldots`).
- **Prochaine action** : PR → CI → merge → `db:migrate` (4 conditions : accès tranché, preuve rouge, `security-auditor`, additive) → vérifier 7 variations en prod → lever la réservation 834c734f (`idees-ailleurs-repartition.md`) → verser le journal (archive comme `idees-3e-calcul-litteral`).
- **En attente de David** : rien.
- **Pièges en cours** : scripts sur `.env` (PROD) ; `db push` « inserted before » → `--dry-run --include-all` d'abord ; `migration list --linked` avant `db:migrate`.
- **Worktree / branche** : `ubumaths-wt-idees-2de-calcul-litteral-v6` · `feat/idees-2de-calcul-litteral-v6`.

Page à cocher : https://claude.ai/artifact/M97aisPBnJirojqH6FPKsg (Oui / Non / Autrement + note, collection `verdicts`).

## Ouverture (2026-11-29)

- Rubrique « Calcul littéral, équations, inéquations » de Seconde : 55 exercices, de 2L10-1 à 2L31-2 (anciennes versions exclues).
- Lots du relevé : A (2L10, 2L11), B (2L12, 2L13), C (2L14, 2L20, 2L21), D (2L22, 2L30, 2L31).
- Nos modèles comparés : Seconde (points 2-262 à 2-281, 2-284, 2-285, 2-326, 2-328, 2-330, 2-337, 2-424, 2-429 à 2-432, 2-446 à 2-463, 2-489, 2-496), plus les voisins de 3e, 4e et 5e.

## Phase 0 (2026-11-29)

Fiches (détail sur la page à cocher et dans le relevé). Si tout est oui : 42 variations sur 14 modèles
publiés, 8 modèles neufs (26 variations), tous en Seconde.

| Fiche | Idée                                                                          | Recommandation                               | Point                       |
| ----- | ----------------------------------------------------------------------------- | -------------------------------------------- | --------------------------- |
| F1    | Factoriser : facteur commun, A² − B² affines, « pas factorisable »            | 5 variations de d1648508                     | 2-262                       |
| F2    | Application numérique : Ep, résistances en parallèle, °F                      | 3 variations de c1c9cfc3                     | 2-496                       |
| F3    | Isoler une grandeur : trapèze, rectangle, taux, littéral pur                  | 4 variations de ec690625                     | 2-273                       |
| F4    | Équations du 1er degré plus riches, une en case « résolution »                | 4 variations de 834c734f                     | 2-279                       |
| F5    | Se ramener au produit nul                                                     | 4 variations de bb3b8e76                     | 2-267                       |
| F6    | Équations avec un carré                                                       | 3 variations de ac9579d6                     | 2-281                       |
| F7    | Équation quotient, solution écartée                                           | 3 variations de 9ed8c72e                     | 2-269                       |
| F8    | Mettre en inéquation : deux tarifs, figure, programme                         | 3 variations de ab668c94                     | 2-278                       |
| F9    | Inéquations avec parenthèses ou quotient                                      | 2 variations de bb5fa6ef                     | 2-280                       |
| F10   | Encadrer mx + p (m < 0, racine)                                               | 2 variations de d15b096f                     | 2-424                       |
| F11   | Encadrer mx + py                                                              | 1 variation de 57585d68                      | 2-263                       |
| F12   | Inéquation produit sans tableau fourni                                        | 3 variations de 71174c9c                     | 2-450                       |
| F13   | Inéquation quotient sans tableau fourni                                       | 2 variations de 118c4696                     | 2-451                       |
| F14   | Choisir la forme puis calculer (a ≠ 1)                                        | 3 variations de 610a25fb                     | 2-275                       |
| N1    | Identités remarquables, coefficients négatifs ou fractions                    | nouveau modèle, 4 variations                 | 2-262                       |
| N2    | Développer et réduire une somme de carrés et de produits                      | nouveau modèle, 5 variations                 | 2-262                       |
| N3    | Écrire en un seul quotient                                                    | nouveau modèle, 4 variations                 | 2-262                       |
| N4    | Calculer une expression (x négatif, fraction, racine)                         | nouveau modèle, 4 variations                 | 2-262                       |
| N5    | Ces nombres sont-ils solutions ?                                              | nouveau modèle, 2 variations                 | **sans point ? (question)** |
| N6    | Trouver l'erreur dans une résolution                                          | nouveau modèle, 2 variations                 | 2-279                       |
| N7    | Position relative de deux droites, par le calcul                              | nouveau modèle, 2 variations                 | 2-280                       |
| N8    | Problèmes qui mènent à ax + b = cx + d                                        | nouveau modèle, 3 variations                 | 2-279                       |
| O1    | Résoudre ligne par ligne une inéquation ou un produit nul                     | à ajouter à `outils-manquants.md`, plus tard | —                           |
| R     | Collège déjà couvert ; forme canonique, 2nd degré non factorisé (hors bornes) | rien                                         | —                           |

Questions posées à David :

- **N5** : aucun point de Seconde ne dit « tester une solution » (5-036 est de 5e, interdit pour un modèle
  de 2de). Recommandation : modèle rangé sans point.
- **O1** : l'ajouter à la liste des outils manquants, « plus tard ».
- **Question d'accès** des migrations : personne ne gagne d'accès (rangement et variations).

### Décisions de David (2026-11-29, « je te suis » sur mes recommandations)

- Retenues telles quelles : F1, F3 à F7, F9, F12 à F14, N1, N2, N4, N6, N7, N8.
- F2 : la seule variation des résistances en parallèle. F8 : tarifs et figure (pas le programme de
  calcul). F10 : m négatif seulement (pas la racine). **F11 abandonnée** (57585d68 non réservé).
- N3 : à écrire si une règle impose « un seul quotient » ; sinon reportée et ajoutée aux outils
  manquants. Vérifié : un motif `requiredForm` `{ pattern: 'u/v' }` existe (exemple de questions.md
  § 4, modèle cdb5a1cf) → N3 s'écrit.
- N5 rangé **sans point** (aucun point de Seconde ne dit « tester une solution »).
- O1 → outil n° 89 de `outils-manquants.md`, plus tard.
- Bilan : 13 modèles publiés (36 variations), 8 modèles neufs (26 variations).

## Lot écrit (2026-11-29)

Quatre agents (`pedagogy-expert`, Sonnet), un script chacun : `-publies-a.py` (F1, F3 à F7, 23 variations),
`-publies-b.py` (F2, F8 à F10, F12 à F14, 14 variations — F11 abandonnée), `-neufs-a.py` (N1 à N4),
`-neufs-b.py` (N5 à N8). Rejoué par moi : 21 fichiers verts. Corrigé : `\textcolor` hors `$` dans les
deux variations neuves d'ab668c94. Écarts notables des agents :

- **F10** : la variation « m négatif » existait déjà (2ᵉ de d15b096f) ; l'agent a écrit une voisine
  (inégalités strictes, p − kx). Question à David : la garder ou la retirer.
- **N3** : le motif `u/v` refuse une réponse juste écrite `-\frac{x-10}{x(x+5)}` (signe devant la barre)
  et accepte un quotient de quotients. Question à David.
- F12, F13 : racines entières seulement (domaines du bloc ```variation), les quatre sens tirés dans une
  même variation. F14 : deux erreurs prévues sur f(0). N6 : quatre erreurs tirées (une par étape).
  N7 : « intervalle de g au-dessus » fusionnée avec « sens non changé ». N8 v3 : on demande la longueur.
- Messages d'erreur prévue écrits sous leur forme réécrite par le moteur (`\left( … \right)`).

## Revue (2026-11-29)

`code-reviewer` (Opus) : 5 points à corriger, tous corrigés par les agents auteurs puis rejoués par moi.
Facteurs sans diviseur commun en d1648508 v2 et v4 (une factorisation plus poussée était refusée) ;
ab668c94 : la moitié des tirages tombe sur la borne (strict et large donnaient le même nombre) ; messages
d'erreur prévue alignés (N2 v0, ec690625 v8) ; erreurs prévues qui tombaient sur la bonne réponse rendues
impossibles (N2, d15b096f) ; lettres absentes de l'énoncé remplacées par les valeurs (N6, N7) ; division
par ±1 exclue (N6) ; ligne en double (834c734f v3) ; consignes complétées (71174c9c v6 : point isolé ;
834c734f v4 : fraction irréductible). Reste N3 (signe − devant la barre), en attente de David.
Essai local : 8 brouillons créés, aperçus N3, N5, N6 relus (rendu et réponses justes), 0 erreur de console
hors analytics de Vercel.

### Décisions de David (2026-11-29, « je te suis », suite)

- **F10 retirée** : la variation « m négatif » existait déjà (2ᵉ de d15b096f). d15b096f quitte le lot,
  réservation levée.
- **N3, option (a)** : consigne « écris le signe − au numérateur » ; motif `u/v` avec `acceptable: '-(u/v)'`
  (`'-u/v'` se lit (−u)/v et ne reconnaît pas le signe devant la barre). Une réponse juste avec le − devant
  la barre vaut ½ point, avec la phrase par défaut : ni le `message` du motif ni une erreur prévue de même
  valeur ne s'affichent pour une forme `acceptable` (`expected-errors.ts` ne les lit que sur `bad_form`).

## Migrations (2026-11-29)

- `rangement` ajouté aux 8 neufs, chemins relevés en prod (`curriculum_points.node_id`) : N1 à N4 →
  `Algèbre > Calcul littéral` (2-262) ; N6, N8 → `Algèbre > Équations : premier degré > ax + b = cx + d`
  (2-279) ; N7 → `Algèbre > Inéquations : premier degré` (2-280) ; N5 → `Algèbre > Équations : premier
degré`, `"point": null` (forme acceptée par `lireRangement`).
- `20261129141831_…_neufs_rangement_tags.sql` (8 modèles) et `20261129141841_…_publies_contenu.sql`
  (12 modèles, 36 variations : le « 35 » du bloc précédent était une faute de compte ; F2 en a 1, F10
  retirée, F11 abandonnée).
- Tests `migrations-rangement-tags`, `migrations-contenu-publie` : 685 verts ; corps des deux migrations
  vidé (rollback gardé) → 9 rouges ; restaurées d'une copie (`cmp` identique), de nouveau vertes.
- `security-auditor` (Opus) : aucun finding bloquant, ni élevé, ni moyen ; personne ne gagne ni ne perd
  d'accès. Deux faibles : vérifier après `db:migrate` que le trigger `updated_at` est réactivé
  (`tgenabled = 'O'`) ; la migration de contenu tolère un modèle absent (les 12 existent en prod).

### CI rouge et variation retirée (2026-11-29, décision de David : « je te suis »)

- `student-answer-safety.render.test.ts` rouge sur #3376 : la case « résolution » (834c734f v6, la 1ʳᵉ en
  prod) a ses lignes séparées par `\\` dans la valeur de la case ; `blankViews` (`expected-result.ts`)
  passe toute la valeur à `neutralizeStudentLatex`, qui retire `\\` hors matrice → le corrigé affiche
  `2x=4\\x=2` en « 2x = 4 = 2 ». Le jugement n'est pas touché, seul l'affichage.
- Option (a) suivie : v6 retirée du lot (mise de côté, specs comprises, dans
  `docs/wip/questions/idees-2de-calcul-litteral-834c734f-resolution.json`) ; correctif de l'affichage
  (ligne par ligne, chaque ligne neutralisée) dans une PR à part, avec `code-reviewer` + `security-auditor`,
  puis v6 rajoutée.
- Migration de contenu régénérée : `20261129151928_…_publies_contenu.sql` (35 variations, 834c734f +3) ;
  rouge sans son corps (5), verte avec ; test de sécurité vert (54).

### Correctif : corrigé de la case « résolution » ligne par ligne (2026-11-29)

- `resolutionStudentLatex` (`expected-result.ts`) : lignes découpées par `parseResolutionAnswer`,
  chacune neutralisée, `&` échappés, mise dans un groupe `{…}`, rendu `\begin{array}{l}…\end{array}` ;
  bornes sur la réponse entière, > 20 lignes → texte inerte (comme `parametricStudentLatex`).
- Test de corpus `student-answer-safety.render.test.ts` : réponses des specs d'une case résolution lues
  ligne par ligne. Essai avec v6 remise dans `834c734f.json` : test d'origine rouge (les 6 réponses de
  #3376), test adapté vert ; fichier restauré d'une copie.
- Tests `expected-result-resolution.test.ts` (11) : rouge sans le branchement dans `blankViews`.
- `code-reviewer` : aucun finding bloquant ni à corriger (`detail.answer` garde la valeur entière).
- `security-auditor` (Opus) : **bloquant** : `[999em]` en tête de ligne, collé au `\\` posé par le code,
  devenait l'espacement du tableau (1 000em, ou ligne remontée par-dessus la page du professeur) →
  chaque ligne groupée, test `< 50em` (rouge avant : 1001em). **Moyen** : hauteurs cumulées (20 lignes
  profondes ≈ 97em, contre 34em pour une réponse ordinaire), sans blocage de page → accepté, écrit en
  commentaire et figé par un test (`< 120em`). Faible : constante renommée `MULTILINE_INERT_PREVIEW`.

### 834c734f v6 rajoutée (2026-11-29, worktree `ubumaths-wt-idees-2de-calcul-litteral-v6`)

- v6 (case « résolution ») remise à la fin de `834c734f.json`, 7 specs comprises ; `question:specs` :
  30 specs, 350/350 tirages. Migration générée : `20261129170643_…_publies_contenu.sql` (834c734f
  seul, +1 variation ; les 11 autres déjà identiques à la prod).
- **Vu à l'écran** (`/dev/modeles`, onglet « Contrôle blanc », Playwright, compte admin local) :
  résolution juste → « Juste », trois lignes l'une sous l'autre ; ligne 1 fausse → « Faux », lignes
  en rouge l'une sous l'autre, remarque « La ligne 1 n'a pas les mêmes solutions que la précédente » ;
  0 erreur de console.
- **Trouvé à l'écran** : `x=\dots` de la consigne rendu en commande brute (MathLive ne connaît pas
  `\dots`, seulement `\ldots` / `\cdots`) → `\ldots`, revu à l'écran (« x = … »). Hors chantier : 64
  autres `\dots` dans `scripts/questions/` (ex. `logique-1spe/A-05`, `suites-1spe/4-07`,
  `2de-programmes-11a/08` à `10`), à signaler à David.
- Base locale : rollback de la 1ʳᵉ génération (`…170029`, remplacée) joué en local seulement, sa
  ligne d'historique retirée, puis `db:a-jour` (7 variations, `\ldots`).
