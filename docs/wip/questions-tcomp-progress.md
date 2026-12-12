# Chantier « questions-tcomp » : couvrir les maths complémentaires de Terminale

> Démarche : [couvrir-un-niveau.md](../pratiques/couvrir-un-niveau.md) (skill `couvrir-niveau`).
> Niveau : `T_COMP`, option mathématiques complémentaires de Terminale générale.
> Bornes : `docs/systeme/programmes/bornes/lycee/tcomp.json` → `["T_COMP"]`, lecture et décisions ltc-N dans `tcomp.md`.

## Reprendre ici

_Mis à jour le 2026-12-12, lot 9 publié : niveau couvert (179 / 179)._

- **État** : **les 179 points T_COMP ont un modèle publié** (lots 0a-9 ; 230 modèles publiés au niveau, 0 brouillon).
  Lot 9 « statistique » relu par David et publié le 2026-12-12 (§ 18).
- **Prochaine action** : clôture du chantier si David la confirme : versement du durable dans `docs/systeme/`,
  journal archivé.
- **En attente de David** : son accord pour clore (versement + archivage).
- **Pièges en cours** : pas de valeur décimale dans les messages ; messages écrits sous leur forme réécrite ;
  `form` stricte par défaut (forme développée = `bad_form`) ; écart V281 (`q^{k−1} − q^k` jugé faux) ; densités
  sur [0 ; +∞[ par la limite de ∫₀ˣ (ltc-3), pas de variance de la loi exponentielle.
- **Worktree / branche** : aucun (retirés par `pr:merger`).

## 1. Relevé (prod, lecture seule, 2026-12-11)

- **178 points** `T_COMP` actifs (90 connaissances, 61 savoir-faire, 15 démonstrations, 13 algorithmes ; un point en
  plus dans le décompte par rubrique). **78** ont au moins un modèle publié (44 savoir-faire, 34 connaissances,
  **0 démonstration, 0 algorithme**), **101** aucun. Spécialité pour comparaison : 299 sur 326.
- **96 modèles** `'T_COMP' = any(grades)`, tous publiés, presque tous partagés avec la Tle spé. 4 n'ont aucun point
  TCOMP : 50feeefd (dérivées eᵘ, ln u, u²), a6b6db45 (limite de ln en 0), dd0ee69a (encadrer une intégrale),
  a80a780f (caractérisations de la convexité).
- 5 modèles de 2de portent TCOMP-302 sans le niveau T_COMP : permis (point d'un niveau suivant).
- Aucun chantier antérieur sur ce niveau en modèles de questions ; deux fiches d'exercices (loi binomiale, loi
  géométrique, octobre 2026). La plateforme d'idées n'a presque pas d'exercices `TCA` : `/idees-rubrique` n'y
  apporte rien.

## 2. L'existant contre les bornes

Vérifié par quatre lectures parallèles (variations tirées, plages, corrigés). Détail par modèle :
[suites et limites](questions-tcomp/verif-suites-limites.md) ·
[fonctions, ln, convexité](questions-tcomp/verif-fonctions.md) ·
[primitives, intégration](questions-tcomp/verif-integration.md) ·
[probabilités et statistique](questions-tcomp/verif-probas-stats.md).

| Rubrique              | Modèles T_COMP lus | OK  | Réserve | Partiel / à retoucher                             |
| --------------------- | ------------------ | --- | ------- | ------------------------------------------------- |
| Suites et limites     | 13                 | 8   | 4       | a6b6db45 : bon contenu, règle du nœud (Q4 suites) |
| Fonctions, ln, convex | 23                 | 17  | 4       | d3301f2d, 14036c68 var. 4-5 (aˣ, x réel)          |
| Primitives, intégrale | 27                 | 24  | 1       | dd0ee69a : nœud (Q1 intégration)                  |
| Probas, statistique   | 36                 | 33  | 3       | —                                                 |

Écarts d'affichage relevés (à corriger dans le lot 0 ou à inscrire au registre) : 04ec9518 v4 « −1x − 2 » ;
b52c53d8 v3 `ln` sans antislash ; d3301f2d v6 `ln(4x+0)` ; 560effd0 v2 `1-1e^{…}`.

## 3. Points sans modèle : bilan

| Rubrique              | Sans modèle | Couverts par un tag (tel quel) | Restent | Classes   |
| --------------------- | ----------- | ------------------------------ | ------- | --------- |
| Suites et limites     | 23          | 5 (+2 avec réserve)            | 16      | 13 A, 3 B |
| Fonctions, ln, convex | 27          | 16                             | 11      | A et B    |
| Primitives, intégrale | 17          | 11                             | 6       | A (4) + Q |
| Probas, statistique   | 37          | 11 (+2 avec réserve)           | 24      | A et B    |

- **Aucun point en classe C ni D** : pas d'outil neuf à créer. Outils servis : `courbe` (dont `aire:`), `probtree`,
  `loi`, `frequences-cumulees`, `python-a-ecrire`, `ranger`, geste `construire` (outil 48, escalier de 211).
- Démonstrations et algorithmes : format de la Tle spé (« Démontrer… » à trous + `ranger`, « Programmer… en
  Python ») ; démonstrations T_COMP par calcul direct (pas de somme de variables aléatoires).
- Après la migration de tags, il resterait **environ 57 points** à couvrir par des modèles neufs (chiffre à recompter
  après les réponses du § 4, qui en déplacent quelques-uns).

## 4. Questions à David (2026-12-11)

Recommandation entre crochets. Le détail et les exemples sont dans le rapport de la rubrique.

**Suites et limites**

- S1 (−1)ⁿ comme exemple de suite sans limite dans les conjectures, alors que seule la raison positive est au
  programme. [oui pour l'exemple qui oscille ; retirer (−1/5)ⁿ → 0, 849aabbc v8]
- S2 Arithmético-géométrique avec a < 0 (9f14d672 v3, 667a3618 v4). [garder la spirale ; 9f14d672 v3 → a ∈ {2…5}]
- S3 « Forme indéterminée » : la reconnaître oui, la lever non ? [oui ; retirer 98ba277c v3]
- S4 Points 221, 334-338 (limites des fonctions de référence) rangés sur « opérations », les modèles sur « limites
  usuelles ». [déplacer les six points sur « limites usuelles » ; a6b6db45 → « limites usuelles », tag 338]
- S5 81ff485d fait surtout 213 (solution constante). [le retaguer 213, modèle neuf pour 208]
- S6 Factorielles pour approcher e (96b59ee9 v0, b7fd4743 v2). [retirer ces variations, taguer 218]
- S7 Seuil sans algorithme pour le point « algorithme » 216. [non : modèles Python seulement]
- S8 x ↦ 1,4ˣ (x réel) hors borne. [hors borne ; sans effet]

**Fonctions, ln, convexité**

- F1 50feeefd couvre trois points (eᵘ, ln u, u²). [le scinder en trois modèles]
- F2 2ˣ = 49 avec x réel dans d3301f2d et 14036c68. [à trancher ; même calcul que n ln q]
- F3 Tag T_COMP de modèles de 1re spé (exponentielle, point 379), comme pour la 1re générale. [oui]
- F4 Courbe tracée avec un sinus, jamais affiché (37ce7759, 98f9d4b2). [admis]
- F5 Allure des courbes (232) : modèles de 2de sans exp ni ln, ou modèle neuf avec exp et ln. [modèle neuf]
- F6 « TVI sans continuité » (928de202). [à trancher]
- F7 Newton « racine cubique » (85a3aec6), notation ∛2. [ne pas le taguer, f8d3aff1 suffit]

**Primitives et intégration**

- I1 Point 354 (encadrer une intégrale) sur « aire algébrique », les modèles sur « positivité et inégalités ».
  [déplacer le point]
- I2 90ddb100 (équations différentielles « autres ») : deux variations hors borne. [modèle neuf T_COMP pour 245]
- I3 7a0b795c sur 269 ou 355. [le passer sur 355, QCM de cours neuf pour 269]
- I4 Chasles avec intégrales négatives et bornes inversées (3b396d9c). [garder en T_COMP]
- I5 Toutes les rattaches en une seule migration, avec la correction d'affichage de b52c53d8. [oui]

**Probabilités et statistique**

- P1 1043c29e calcule la variance de Bernoulli, le point dit écart type. [remplacer par σ]
- P2 Démontrer E(X) = np pour n ⩽ 3 par le calcul direct (modèle neuf). [oui]
- P3 Droite de régression « par calcul », formules données dans l'énoncé. [dans le point]
- P4 Ajustement au jugé et méthode de Mayer hors programme : 3fec6b41 non tagué, modèle neuf pour 327. [oui]
- P5 Bayes en T_COMP : 69a05f98 suffit, ou modèle « test médical » (sensibilité, spécificité). [à trancher]
- P6 Déciles : série brute et lecture graphique (classes) dans un même modèle. [oui, une variation chacune]

### Décisions (David, 2026-12-11)

« je valide » : toutes les recommandations ci-dessus. Puis « je te suis » sur les trois restantes :

- **F2** : les variations 2ˣ = 49 / 8ˣ = 16 de d3301f2d et 14036c68 sont corrigées en place avec une exponentielle
  (e^{2x} = 49) ; les deux modèles restent au niveau.
- **F6** : 928de202 n'est pas rattaché (222 a trois modèles plus sûrs).
- **P5** : 69a05f98 rattaché à 302 (lot 0a) ; lire a9c71276 « Test de dépistage » (T_SPE) : rattaché s'il tient, sinon
  modèle neuf « test médical » (sensibilité et spécificité définies dans l'énoncé).
- **Question d'accès du lot 0a** approuvée : les classes de Tle compl. voient les modèles rattachés ; personne ne perd rien.

## 5. Suite prévue (après les réponses)

1. **Lot 0** : migration de tags (≈ 43 points couverts sans écrire de modèle) + retouches de variations tranchées
   (§ 7 de la démarche : instantané d'abord) + déplacements de points (S4, I1) s'ils sont acceptés.
2. **Lots de modèles neufs**, un thème par lot, 3 à 10 modèles : suites et limites ; ln et dérivées ;
   intégration ; lois discrètes ; lois à densité ; statistique à deux variables ; démonstrations ; algorithmes.

## 6. Lot 0a : rattachements tels quels (2026-12-11)

`scripts/questions/tcomp-0a-rattachements/` : 73 modèles publiés exportés de la prod, champ `rangement`
(`niveauxAjoutes: T_COMP` sauf a80a780f, déjà au niveau ; un `pointsAjoutes` TCOMP chacun). Migration générée
`20261211095355_questions_tcomp_0a_rattachements_rangement_tags.sql` et sa fixture : aucun refus ; test
`migrations-rangement-tags` vert (409). Points couverts en plus : 203, 216, 222, 226, 227, 241, 244, 246, 248, 256,
257, 258, 260, 261, 262, 263, 274, 275, 282, 283, 284, 286, 289, 292, 296, 303, 317, 318, 319, 320, 324, 325, 330,
333, 339, 341, 348, 349, 352, 356, 358, 377, 379 (+ 302 au niveau, bonus 249 et 251).
Réserves retenues (dans la borne) : eeb72d3a (261), 04e65a91 (296), 43f277b2 (203, exemple qui oscille, S1).
Mergé (#3855), `db:migrate` joué le 2026-12-11, relu en prod : 121 / 179 points couverts, 0 modèle T_COMP non
publié, trigger `updated_at` à `O`. Écarté : dc5ae580, 303aeac2 (réserves), 928de202 (F6), 85a3aec6 (F7).

## 7. Lot 0b : déplacements de points et retags (2026-12-11)

Worktree `ubumaths-wt-questions-tcomp-lot0b`, branche `feat/questions-tcomp-lot0b`. Relevé MCP (prod, lecture seule) :

- Points 221, 334-338 sur « Limites de fonctions › opérations », **354** sur « Intégrale et aire › aire algébrique » :
  aucun tag (ni modèle ni exercice), le déplacement ne casse rien. Cibles actives : « limites usuelles »
  (`d4b6eedb`), « Calcul d'intégrales › positivité et inégalités » (`0cc8d703`).
- 81ff485d (sous-notion « solution constante », tag TCOMP-208) → 213, sur ce nœud : accepté par la règle.
- 7a0b795c (notion « Valeur moyenne », TCOMP-269 + TSPE-609) → 355, même notion : accepté.
- dd0ee69a (« positivité et inégalités », TSPE-489) + TCOMP-354 après le déplacement : accepté.
- a9c71276 « Test de dépistage » : niveaux **{1_SPE, T_TECHNO}** (pas T_SPE), sous-notion « probabilités totales »,
  tags 1SPE-340, TTECHNO-056 ; + T_COMP et TCOMP-302 (sur la notion) : accepté.
- ⚠️ **a6b6db45** porte **TSPE-441** (« Limites en 0 et en +∞ » du ln), posé sur « Logarithmes › courbe ». Le
  déplacer sur « limites usuelles » casse ce tag (règle du nœud) : la recommandation S4 ne l'avait pas vu.
  Q8 posée à David. (TSPE-441 a un autre modèle, 99326dee.)

**Décisions (David, 2026-12-11)** : Q8 = (a), a6b6db45 n'est pas déplacé (garde TSPE-441) ; 338 aura un modèle neuf
dans le lot « limites ». Question d'accès : personne ne gagne d'accès (modèles déjà publiés), seul a9c71276 apparaît
en plus au niveau Tle compl. ; personne ne perd de lecture.

Migration à la main `20261211102140_questions_tcomp_0b_points_et_retags.sql` (gardes : 7 points sur leur nœud
d'origine et sans tag, 4 modèles publiés aux niveaux et tags exacts du relevé, tout ou rien ; rollback gardé) ; test
`tests/integration/questions-tcomp-0b-points-et-retags.test.ts` : 12 verts, rouges sans la migration.

Mergé (#3856) après un premier passage rouge de la CI (anciens tests de migration : `seed-curriculum-points-tcomp`,
`questions-tspe-lot2`, ceux de `later-migrations.ts`), corrigé dans la PR. `db:migrate` joué le 2026-12-11 (seule
migration en attente), relu en prod : 122 / 179 points couverts.

## 8. Lot 0c : contenu corrigé en place (2026-12-11)

Worktree `ubumaths-wt-questions-tcomp-0c`, branche `feat/questions-tcomp-lot0c`. Dossier
`scripts/questions/tcomp-0c-contenu/` : modèles exportés de la prod, corrigés par `corriger.py` (rejouable sur un
export neuf ; chaque correction vérifie l'état de départ). ⚠️ Les rapports `verif-*.md` numérotent les variations
**à partir de 1**, les fichiers à partir de 0.

Corrigés, specs vertes, rendu relu au tirage (`question:specs --apercu 80`) :

- **F2** d3301f2d v3 `e^{ax} = b` (x = ln b / a), v4 `(eˣ)^u = e^v` ; 14036c68 v3 `e^{ax} <|⩾ b`, v4 `e^{−ax} <|⩾ b`
  (sens qui change). Les deux modèles gardent leurs niveaux (T_SPE, T_COMP).
- **S2** 9f14d672 v3 : a ∈ {2, 3, 4, 5} (spec a = −3 remplacée par a = 3).
- **S3** 98ba277c v3 : encadrement `L − a·0,5ⁿ ⩽ uₙ ⩽ L + b/n`, plus de forme indéterminée à lever.
- **Affichage** : 04ec9518 v4 `−x + 3` ; 560effd0 v1 `1 − e^{?}` et v0 (corrigé) `e^{2x+x}` ; b52c53d8 v2 `\ln` ;
  d3301f2d v5 `ln(4x + 0)` (b, d ≠ 0) et `1x = −9` du corrigé.

**Décisions (David, 2026-12-11, « je te suis »)** : ces modèles servent aussi la Tle spé ou la 1re spé, où le
contenu visé est au programme ; on n'y touche pas.

- **S1** : 849aabbc (1_SPE seul, jamais rattaché ; 203 déjà couvert) reste tel quel.
- **S6** : 96b59ee9 et b7fd4743 (T_SPE seul, factorielles au programme) restent tels quels ; modèle Python neuf pour
  218 dans le lot « suites et limites ».
- **P1** : 1043c29e (« variance », titre non modifiable par migration) reste tel quel ; modèle neuf « Loi de
  Bernoulli : écart type » pour 359, et 359 retiré de 1043c29e (migration à la main) quand il sera publié.
- **F1** : 50feeefd reste tel quel ; trois modèles neufs (228, 342, 343) dans le lot « ln et dérivées ».

Migration générée `20261211110424_questions_tcomp_0c_contenu_contenu.sql` (7 modèles, 11 variations corrigées, aucun
refus) et sa fixture ; `migrations-contenu-publie` vert (695). Question d'accès : aucune (modèles déjà publiés, mêmes
niveaux et tags).

Mergé (#3857), `db:migrate` joué le 2026-12-11 (seule migration en attente), relu en prod : les 7 modèles
publiés, aux mêmes niveaux, portent le contenu corrigé, plus aucune trace de l'ancien.

## 9. Lot 1 « suites » : phase 0 (2026-12-11)

Relevé prod (lecture seule) : **57 points** T_COMP sans modèle publié. Le thème « suites et limites » en compte 15,
coupé en deux lots : **lot 1 « suites »** (206, 207, 208, 211, 215, 217, 218, 332), puis **lot 2 « limites de
fonctions »** (221, 334-338, 378). Bornes : `tcomp.json` (206 q ⩾ 0 ; 207 0 ⩽ q < 1 ; 208 a ⩾ 0 pour la limite ;
215, 217, 218 sans borne propre ; 332 admis, sans démonstration).

| #   | Point | Sous-notion (nœud)                             | Modèle                                                    | Niv. | Variations (forme de réponse)                                                                                                                                                                                                                       |
| --- | ----- | ---------------------------------------------- | --------------------------------------------------------- | ---- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| M1  | 206   | Limites de suites › suites géométriques        | Cours : limite de qⁿ, raison positive                     | 1    | q > 1 (1,2 ; 1,5 ; 2 ; 3) → +∞ ; 0 < q < 1 (0,3 ; 0,5 ; 0,8 ; 0,95) → 0 ; q = 1 → 1 (case) ; « pour quels q ⩾ 0 qⁿ → 0 ? » (choix : 0 ⩽ q < 1, q > 1, q = 1, q ⩽ 1)                                                                                 |
| M2  | 207   | Limites de suites › suites géométriques        | Cours : limite de 1 + q + … + qⁿ, 0 ⩽ q < 1               | 2    | q fraction (2/3, 3/4, 4/5) → 1/(1 − q) ; q décimal (0,2 ; 0,5 ; 0,6 ; 0,8) ; formule du cours en choix (1/(1 − q), 1/(1 + q), q/(1 − q), +∞). Distinct de 708f8a08 (1/r) et de 1ebd1c86                                                             |
| M3  | 208   | Suites arithmético-géométriques › limite       | Suite arithmético-géométrique : la reconnaître, sa limite | 3    | laquelle est arithmético-géométrique (choix : uₙ₊₁ = 0,8uₙ + 3 / 0,8uₙ + 3n / uₙ² + 3 / uₙ = 0,8n + 3) ; modéliser (« 20 % partent, 300 arrivent » → a = 0,8, b = 300, deux cases) ; 0 < a < 1 → ℓ ; a > 1 → +∞ ou −∞ selon u₀ face à ℓ, u₀ = ℓ → ℓ |
| M4  | 211   | Suites récurrentes › escalier                  | uₙ₊₁ = f(uₙ) : construire l'escalier                      | 3    | `construire 3` (outil 48, premier modèle publié à s'en servir) : f(x) = √(x + 2) ; f(x) = 0,5x + 2 ; f(x) = 6/(x + 1) (escalier en spirale). Une case par terme                                                                                     |
| M5  | 215   | Limites de suites › suites géométriques        | Démontrer la limite de 1 + q + … + qⁿ (0 ⩽ q < 1)         | 5    | format Tle spé : Sₙ − qSₙ = 1 − qⁿ⁺¹ (case) ; Sₙ = (1 − qⁿ⁺¹)/(1 − q) (case) ; pourquoi qⁿ⁺¹ → 0 (choix) ; étapes à ranger (` ```ranger `)                                                                                                          |
| M6  | 217   | Suites récurrentes (notion)                    | Termes successifs : lire un programme Python              | 3    | fonction `u(n)` à boucle `for` ; « que renvoie `u(3)` ? » : uₙ₊₁ = 3uₙ − 2, uₙ₊₁ = uₙ² − 1, uₙ₊₁ = 0,5uₙ + 3 (case, entiers ou décimaux exacts)                                                                                                     |
| M7  | 217   | Suites récurrentes (notion)                    | Programmer les termes successifs en Python                | 4    | ` ```python-a-ecrire ` : `u(n)` renvoie uₙ ; `termes(n)` renvoie [u₀, …, uₙ]                                                                                                                                                                        |
| M8  | 218   | Limites de suites (notion, comme 96b59ee9)     | Valeurs approchées de √2, ln 2 et π en Python             | 5    | Héron pour √2 (uₙ₊₁ = (uₙ + 2/uₙ)/2) ; ln 2 = 1 − 1/2 + 1/3 − … ; π = 4(1 − 1/3 + 1/5 − …) (Leibniz) ; chacune à écrire. Sans factorielle (S6)                                                                                                      |
| M9  | 332   | Limites de suites › comparaison et encadrement | Passage à la limite dans une inégalité                    | 2    | uₙ ⩽ 3 et uₙ → ℓ : ℓ ⩽ 3 (choix) ; piège uₙ < 3 ⇒ ℓ ⩽ 3 seulement (uₙ = 3 − 1/(n + 1)) ; 2 ⩽ uₙ ⩽ 5 ⇒ 2 ⩽ ℓ ⩽ 5 ; contexte (température toujours ⩾ 18 °C)                                                                                           |

Chaque modèle : erreurs prévues (trois par case), un coup de pouce par variation, `testSpecs` justes et fausses.
Rangement : M3 sur la sous-notion « limite » (vide aujourd'hui), le point 208 étant sur la notion ; M6, M7 sur la
notion « Suites récurrentes » (point 217 sur la notion) ; M8 sur la notion « Limites de suites ».

**Question d'accès** : modèles neufs au seul niveau T_COMP, publiés après relecture ; les classes de Tle compl. les
voient. Personne ne gagne d'accès à une donnée ; personne ne perd rien.

**Questions à David** :

- L1 Découpage : lot 1 « suites » (9 modèles ci-dessus), puis lot 2 « limites de fonctions ». [oui]
- L2 Point 217 : deux modèles (lire, puis écrire), comme la Tle spé. [oui]
- L3 Point 218, π : somme de Leibniz (déterministe, se vérifie) plutôt que Monte-Carlo (hasard). [Leibniz]
- L4 M3 : variation a > 1 (la suite part vers +∞ ou −∞), dans la borne a ⩾ 0. [oui]

**Décisions (David, 2026-12-11)** : « je valide », les quatre recommandations.

Écrit : `docs/wip/questions/lot-tcomp-1-suites.py` → `scripts/questions/tcomp-1-suites/` (9 fichiers, champ
`rangement`). Simulation `create-questions` toute verte (70 specs), `sonde-courbes` 0 problème (escalier de M4).
Pièges vus : les messages des erreurs prévues sont réécrits avec des espaces (`$q > 1$`), à écrire ainsi dans les
specs ; la réponse d'un ` ```ranger ` à 5 étapes dans l'ordre est `4 0 1 2 3` (mélange tiré par le générateur).
Essai en base locale (copie des fichiers, ids locaux hors du dossier du lot) : 9 brouillons créés ; aperçu admin
vu à l'écran (`pnpm voir --chrome`) pour M4 (escalier, cases u₁ u₂ u₃), M5 (étapes à ranger), M6, M8 : 0 erreur de console.

PR des fichiers mergée (#3859). Brouillons créés en prod par David le 2026-12-11 : 22d00398 (M1), 9105f61f (M2),
ba3ddc52 (M3), 37192c60 (M4), bb6dedba (M5), bd1cb5fb (M6), 3fc4d098 (M7), 4c1a5c19 (M8), f8b8ca36 (M9), relus en
base (draft, T_COMP, sans nœud). Migration générée `20261211122917_questions_tcomp_1_suites_rangement_tags.sql` et sa
fixture : aucun refus ; `migrations-rangement-tags` vert (414), **rouge sans la migration** (4 tests du lot) ;
`security-auditor` : aucun finding bloquant. Question d'accès : celle de la phase 0 (aucun accès gagné ni perdu). `security-auditor` : aucun finding bloquant (même gabarit que
tcomp_1, additive, gardes tout ou rien, rollback écrit ; 7 brouillons sans nœud ni tag mesurés en prod).

Mergé (#3862), `db:migrate` joué le 2026-12-11 (seule migration en attente), relu en prod : les 9 brouillons sur leur
nœud, chacun avec son point. Relecture : `/dev/modeles?noeud=T_COMP~bfe69202-e5bb-4f9b-9f5e-6ce92f176542&statut=draft`
(branche « Suites » de Tle compl., brouillons : exactement les 9 du lot).
Relecture validée par David le 2026-12-11 (« je valide la relecture »), aucun verdict en base ; `publier-lot.ts` en
simulation : 9 brouillons passent le contrôle.
Publié par David le 2026-12-11 (`publier-lot.ts --publier`) : 9/9 `published`, relu en base ; 130 / 179 points couverts.

## 10. Lot 2 « limites de fonctions » : phase 0 (2026-12-11)

Relevé prod (lecture seule) : les points 221, 334-338 (sous-notion « Limites de fonctions › limites usuelles ») et
378 (notion « Limites de fonctions ») n'ont **aucun modèle**. La sous-notion « limites usuelles » n'a qu'un modèle,
6d611634 (k xⁿ, k/xⁿ, k√x : Tle spé, déjà tagué TCOMP-333 ; un seul point TCOMP par modèle, donc pas retaguable).
Les modèles de limites avec ln ou exp de la Tle spé sont rangés ailleurs (« Logarithmes › courbe »,
« croissances comparées ») : la règle du nœud interdit de les taguer. a6b6db45 garde TSPE-441 (Q8).
Bornes : `tcomp.md` (limites de référence, opérations admises, composition et comparaison « en contexte »,
**pas de croissances comparées** ; ltc-1 : données par l'énoncé si besoin).

| #   | Point | Sous-notion (nœud)                      | Modèle                                             | Niv. | Variations (forme de réponse)                                                                                                                                                                                                         |
| --- | ----- | --------------------------------------- | -------------------------------------------------- | ---- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| N1  | 221   | Limites de fonctions › limites usuelles | Cours : limites de la fonction carré               | 1    | lim x² en +∞ / en −∞ (case) ; lire sur la courbe (` ```courbe `, choix +∞ / −∞ / 0) ; a + b x² (b ≠ 0, signe de b) en ±∞ (case)                                                                                                       |
| N2  | 334   | idem                                    | Cours : limites de la fonction cube                | 1    | lim x³ en +∞ / −∞ (case) ; piège « en −∞ » (−∞, pas +∞) ; courbe ; a + b x³ en ±∞ (case)                                                                                                                                              |
| N3  | 335   | idem                                    | Cours : limite de la fonction racine carrée        | 1    | lim √x en +∞ (case) ; « en −∞ ? » → non définie (choix) ; a + b√x en +∞ (case)                                                                                                                                                        |
| N4  | 336   | idem                                    | Cours : limites de la fonction inverse             | 1    | 1/x en +∞, −∞ (0) ; en 0 à droite (+∞), à gauche (−∞) (case) ; courbe et asymptotes (choix) ; a + b/x en ±∞ et en 0⁺ / 0⁻ (case)                                                                                                      |
| N5  | 337   | idem                                    | Cours : limites de la fonction exponentielle       | 1    | eˣ en +∞ (+∞), en −∞ (0) (case) ; courbe (choix) ; a + b eˣ en ±∞ (case) ; e^{−x} en +∞ (0) : composition f(ax + b) du programme                                                                                                      |
| N6  | 338   | idem                                    | Cours : limites de la fonction logarithme          | 1    | ln x en +∞ (+∞), en 0 à droite (−∞) (case) ; « en −∞ ? » → non définie (choix) ; courbe (choix) ; a + b ln x en +∞ (case). Distinct de a6b6db45 (b + a ln x en 0 seulement)                                                           |
| N7  | 378   | Limites de fonctions (notion)           | Limites en contexte : le comportement à long terme | 3    | température T(t) = 20 + 60 e^{−0,1t} → 20 °C ; coût moyen C(x)/x = a + b/x → a ; concentration C(t) = c(1 − e^{−kt}) → c ; population P(t) = 1000 − 800 e^{−0,05t} ; une case pour la limite, une phrase à choisir pour l'interpréter |

Chaque modèle : erreurs prévues (trois par case : signe de b oublié, limite de la fonction voisine, 0 à la place de
±∞…), un coup de pouce par variation (« quelle est la limite de x³ en −∞ ? »), `testSpecs` justes et fausses.
Rangement : N1-N6 sur « limites usuelles », N7 sur la notion « Limites de fonctions ».

**Question d'accès** : modèles neufs au seul niveau T_COMP, publiés après relecture ; les classes de Tle compl. les
voient. Personne ne gagne d'accès à une donnée ; personne ne perd rien.

**Questions à David** :

- L5 Découpage : un modèle par fonction de référence (6) + un modèle « en contexte » pour 378, soit 7 modèles. [oui]
- L6 Dans les modèles de cours, aller jusqu'à « a + b·f(x) » (opérations admises, un seul pas) mais pas plus loin
  (pas de somme de deux fonctions de référence, pas de produit). [oui : la combinaison relève de 230, déjà couvert]
- L7 « Racine carrée en −∞ » et « ln en −∞ » : variation-piège « la question n'a pas de sens » (QCM). [oui]
- L8 N7 : les quatre contextes ci-dessus, sans croissance comparée (tous de la forme a + b e^{−kt} ou a + b/x). [oui]

**Décisions (David, 2026-12-11)** : « je valide », les quatre recommandations L5-L8.

Écrit : `docs/wip/questions/lot-tcomp-2-limites.py` → `scripts/questions/tcomp-2-limites/` (7 fichiers, champ
`rangement`). Simulation `create-questions` toute verte (73 specs), `sonde-courbes` 0 problème. Pièges vus : messages
d'erreurs prévues réécrits avec espaces (`$x = 1$`, `$0 < x < 1$`, `$\dfrac{ 2 }{x}$`) ; `\textcolor` d'un
`\text{…}` à mettre entre `$` ; `e^{-1x}` non nettoyé dans l'énoncé (k ⩾ 2) ; `lim −5eˣ` sans parenthèses → phrase
« tend aussi vers 0 ». Essai en base locale (copie des fichiers hors du dossier du lot) : 7 brouillons créés ; aperçu
admin vu à l'écran (`pnpm voir --chrome`) pour N2, N4 (hyperbole et choix des asymptotes, 1/x en 0⁻), N6, N7
(décimaux `0,2` bien rendus) : 0 erreur de console (hors une coupure réseau passagère). Doublon « (avec x < 0) »
derrière la case retiré de N4 et N6.

PR des fichiers mergée (#3864). Brouillons créés en prod par David le 2026-12-11 : ca158850 (N1), 24b93988 (N2),
039c778c (N3), 07dc200e (N4), 76e1ecb5 (N5), e49adb14 (N6), c7aa6bcf (N7), relus en base (draft, T_COMP, sans
nœud ni point). Migration générée `20261211131124_questions_tcomp_2_limites_rangement_tags.sql` et sa fixture : aucun
refus ; `migrations-rangement-tags` vert (419), **rouge sans la migration** (5 tests du lot). Question d'accès :
celle de la phase 0 (aucun accès gagné ni perdu). `security-auditor` : aucun finding.

Mergé (#3866). `db:migrate` : les trois migrations en attente (dont celle-ci) avaient déjà été jouées par une autre
session ; `migration list --linked` vide le 2026-12-11. Relu en prod : les 7 brouillons sur leur nœud (6 sur « limites
usuelles », c7aa6bcf sur « Limites de fonctions »), un point chacun. Relecture :
`/dev/modeles?noeud=T_COMP~e6e7e3e3-bf3c-482c-8e47-275a639b9bfe&statut=draft` (notion « Limites de fonctions » de
Tle compl., brouillons : exactement les 7 du lot).
Relecture validée par David le 2026-12-11 (« je valide la relecture »), aucun verdict en base ; `publier-lot.ts` en
simulation : 7 brouillons passent le contrôle.
Publié par David le 2026-12-11 (`publier-lot.ts --publier`) : 7/7 `published`, relu en base ; **137 / 179 points**
couverts.

## 11. Lot 3 « ln et dérivées » : phase 0 (2026-12-11)

Relevé prod (lecture seule) : **42 points** T_COMP sans modèle publié. Le thème « fonctions » en compte 12, coupé en
deux lots : **lot 3 « ln et dérivées »** (228, 342, 343 ; démonstrations 242, 347, 240, 346), puis **lot 4
« fonctions : réciproque, allure, balayage »** (223, 340, 232, 234, 243). Aucun modèle de démonstration existant
(tous niveaux) pour ln(ab), ln(1/a), (ln u)′, (eᵘ)′ : 2d8d1efd (ln′ = 1/x, déjà TCOMP-241) sert de gabarit.
Bornes : `tcomp.json` (228 (eᵘ)′ = u′eᵘ ; 342 (ln u)′ = u′/u, u > 0, pas de ln |u| ; 343 (u²)′ = 2uu′, pas de
uⁿ pour n ⩾ 3 ; compositions limitées à f(ax + b), eᵘ, ln u, u² ; démonstrations sans borne propre).
50feeefd reste tel quel (F1) : ses variations inspirent les trois modèles, réparties chacune sous sa formule.

| #   | Point | Sous-notion (nœud)                   | Modèle                               | Niv. | Variations (forme de réponse)                                                                                                                                                                                                                                                      |
| --- | ----- | ------------------------------------ | ------------------------------------ | ---- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| D1  | 228   | Dérivation › fonctions composées     | Dériver x ↦ e^{u(x)}                 | 2    | e^{ax+b} (rappel) ; e^{ax²+b} ; e^{ax²+bx+c} ; e^{a/x} sur ]0 ; +∞[ ; f(t) = 5e^{−0,2t²} et signe de f′(t) (choix : f croissante sur ]−∞ ; 0], décroissante après). Case MathLive ; erreurs prévues : eᵘ seul, exposant dérivé, u′ seul                                            |
| D2  | 342   | idem                                 | Dériver x ↦ ln u(x)                  | 2    | ln(ax + b) sur ]−b/a ; +∞[ ; ln(x² + c) ; ln(x² + bx + c) à Δ < 0 ; ln(eˣ + 1) ; « sur quel intervalle ln(ax + b) est-elle définie ? » (choix). Erreurs : 1/u, 1/u′, ln(u′). Toujours u > 0 dit dans l'énoncé                                                                      |
| D3  | 343   | idem                                 | Dériver x ↦ u(x)²                    | 2    | (ax + b)² ; (x² + b)² ; (eˣ + a)² → 2eˣ(eˣ + a) ; (ln x + a)² → 2(ln x + a)/x. Erreurs : 2u (u′ oublié), u′², 2u′. Réponse acceptée développée ou factorisée                                                                                                                       |
| D4  | 347   | idem                                 | Démontrer la dérivée de x ↦ e^{u(x)} | 5    | format 2d8d1efd : taux d'accroissement écrit eᵘ⁽ˣ⁾ · (eᵏ − 1)/k · (u(x+h) − u(x))/h avec k = u(x+h) − u(x) (choix) ; lim (eᵏ − 1)/k = exp′(0) = ? (case : 1) ; limite du dernier facteur (case : u′(x)) ; étapes à ranger. « On admet que k ≠ 0 pour h petit » écrit dans l'énoncé |
| D5  | 242   | idem                                 | Démontrer la dérivée de x ↦ ln u(x)  | 4    | même chemin que 2d8d1efd : f = ln u, e^{f(x)} = u(x) (case) ; dérivée de e^{f} (choix : f′e^{f}…) ; f′(x) · u(x) = u′(x) ; f′ = u′/u (case) ; étapes à ranger. Dérivabilité de f admise                                                                                            |
| D6  | 240   | Logarithmes › propriétés algébriques | Démontrer ln(ab) = ln a + ln b       | 3    | e^{ln a + ln b} = e^{ln a} × e^{ln b} = ? (case : ab) ; propriété de exp utilisée (choix : e^{x+y} = eˣe^{y}…) ; conclure (choix : exp strictement croissante, donc deux réels de même exponentielle sont égaux) ; étapes à ranger                                                 |
| D7  | 346   | idem                                 | Démontrer ln(1/a) = −ln a            | 3    | ln(1/a) + ln a = ln( ? ) (case : 1) ; ln 1 = ? (case : 0) ; conclure (choix) ; étapes à ranger. S'appuie sur ln(ab) = ln a + ln b                                                                                                                                                  |

Chaque modèle : erreurs prévues (trois par case), un coup de pouce par variation, `testSpecs` justes et fausses ;
démonstrations au format de la Tle spé (cases, choix, ` ```ranger `). Rangement : D1-D5 sur « fonctions composées »,
D6-D7 sur « propriétés algébriques » (les points y sont).

**Question d'accès** : modèles neufs au seul niveau T_COMP, publiés après relecture ; les classes de Tle compl. les
voient. Personne ne gagne d'accès à une donnée ; personne ne perd rien.

**Questions à David** :

- L9 Découpage : lot 3 (7 modèles ci-dessus), puis lot 4 « réciproque, allure, inéquation f(x) ⩽ k, balayage ». [oui]
- L10 D4 (eᵘ)′ : la formule générale (v∘u)′ n'est pas au programme de Tle compl. Démonstration par le taux
  d'accroissement (eᵏ − 1)/k → 1, « k ≠ 0 » admis. [oui ; l'autre voie serait d'admettre la formule, il n'y aurait
  alors rien à démontrer]
- L11 D1 et D2 : une variation de lecture (signe de f′, ensemble de définition) en plus des dérivées pures, pour ne
  pas refaire 50feeefd. [oui]
- L12 D3 : u² seulement, jamais uⁿ (n ⩾ 3), même pour (eˣ)² = e^{2x}, que le corrigé signale comme second chemin. [oui]

**Décisions (David, 2026-12-11)** : « je valide », les quatre recommandations L9-L12.

Écrit : `docs/wip/questions/lot-tcomp-3-ln-derivees.py` → `scripts/questions/tcomp-3-ln-derivees/` (7 fichiers, champ
`rangement`). Simulation `create-questions` toute verte (71 specs) ; 621 formules des aperçus passées à
`validateLatex` + accolades : 0 problème. D1-D3 en `options.constraints.form: off` (dérivée juste sous toute forme,
développée comprise : sans cela `bad_form`). Écart à la phase 0 : dans D5, « e^{f(x)} = u(x) » et « f′ = u′/u » en
**choix** plutôt qu'en case (une réponse « u(x) » saisie se lit mal), comme D4 pour u′(x). Pièges vus : un message
d'erreur prévue réécrit `u'(x)` en `u'\left( x \right)` et `e^{0}=1` en `\exponentialE^0 = 1` → messages écrits
avec `u'`, `\mathrm{e}` ; specs sans la variable `x` (`x|x`) ; réponse du ` ```ranger ` lue par
`generateInstanceWithFixedVariables` (`3 0 1 2` à 4 étapes, `4 0 1 2 3` à 5). Essai en base locale (copie hors du
dossier du lot) : 7 brouillons créés ; aperçu admin vu à l'écran (`pnpm voir --chrome`) pour D1, D2, D4 (étapes à
ranger, deux tirages), D7 (choix) : 0 erreur de console.

PR des fichiers mergée (#3877). Brouillons créés en prod par David le 2026-12-11 : fda3dc0b (D1), ae42147e (D2),
9eec2c3e (D3), cb67bd64 (D4), 9b1aab7c (D5), 8d478fb8 (D6), 2fdb4844 (D7), relus en base (draft, sans nœud ni point).
Migration générée `20261211163628_questions_tcomp_3_ln_derivees_rangement_tags.sql` et sa fixture : aucun refus ;
`migrations-rangement-tags` vert (429), **rouge sans la migration** (5 tests du lot). Question d'accès : celle de la
phase 0 (aucun accès gagné ni perdu). `security-auditor` : aucun finding.

Mergé (#3878), `db:migrate` joué le 2026-12-11 (seule migration en attente), relu en prod : les 7 brouillons sur leur
nœud (5 sur « fonctions composées », 2 sur « propriétés algébriques »), un point chacun. Relecture :
`/dev/modeles?noeud=T_COMP~b138aafc-ad8a-4c13-8865-46fa2684e888&statut=draft` (branche « Fonctions » de Tle compl.,
brouillons : exactement les 7 du lot).
Relecture validée par David le 2026-12-11 (« je valide la relecture »), aucun verdict en base ; `publier-lot.ts` en
simulation : 7 brouillons passent le contrôle ; `garde-niveaux-tags` : aucun niveau manquant.
Publié par David le 2026-12-11 (`publier-lot.ts --publier`) : 7/7 `published`, relu en base ; **144 / 179 points**
couverts.

## 12. Lot 4 « réciproque, allure, inéquation f(x) ⩽ k, balayage » : phase 0 (2026-12-11)

Relevé prod (lecture seule) : 223, 340 (sous-notion « Continuité › fonction réciproque »), 232 (notion
« Généralités sur les fonctions »), 234 (« Généralités › variations »), 243 (« Continuité › encadrement d'une
solution ») n'ont **aucun modèle**. La sous-notion « fonction réciproque » est vide, tous niveaux confondus.
Candidats écartés (déjà vus, `verif-fonctions.md`) : d5252b76 (balayage lu dans un tableau = 235, pas la méthode) ;
66cd841d, 3263f8f6 (balayage Python, autre nœud : tag interdit) ; 852e04db, 9e35f8ba, 4f887f53 (lire, comparer :
pas « résoudre f(x) ⩽ k ») ; 2de d86c9577, 2a249385, 5eec6d7d (sans exp ni ln ; F5 : modèle neuf).
Bornes : `tcomp.json` (223, 340 : pas de théorie, couples carré/racine et exp/ln, **toute** fonction admise par
ltc-8 ; 232 : les six fonctions seulement ; 234 : à partir du tableau ; 243 : Python ou langage naturel).
Outils (classe B, aucun neuf) : ` ```courbe ` à plusieurs courbes colorées et `sur [a ; b]` (comme 9ad36217),
`tracer: courbe … avec N points` (outil 60), ` ```variation `, case `answerKind: intervalles` avec `\cup`
(comme 1spe-analyse-a/03), ` ```python-a-ecrire ` (comme a48f550e).

| #   | Point | Sous-notion (nœud)                      | Modèle                                                 | Niv. | Variations (forme de réponse)                                                                                                                                                                                                                                                                                                                                                              |
| --- | ----- | --------------------------------------- | ------------------------------------------------------ | ---- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| R1  | 223   | Continuité › fonction réciproque        | Cours : la fonction réciproque                         | 2    | f(x) = x² sur [0 ; +∞[, g sa réciproque : g(b²) = ? (case : b) ; réciproque de exp : g(e^{a}) = ? (case : a) puis « g est la fonction… » (choix : ln, 1/exp, −exp, √) ; réciproque de x ↦ x² sur [0 ; +∞[ (choix : √x, 1/x², −x², x/2) ; f(x) = 2x + 3 (ou x³) : g(f(a)) lu en résolvant f(x) = y (case) ; « x ↦ x² sur ℝ a-t-elle une réciproque ? » (choix : non, f(−2) = f(2))          |
| R2  | 340   | idem                                    | Courbe de la réciproque : symétrie par rapport à y = x | 2    | courbe de f (√x, eˣ, x³ sur [0 ; 2], 2x + 1) et trois autres courbes colorées + y = x en pointillés : « laquelle est celle de la réciproque ? » (choix par couleur) ; A(a ; b) sur C_f → point de C_g (choix : (b ; a), (−a ; b)…) ; transformation (choix) ; **tracer** la courbe de la réciproque de x ↦ x² sur [0 ; 3] point par point (`tracer: … avec 4 points`)                      |
| R3  | 232   | Généralités sur les fonctions (notion)  | Problème : utiliser l'allure des courbes de référence  | 3    | courbe dessinée à chaque fois. eˣ = k : nombre de solutions selon le signe de k (case : 0 ou 1) ; ln x = k (case : 1) ; x² = k et x³ = k (case : 2 / 1 / 0) ; sur ]0 ; 1[, ranger x, x², x³ (choix) ; aire d'un carré x² < 9 pour x ⩾ 0 (intervalle) ; 1/x < k sur ]0 ; +∞[ (intervalle)                                                                                                   |
| R4  | 234   | Généralités › variations                | Résoudre f(x) ⩽ k avec le tableau de variation         | 3    | tableau donné (croissante puis décroissante, ou l'inverse), avec f(α) = k et f(β) = k dans l'énoncé : f(x) ⩽ k → [a ; α] ∪ [β ; b] ; f(x) ⩾ k → [α ; β] ; f(x) < k (bornes ouvertes) ; k sous le minimum → ∅ (choix) ou tout l'intervalle ; fonction monotone (eˣ, ln en contexte) → un seul intervalle. Case `intervalles` ; erreurs : sens inversé, crochet fermé/ouvert, morceau oublié |
| R5  | 243   | Continuité › encadrement d'une solution | Programmer la méthode de balayage en Python            | 4    | ` ```python-a-ecrire ` (format a48f550e) : `balayage(a, pas)` pour f croissante, f(a) < 0, renvoie `[x, x + pas]` où f change de signe ; f(x) = x³ + x − c, puis eˣ − c (`from math import exp`) ; une variation « à trous » : quelle condition dans `while` ? (choix : `f(x + pas) < 0`, `f(x) > 0`…) ; une variation « que renvoie `balayage(1, 0.1)` ? » (case : encadrement)           |

Chaque modèle : erreurs prévues (trois par case), un coup de pouce par variation, `testSpecs` justes et fausses.
Rangement : R1, R2 sur « fonction réciproque » ; R3 sur la notion « Généralités sur les fonctions » ; R4 sur
« variations » ; R5 sur « encadrement d'une solution » (les points y sont).

**Question d'accès** : modèles neufs au seul niveau T_COMP, publiés après relecture ; les classes de Tle compl. les
voient. Personne ne gagne d'accès à une donnée ; personne ne perd rien.

**Questions à David** :

- L13 Découpage : un modèle par point, 5 modèles. [oui]
- L14 R1, R2 : surtout les deux couples du BO (carré/racine, exp/ln), plus une variation avec une autre fonction
  (2x + 3, x³ sur [0 ; 2]) puisque ltc-8 admet toute fonction ; jamais la notation ∛ (F7). [oui]
- L15 R2 : une variation « tracer point par point » (outil 60) en plus des choix de courbes. [oui]
- L16 R3 : problèmes courts lus sur l'allure (nombre de solutions, comparer x, x², x³, résoudre), pas de
  problème long en contexte (378 et 233 sont déjà couverts). [oui]
- L17 R5 : balayage pour une fonction **croissante** seulement (f(a) < 0), comme le BO l'illustre ; pas de cas
  décroissant. [oui]

**Décisions (David, 2026-12-11)** : « je valide », les cinq recommandations L13-L17.

Écrit : `docs/wip/questions/lot-tcomp-4-fonctions.py` → `scripts/questions/tcomp-4-fonctions/` (5 fichiers, champ
`rangement`). Simulation `create-questions` toute verte (67 specs), `sonde-courbes` 0 problème, 468 formules
distinctes des aperçus passées à `validateLatex` + accolades : 0 problème (hors `\unit`, macro maison). Pièges vus :
`answerKind: intervalles` dans `shared` rend illisibles les cases « nombre de solutions » → posé case par case (R3) ;
nom de courbe `nom=y=e^x` refusé (seulement `C_…`) ; borne décimale `sur [0 ; 2,2]` refusée dans une ligne de
fonction ; variation `python-a-ecrire` sans spec « correct » refusée → spec « compté juste d'office » (réponse vide) ;
messages réécrits (`f(x)` → `f\left( x \right)`, `e^{a}` → `\exponentialE^a` : `\mathrm{e}` ou phrase sans formule).
R2 : les trois courbes candidates sont rouges, noms `C_1`-`C_3` tournés par `k` (une couleur fixe donnerait la
réponse). Essai en base locale (copie hors du dossier du lot) : 5 brouillons créés, plus 7 copies à une variation pour
voir chaque dessin ; aperçu admin vu à l'écran (`pnpm voir --chrome`) : R2 (choix des trois courbes, droites
réciproques, courbe à tracer), R3 (eˣ = k, carré et cube), R4 (tableau de variation, choix ∅), R5 (Python à écrire,
sortie du balayage) : 0 erreur de console.

PR des fichiers mergée (#3879). Brouillons créés en prod par David le 2026-12-11 : b52763c5 (R1), 0e517a6b (R2),
04f3fc54 (R3), 7defafb9 (R4), 575ce0cf (R5), relus en base (draft, T_COMP, sans nœud ni point). Migration générée
`20261211223749_questions_tcomp_4_fonctions_rangement_tags.sql` et sa fixture : aucun refus ;
`migrations-rangement-tags` vert (434), **rouge sans la migration** (4 tests du lot). Question d'accès : celle de la
phase 0 (aucun accès gagné ni perdu).

`security-auditor` : aucun finding.

Mergé (#3880), `db:migrate` joué le 2026-12-11 (seule migration en attente), relu en prod : les 5 brouillons sur leur
nœud (2 sur « fonction réciproque », 1 sur « Généralités sur les fonctions », 1 sur « variations », 1 sur
« encadrement d'une solution »), un point chacun. Relecture :
`/dev/modeles?noeud=T_COMP~b138aafc-ad8a-4c13-8865-46fa2684e888&statut=draft` (branche « Fonctions »).

Relecture validée par David le 2026-12-12 (« je valide la relecture », aucun verdict « À revoir » en base).
`publier-lot.ts` simulé puis lancé par David : 5/5 publiés, relu en base. T_COMP : **149 / 179 points** couverts.

## 13. Lot 5 « intégration et notion de solution » : phase 0 (2026-12-12)

Recompte prod (lecture seule) : **30 points** sans modèle publié, en cinq groupes : intégration (245, 268, 269, 273,
278), Bernoulli et loi géométrique (287, 360, 293, 364, 366, 294, 300), démonstrations (304, 369, 305, 306, 307,
329), lois à densité (308-312, 371, 374, 375), statistique (201, 202, 331, 327). Lot 5 = intégration, suivant l'ordre
du § 5.

Candidats relus sur les nœuds des cinq points, tous écartés : chacun porte déjà un point T_COMP (un seul par
programme) : efb12f4b (250), 76843d15 (277), b9d542d5 (275), 7a0b795c (355), b52c53d8 (276), 6ed907d7 (266),
affbbde3 (274), a32e6d38 (271), 4cf87b77 (284). Ou bien il sort du programme : 90ddb100 (I2 : modèle neuf), 1093da29
(cos, sin), dc5ae580. Points voisins à ne pas refaire : 250 (vérifier une solution), 253 (résoudre y' = ay, donc
trouver C), 266 (aire de figures simples), 275 (estimer μ sur la courbe), 276 (l'élève cherche F), 277 (calculer μ),
355 (encadrer μ pour f monotone).

Bornes : `tcomp.json`. Pour 245 : sur des exemples, existence et unicité vues, pas démontrées ; premier ordre (ltc-6).
Pour 268 : graphique et numérique. Pour 269 : m ⩽ f ⩽ M ⇒ m ⩽ μ ⩽ M. Pour 273 et 278 : primitives du programme
(lecture déduite), et 278 sur f continue positive, en u.a.
Outils (classe B, aucun neuf) : ` ```courbe ` avec `aire:` et plusieurs courbes `C_…`, case choix, case nombre exacte
(`\exponentialE`, `\ln`).

| #   | Point | Sous-notion (nœud) | Modèle                                         | Niv. | Variations (forme de réponse)                                                                                                                                                                                                                                                                                                                                                                 |
| --- | ----- | ------------------ | ---------------------------------------------- | ---- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| I1  | 245   | notion de solution | Cours : qu'est-ce qu'une solution de y' = ay ? | 2    | « une solution de y' = 2y est… » (choix : une fonction, un nombre, une équation) ; f(x) = Ce^{ax} : combien de solutions ? (choix : une infinité, une, aucune) ; combien vérifient f(0) = k ? (choix : une seule…) ; famille de courbes `C_1`-`C_3` de solutions : laquelle vérifie f(0) = k ? (choix, noms tournés) ; y' = 0 : les solutions sont les constantes, f(1) = 4 → f(5) = ? (case) |
| I2  | 268   | Valeur moyenne     | Cours : la valeur moyenne d'une fonction       | 2    | formule (choix : 1/(b − a)∫, ∫/(a + b), (f(a) + f(b))/2, ∫ seul) ; rectangle de même aire sur la courbe (`aire:`) : ∫ donnée, hauteur μ (case) ; approche numérique : f lue en 5 abscisses régulières, leur moyenne approche μ (case, arrondi) ; « μ = (f(a) + f(b))/2 ? » pour eˣ (choix : non en général)                                                                                   |
| I3  | 269   | Valeur moyenne     | Cours : μ est entre le minimum et le maximum   | 2    | 1 ⩽ f ⩽ 3 sur [a ; b] : quelle valeur peut être μ ? (choix : 2 ; 0,5, 3,5, 4) ; courbe donnée, min et max lisibles : « μ peut-elle valoir v ? » (choix oui/non) ; f ⩾ 0 ⇒ μ ⩾ 0 (choix) ; μ = 2 : « f ⩽ 2 partout ? » (choix : non, on ne peut pas le dire)                                                                                                                                   |
| I4  | 273   | par une primitive  | ∫ = F(b) − F(a) avec une primitive donnée      | 2    | formule (choix : F(b) − F(a), F(a) − F(b), f(b) − f(a), F′(b) − F′(a)) ; valeurs F(a), F(b) données → ∫ (case) ; « on admet que F(x) = (−x − 1)e^{−x} est une primitive de xe^{−x} » : ∫₀¹ = 1 − 2/e (case exacte) ; F(x) = x ln x − x primitive de ln : ∫₁^e ln x dx = 1 (case) ; F + 5 au lieu de F : même résultat ? (choix)                                                               |
| I5  | 278   | aire algébrique    | Calculer l'aire sous une courbe                | 3    | f positive dessinée avec `aire:` ; primitives du programme : polynôme (3x² + 1, x² + x), eˣ sur [0 ; 1] (e − 1, exacte), 1/x sur [1 ; e^k] (k), 2x + 1 ; une variation en cm² (unités du repère données : 1 u.a. = 2 cm × 1,5 cm) ; réponse en u.a., erreurs : F(a) − F(b), f(b) − f(a), unité oubliée                                                                                        |

Chaque modèle : erreurs prévues (trois par case), un coup de pouce par variation, `testSpecs` justes et fausses.
Rangement : chaque modèle sur le nœud de son point (colonne 3).

**Question d'accès** : modèles neufs au seul niveau T_COMP, publiés après relecture ; les classes de Tle compl. les
voient. Personne ne gagne d'accès à une donnée ; personne ne perd rien.

**Questions à David** :

- L18 Découpage : un modèle par point, 5 modèles. [oui]
- L19 I1 (245) reste sur la **notion** : une fonction, une infinité de solutions, une seule pour une condition
  initiale. Il ne fait ni chercher C (c'est 253) ni vérifier une solution (c'est 250). [oui]
- L20 I4 (273) : la primitive est **donnée** par l'énoncé (« on admet que… »), même hors des formes du programme
  (xe^{−x}, x ln x − x), comme pour ltc-1 et ltc-3. Trouver F, c'est 276. [oui]
- L21 I2 (268) : « approche numérique » lue comme la moyenne de valeurs prises à pas régulier. [oui]
- L22 I5 (278) : réponse exacte (e − 1, ln) comptée juste, valeur approchée refusée. Une variation en cm². [oui]

**Décisions (David, 2026-12-12)** : « oui », les cinq recommandations L18-L22.

Écrit : `docs/wip/questions/lot-tcomp-5-integration.py` → `scripts/questions/tcomp-5-integration/` (5 fichiers,
champ `rangement`). Simulation `create-questions` toute verte (70 specs), `sonde-courbes` 0 problème, 386 formules
distinctes des aperçus passées à `validateLatex` + accolades : 0 problème. Pièges vus : messages réécrits encore
(`F(0)` → `F\left( 0 \right)`, `f'=0` → `f' = 0`, `3x^2+1` → `3 x^2 + 1`, `3 \times 2` → `3\times2`) ; une liste de
valeurs s'écrit `-1|1` (pas `1;-1`) ; borne décimale d'une ligne de fonction évitée (`sur ]0 ; a+1]`) ; e¹ écrit `e`
(`{{if:b==1|e|e^{ {{b}} }}}`, sinon `e-1` est jugé `bad_form`) ; deux erreurs prévues de même valeur sur un tirage
(c = 2 en I2, p = −d en I4, u = v ou v = 1 en I5) évitées par les plages. Essai en base locale (copie hors du dossier
du lot) : 5 brouillons, plus 8 copies à une variation pour voir chaque dessin ; aperçu admin vu à l'écran
(`pnpm voir --chrome`) : I1 (trois courbes de solutions, noms tournés), I2 (rectangle de même aire), I3 (cuvette,
min et max), I5 (3x² + 1, 1/x, x² en cm²), 0 erreur de console. Une capture prise trop tôt montre des formules vides
sous une courbe : refaite, elles s'affichent.

PR des fichiers mergée (#3882). Brouillons créés en prod par David le 2026-12-12 : 399689df (I1), c537dba8 (I2),
3e7d47c6 (I3), cbf68747 (I4), 2c643669 (I5), relus en base (draft, T_COMP, sans nœud ni point, niveaux 2-2-2-2-3).
Migration générée `20261212081152_questions_tcomp_5_integration_rangement_tags.sql` et sa fixture : aucun refus ;
`migrations-rangement-tags` vert (439), **rouge sans la migration** (4 tests du lot). Question d'accès : celle de la
phase 0 (aucun accès gagné ni perdu). `security-auditor` : aucun finding bloquant (logique SQL identique au lot 4).

Mergé (#3885). `db:migrate` joué le 2026-12-12 par la session `series-1spe-exponentielle` (sa migration et la nôtre
étaient en attente ensemble ; je n'ai rien lancé). Relu en prod : les 5 brouillons sur leur nœud, un point chacun.
Relecture : `/dev/modeles?noeud=T_COMP~e27a4755-c362-4e46-b5e1-3ee2581dabe3&statut=draft` (branche « Intégration » :
I2-I5) et `/dev/modeles?noeud=T_COMP~aa4502ec-8825-4779-aaad-9911829c204f&statut=draft` (branche « Équations
différentielles » : I1).

Relu par David (« je valide la relecture », 2026-12-12), aucun verdict « À revoir » en base. `publier-lot.ts` :
simulation 5/5, puis `--publier` lancé par David ; relu en base : 5 modèles `published`.

## 14. Lot 6 « Bernoulli et loi géométrique » : phase 0 (2026-12-12)

Recompte prod (lecture seule) : **25 points** sans modèle publié (154 / 179), en quatre groupes : Bernoulli et loi
géométrique (287, 360, 293, 364, 366, 294, 300), démonstrations (304, 369, 305, 306, 307, 329), lois à densité
(308-312, 371, 374, 375), statistique (201, 202, 331, 327). Lot 6 = Bernoulli et géométrique.

Candidats relus sur les nœuds des sept points (« schéma de Bernoulli », « loi géométrique », « absence de mémoire »,
« espérance »), tous écartés : chacun porte déjà un point T_COMP (un seul par programme) : ef34cc66 (286), 4ccf75c2
(358), 1043c29e (359), 77498f1b (295), bacd052e (292), 9fa1b0e9 (289), 4ff9d049 (367), ea8d7ae6 (368), 76b4061b
(365), 13e2d419 (298), 7d3632bb (301). Galton (a29488bc, 36248788) et ae383e7c : simulation, pas le point. Les 20
modèles de 1re spé du nœud « espérance » : loi donnée par un tableau (§ 2, ne correspondent pas à 300). 42bb2d66
(arbre de trois épreuves, pondérations à compléter) porte 303. Points voisins à ne pas refaire : 286 (épreuve de
Bernoulli), 295 et 368 (identifier la loi), 298 (calculer P(X = k)), 301 (utiliser l'absence de mémoire en
situation), 303 (probabilités sur l'arbre), 365 (E = 1/p seule).

Bornes : `tcomp.json`. 287 : n quelconque (lecture déduite). 293 : rang du premier succès, k ⩾ 1. 364 :
P(X = k) = (1 − p)ᵏ⁻¹ p. 294 : P_{X > m}(X > m + n) = P(X > n). 300 : espérances des seules lois uniforme, Bernoulli,
binomiale (np admise), géométrique (1/p admise).
Outils (classe B, aucun neuf) : ` ```probtree `, ` ```loi ` avec `X ~ G(p)` (parseur : tableau k = 1 à 10 puis « … »,
diagramme à vérifier au rendu), case choix, case nombre, case expression en k.

| #   | Point | Sous-notion (nœud)  | Modèle                                             | Niv. | Variations (forme de réponse)                                                                                                                                                                                                                                                                                                                              |
| --- | ----- | ------------------- | -------------------------------------------------- | ---- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| G1  | 287   | schéma de Bernoulli | Cours : qu'est-ce qu'un schéma de Bernoulli ?      | 1    | définition (choix : n épreuves de Bernoulli identiques et indépendantes ; distracteurs : « qui s'enchaînent », « de probabilités différentes », « une seule épreuve ») ; tirages avec / sans remise : schéma de Bernoulli ? (choix, avec la raison) ; p qui change d'un essai à l'autre (choix : non) ; n grand (50 lancers) : combien d'épreuves ? (case) |
| G2  | 360   | schéma de Bernoulli | L'arbre d'un schéma de Bernoulli                   | 2    | arbre n = 3 dessiné : combien de chemins ? (8) ; combien de chemins à exactement k succès ? (case, lu sur l'arbre) ; probabilité d'un chemin donné (S, S̄, S) = p²(1 − p) (case exacte) ; pourquoi les mêmes pondérations à chaque niveau ? (choix : épreuves identiques et indépendantes) ; sans dessin, n = 4 à 10 : nombre de chemins 2ⁿ (case)          |
| G3  | 293   | loi géométrique     | Cours : la loi géométrique, rang du premier succès | 1    | X compte… (choix : le rang du premier succès ; le nombre de succès, le nombre d'échecs) ; valeurs possibles (choix : {1 ; 2 ; 3 ; …}, {0 ; 1 ; 2 ; …}, {1 ; … ; n}) ; « X = 3 signifie… » (choix : échec, échec, succès) ; situation (lancer un dé jusqu'au 6) : « X = 1 » veut dire… (choix)                                                              |
| G4  | 364   | loi géométrique     | L'expression de P(X = k) pour une loi géométrique  | 2    | formule (choix : (1 − p)ᵏ⁻¹ p ; (1 − p)ᵏ p, pᵏ⁻¹(1 − p), coefficient binomial) ; p donné (0,2 ; 1/6…) : écrire P(X = k) en fonction de k (case expression) ; P(X = 1) = p (case) ; P(X = k + 1) / P(X = k) (case : 1 − p, suite géométrique de raison 1 − p)                                                                                               |
| G5  | 366   | loi géométrique     | Le diagramme en bâtons d'une loi géométrique       | 2    | ` ```loi ` `X ~ G(p)` dessiné : lire p (hauteur du premier bâton, case) ; allure (choix : bâtons qui décroissent, premier = p ; distracteurs : en cloche, constants) ; deux diagrammes G(p₁), G(p₂) : lequel a le plus grand p ? (choix) ; bâton le plus haut (choix : k = 1 toujours)                                                                     |
| G6  | 294   | absence de mémoire  | Cours : la loi géométrique est sans mémoire        | 2    | énoncé (choix : P_{X > m}(X > m + n) = P(X > n) ; distracteurs P(X > m + n), P(X > m), P(X = n)) ; phrase (choix : avoir échoué m fois ne change pas les chances pour la suite) ; « après 10 échecs, le succès devient plus probable » (choix : faux) ; P(X > n) donné → P_{X > m}(X > m + n) (case, même nombre)                                          |
| G7  | 300   | espérance           | Utiliser l'espérance d'une loi dans un problème    | 3    | jeu : X ~ B(n ; p), gain par succès g, mise m : gain moyen (case) puis favorable ? (choix) ; nombre moyen d'essais 1/p × coût d'un essai (case) ; dé à n faces, gain = le numéro : E = (n + 1)/2, mise équitable (case) ; deux stratégies (binomiale contre géométrique, ou deux p) : laquelle choisir en moyenne ? (choix)                                |

Chaque modèle : erreurs prévues (trois par case), un coup de pouce par variation, `testSpecs` justes et fausses.
Rangement : chaque modèle sur le nœud de son point (colonne 3).

**Question d'accès** : modèles neufs au seul niveau T_COMP, publiés après relecture ; les classes de Tle compl. les
voient. Personne ne gagne d'accès à une donnée ; personne ne perd rien.

**Questions à David** :

- L23 Découpage : un modèle par point, 7 modèles dans un seul lot. [oui]
- L24 G2 (360) ne fait **pas** compléter les pondérations (déjà fait par 42bb2d66, qui porte 303) : il compte les
  chemins, lit un chemin et le calcule. Arbre dessiné pour n ⩽ 3 seulement ; au-delà, 2ⁿ sans dessin. [oui]
- L25 G4 (364) : réponse « P(X = k) en fonction de k » dans une case d'expression (0,8ᵏ⁻¹ × 0,2 et ses formes
  égales comptées justes). Les valeurs numériques restent à 298. [oui]
- L26 G6 (294) : la variation « après 10 échecs, le succès devient plus probable » (l'erreur du joueur au casino),
  pour donner du sens à l'énoncé. [oui]
- L27 G7 (300) : E(B(n ; p)) = np et E(G(p)) = 1/p utilisées sans les redémontrer (admises au BO) ; une seule loi
  par variation sauf la comparaison de deux stratégies. [oui]

**Décisions (David, 2026-12-12)** : « je valide », les cinq recommandations L23-L27.

Écrit : `docs/wip/questions/lot-tcomp-6-bernoulli-geometrique.py` → `scripts/questions/tcomp-6-bernoulli-geometrique/`
(7 fichiers, champ `rangement`). Simulation `create-questions` toute verte (74 specs) ; 452 formules distinctes des
aperçus passées à `validateLatex` + accolades : 0 problème (hors `\unit{€}`, macro de l'appli). Pièges vus : `{{p}}`
d'une variable décimale s'affiche `0.2` dans un message (même `{{eval:p;d}}`) → message sans valeur décimale ; un
exposant `2^{ {{n}} }` est réécrit `2^6`, `$np$` → `$n p$`, `\dfrac{ {{n}} }{2}` → `\dfrac{6}{2}` dans les messages ;
`0,8^{k−1} × 0,2` jugé « forme non optimale » (ordre des facteurs) → `constraints.products: off` sur G4 ; `2ⁿ` et
`n²` égaux pour n = 4 → condition `n != 4`. Diagramme de G5 en ` ```barres ` (valeurs cachées, axe gradué), pas en
` ```loi ` (le tableau donnerait p). Essai en base locale (copie hors du dossier du lot) : 7 brouillons, plus 5 copies
à une variation ; aperçu admin vu à l'écran (`pnpm voir --chrome --ordi`) : arbre de G2 (virgules décimales), bâtons
de G5 (lecture de p, deux diagrammes), case d'expression de G4, choix de G3 et G7, 0 erreur de console. Corrigé
après l'écran : la bonne réponse de G3 et de G7 se repérait à sa forme (chemin écrit, chiffres) → choix parallèles,
méthode sûre de G7 tirée au sort ; axe du diagramme de Y nommé « P(Y = k) ».

PR des fichiers mergée (#3891).
Brouillons créés en prod par David le 2026-12-12 : c9413261 (G1), 4d0ee639 (G2), 592249c4 (G3), 6ed30b1a (G4),
162adccd (G5), c8e91340 (G6), fea56448 (G7), relus en base (draft, T_COMP, sans nœud ni point, niveaux
1-2-1-2-2-2-3). Migration générée `20261212115847_questions_tcomp_6_bernoulli_geometrique_rangement_tags.sql` et sa
fixture : aucun refus ; `migrations-rangement-tags` vert (449), **rouge sans la migration** (5 tests du lot).
Question d'accès : celle de la phase 0 (aucun accès gagné ni perdu).
`security-auditor` : aucun finding bloquant (logique SQL identique au lot 5 ; non bloquants déjà admis au lot 5 :
transaction implicite de `db push`, verrou bref de `disable trigger`).

Mergé (#3892). `db:migrate` joué le 2026-12-12 (seule migration en attente) ; relu en prod : les 7 brouillons sur
leur nœud, un point chacun. Relecture :
`/dev/modeles?noeud=T_COMP~99d61abc-f362-43c1-b745-d3e3da9003dd&statut=draft` (branche « Probabilités »).

Relu par David (« je valide la relecture », 2026-12-12), aucun verdict « À revoir » en base. `publier-lot.ts` :
simulation 7/7, puis `--publier` lancé par David ; relu en base : 7 modèles `published`.

## 15. Lot 7 « démonstrations » : phase 0 (2026-12-12)

Recompte prod (lecture seule) : **18 points** sans modèle publié (161 / 179), en trois groupes : démonstrations (304,
369, 305, 306, 307, 329), lois à densité (308-312, 371, 374, 375), statistique (201, 202, 331, 327). Lot 7 =
démonstrations, suivant l'ordre du § 5. Aucun brouillon en attente sur ces points.

Candidats relus sur les nœuds des six points, tous écartés : 4ccf75c2 (358, E = p sans démonstration), 1043c29e
(359, σ calculé), b71b4874 (357, E de l'uniforme utilisée), dbee4649 (291), c8e91340 (294) et 7d3632bb (301) (absence
de mémoire énoncée ou utilisée, pas démontrée). 040b57c3 et 3e797f0a (Tle spé) démontrent par la somme de variables
de Bernoulli et la linéarité, ce que P2 exclut pour T_COMP. f88cc70d et 43f1fd84 (T_TECHNO) explorent la somme des
carrés sur des nombres, sans démonstration.

Bornes : `tcomp.json`, aucune borne propre (« démonstration possible » du BO) sauf 306 : n ⩽ 3. Lecture du BO
(p. 11) : E et σ de Bernoulli, E de l'uniforme, E de la binomiale pour n ⩽ 3 par le calcul direct (P2), absence de
mémoire de la loi géométrique (« caractérisation »), droite des moindres carrés (p. 12). Savoirs de 1re spé mobilisés :
définition de la variance, somme 1 + 2 + … + n, minimum d'un trinôme en −b/(2a), suites géométriques.
Format (§ 3 et lot 3) : celui de 040b57c3 : étapes à compléter (case), justification (choix), exemple chiffré
(case), étapes à ranger (` ```ranger `). Outils (classe B, aucun neuf).

| #   | Point | Sous-notion (nœud)    | Modèle                                                 | Niv. | Variations (forme de réponse)                                                                                                                                                                                                                                                                                              |
| --- | ----- | --------------------- | ------------------------------------------------------ | ---- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| DM1 | 304   | schéma de Bernoulli   | Démontrer l'espérance d'une loi de Bernoulli           | 3    | valeurs de X et leurs probabilités (choix : 1 avec p, 0 avec 1 − p) ; E(X) = 1 × p + 0 × (1 − p) = ? (case : p) ; pourquoi le terme 0 × (1 − p) disparaît (choix) ; étapes à ranger                                                                                                                                        |
| DM2 | 369   | schéma de Bernoulli   | Démontrer l'écart type d'une loi de Bernoulli          | 4    | V(X) = p(1 − p)² + (1 − p)(0 − p)² (choix parmi des écritures fausses) ; mise en facteur p(1 − p)[(1 − p) + p] = ? (case : p(1 − p)) ; σ = ? (case : √(p(1 − p))) ; exemple p tiré (case, σ exacte) ; étapes à ranger                                                                                                      |
| DM3 | 305   | loi uniforme discrète | Démontrer l'espérance de la loi uniforme sur {1, …, n} | 3    | E(X) = (1/n)(1 + 2 + … + n) (choix : pourquoi le facteur 1/n) ; 1 + … + n = ? (case : n(n + 1)/2, rappel de 1re dans le coup de pouce) ; E(X) = ? (case : (n + 1)/2) ; exemple n tiré (dé à n faces, case) ; étapes à ranger                                                                                               |
| DM4 | 306   | espérance et variance | Démontrer l'espérance de la loi binomiale (n ⩽ 3)      | 4    | n = 2 : loi de X (coefficients 1, 2, 1 lus dans le triangle de Pascal, choix) ; E(X) = 0 × (1 − p)² + 1 × 2p(1 − p) + 2 × p² = ? (case : 2p) ; n = 3 : E(X) = 3p(1 − p)² + 6p²(1 − p) + 3p³ = 3p[(1 − p)² + 2p(1 − p) + p²] (case : 3p, avec (a + b)² où a + b = 1) ; conclure E = np pour n ⩽ 3 (choix) ; étapes à ranger |
| DM5 | 307   | absence de mémoire    | Démontrer que la loi géométrique est sans mémoire      | 5    | P(X > n) = (1 − p)ⁿ (choix : n échecs de suite) ; P_{X > m}(X > m + n) = P(X > m + n) / P(X > m) (choix : l'événement X > m + n est inclus dans X > m) ; quotient (1 − p)^{m+n} / (1 − p)^m = ? (case) ; étapes à ranger ; réciproque (L30) : P(X > n + 1) = P(X > n) × q, suite géométrique, P(X = k) = q^{k−1}(1 − q)    |
| DM6 | 329   | ajustement affine     | Démontrer la droite des moindres carrés                | 5    | S(b) = Σ(yᵢ − axᵢ − b)², trinôme en b (choix : son coefficient de b² est n) ; minimum en b = ȳ − a x̄ (case) ; donc la droite passe par le point moyen G (choix) ; puis, sur un nuage de 3 points tiré, S(a) trinôme en a : minimum en a = ? (case) ; étapes à ranger                                                       |

Chaque modèle : erreurs prévues (trois par case), un coup de pouce par variation, `testSpecs` justes et fausses.
Rangement : chaque modèle sur le nœud de son point (colonne 3).

**Question d'accès** : modèles neufs au seul niveau T_COMP, publiés après relecture ; les classes de Tle compl. les
voient. Personne ne gagne d'accès à une donnée ; personne ne perd rien.

**Questions à David** :

- L28 Découpage : un modèle par point, 6 modèles dans un seul lot. [oui]
- L29 Format de la Tle spé (040b57c3) : on complète et on range les étapes, on ne rédige pas la démonstration en
  entier. [oui]
- L30 DM5 (307) : le BO dit « caractérisation ». Sens direct (géométrique ⇒ sans mémoire) seul, ou aussi la
  réciproque (sans mémoire ⇒ géométrique, par la suite géométrique P(X > n) = qⁿ) ? [les deux : sens direct dans
  quatre variations, réciproque dans deux variations à trous]
- L31 DM6 (329) : la minimisation en b est faite en général (avec Σ, la droite passe par G) ; celle en a seulement
  sur un nuage de 3 points chiffré, pour ne pas écrire de covariance (ltc-4 : pas de calcul de corrélation). [oui]
- L32 DM4 (306) : calcul direct pour n = 2 et n = 3 (P2), coefficients lus dans le triangle de Pascal ; pour n = 3, la
  factorisation par 3p est donnée et l'élève reconnaît (1 − p + p)² = 1. [oui]
- L33 DM2 (369) : variance par sa définition V = Σ pᵢ(xᵢ − E)² (1re spé), pas par E(X²) − E(X)². [oui]

**Décisions (David, 2026-12-12)** : « je valide », les six recommandations L28-L33.

Écrit : `docs/wip/questions/lot-tcomp-7-demonstrations.py` → `scripts/questions/tcomp-7-demonstrations/` (6 fichiers,
champ `rangement`, niveaux 3-4-3-4-5-5). Simulation `create-questions` toute verte (74 specs) ; 282 formules distinctes
des aperçus passées à `validateLatex` + accolades : 0 problème. Pièges vus : messages réécrits encore
(`X=1` → `X = 1`, `(1-p)` → `\left( 1 - p \right)`) ; `(n² + n)/2` jugé `bad_form` (contrainte `form`, stricte par
défaut) face à n(n + 1)/2 → consigne « sous la forme d'un produit divisé par 2 » et spec `bad_form` ; **`q^{k−1} − q^k`
jugé faux** (pas `bad_form`) face à `q^{k−1}(1 − q)`, alors que `(1 − q)q^{k−1}` est juste : égalité non vue avec un
exposant variable ; la consigne demande la forme factorisée, écart à inscrire au registre (V, mathAST) après le
`deploy:prod` en cours. Essai en base locale (copie hors du dossier du lot) : 6 brouillons, plus 7 copies à une
variation ; aperçu admin vu à l'écran (`pnpm voir --chrome --ordi`) : choix de DM1, σ exacte de DM2, n = 3 de DM4,
probabilité conditionnelle et réciproque de DM5, Σ et ȳ − a x̄ de DM6, trinôme en a sur trois points, étapes à
ranger ; 0 erreur de console (une capture prise trop tôt montrait des formules vides, refaite).

PR des fichiers mergée (#3896). Écart `q^{k−1} − q^k` inscrit au registre (V281).
Brouillons créés en prod par David le 2026-12-12 : 02f4f4db (DM1), 582bece8 (DM2), f311cebd (DM3), fb3803b5 (DM4),
d3b10d41 (DM5), 582f94b1 (DM6), relus en base (draft, T_COMP, sans nœud ni point, niveaux 3-4-3-4-5-5). Migration
générée `20261212142819_questions_tcomp_7_demonstrations_rangement_tags.sql` et sa fixture : aucun refus ;
`migrations-rangement-tags` vert (454), **rouge sans la migration** (5 tests du lot). Question d'accès : celle de la
phase 0 (aucun accès gagné ni perdu). `security-auditor` : aucun finding bloquant (diff structurel identique au lot 6).

Mergé (#3897). `db:migrate` joué le 2026-12-12 (seule migration en attente) ; relu en prod : les 6 brouillons sur
leur nœud, un point chacun. Relecture : `/dev/modeles?noeud=T_COMP~99d61abc-f362-43c1-b745-d3e3da9003dd&statut=draft`
(branche « Probabilités » : DM1-DM5) et `/dev/modeles?noeud=T_COMP~e00fbb8a-3363-4fdf-9881-420651325080&statut=draft`
(branche « Statistiques » : DM6).

Relu par David (« je valide », 2026-12-12), aucun verdict en base. `publier-lot.ts` : simulation 6/6, puis `--publier`
lancé par David ; relu en base : 6 modèles `published`. Reste 12 points sans modèle publié (167 / 179).

## 16. Lot 8 « lois à densité » : phase 0 (2026-12-12)

Recompte prod (lecture seule) : **12 points** sans modèle publié (167 / 179) : lois à densité (308, 309, 310, 371, 311,
374, 312, 375), statistique (201, 202, 331, 327). Lot 8 = lois à densité. Aucun brouillon en attente sur ces points.

Candidats relus sur les nœuds des huit points (« densité et aire », « fonction de répartition », « espérance et
variance », « loi uniforme continue », « loi exponentielle »), tous écartés : chacun porte déjà un point T_COMP (un seul
par programme) : 6b26aba3 (370, P = aire calculée), 3cfcc718 (314, constante k), c6b5894c et 89e16891 (315,
probabilités), df88eea9 (316, E calculée), d9ac0141 (372, F de l'uniforme), 441d7ed2 (373), 63ee5d66 (376, E = 1/λ),
88202a40 (313). Aucun modèle d'un autre niveau (la Tle spé n'a pas de lois à densité). Points voisins à ne pas
refaire : 370, 314, 315, 316, 372, 373, 376, 313.

Bornes : `tcomp.json`. 308 « à partir d'exemples » ; 309 F(x) = P(X ⩽ x) ; 310 et 371 expression sous forme
d'intégrale (ltc-3 : sur [0 ; +∞[, limite de ∫₀ˣ) ; 311 densité 1 sur [0 ; 1] puis 1/(b − a) ; 374 V = (b − a)²/12 ;
312 λe^{−λx} sur [0 ; +∞[, λ > 0 ; 375 F(x) = 1 − e^{−λx} ; pas de variance de la loi exponentielle.
Outils (classe B, aucun neuf) : ` ```courbe ` avec `sur [a ; b]` et `aire:` (comme 6b26aba3, d9ac0141), case choix,
case nombre, case expression en x.

| #   | Point | Sous-notion (nœud)      | Modèle                                               | Niv. | Variations (forme de réponse)                                                                                                                                                                                                                                                                                                          |
| --- | ----- | ----------------------- | ---------------------------------------------------- | ---- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| D1  | 308   | densité et aire         | Cours : qu'est-ce qu'une loi à densité ?             | 1    | grandeur continue ou discrète (durée d'attente, nombre de clients… : choix) ; une densité est… (choix : positive, aire totale sous la courbe égale à 1) ; P(X = a) pour une loi à densité (choix : 0) ; trois courbes dessinées (rectangle, triangle) : laquelle est une densité ? (choix, aire = 1 lue sur la grille, sans intégrale) |
| D2  | 309   | fonction de répartition | La fonction de répartition F(x) = P(X ⩽ x)           | 2    | F(x) = … (choix : P(X ⩽ x) ; P(X = x), P(X ⩾ x)) ; aire coloriée à gauche de x : c'est F(x) (choix) ; F(a) et F(b) donnés → P(a ⩽ X ⩽ b) = F(b) − F(a) (case) ; F(x) donné → P(X > x) = 1 − F(x) (case) ; F croissante, de 0 à 1 (choix)                                                                                               |
| D3  | 310   | espérance et variance   | L'espérance d'une loi à densité s'écrit ∫ x f(x) dx  | 2    | densité f sur [a ; b] : E(X) = ? (choix : ∫ₐᵇ x f(x) dx ; ∫ₐᵇ f(x) dx, ∫ₐᵇ x dx, (a + b)/2 toujours) ; bornes de l'intégrale à compléter (case) ; analogie avec Σ xᵢ pᵢ (choix) ; densité sur [0 ; +∞[ : E(X) = lim ∫₀ˣ t f(t) dt (choix, ltc-3) ; aucune valeur à calculer (316)                                                      |
| D4  | 371   | espérance et variance   | La variance d'une loi à densité s'écrit ∫ (x − E)² f | 3    | V(X) = ? (choix : ∫ₐᵇ (x − E(X))² f(x) dx ; sans le carré, sans f, (∫ x f)²) ; E donnée, f donnée : compléter l'intégrale (case, expression en x) ; σ = √V (case) ; analogie avec Σ pᵢ(xᵢ − E)² (choix)                                                                                                                                |
| D5  | 311   | loi uniforme continue   | La densité de la loi uniforme                        | 1    | uniforme sur [0 ; 1] : f(x) = ? (case : 1) ; uniforme sur [a ; b] tiré : hauteur de la densité (case : 1/(b − a)) ; densité dessinée, hauteur lue : quel intervalle ? (case b) ; trois courbes : laquelle est la densité de la loi uniforme sur [a ; b] ? (choix) ; pourquoi 1/(b − a) (choix : aire du rectangle = 1)                 |
| D6  | 374   | loi uniforme continue   | La variance de la loi uniforme                       | 2    | V(X) = ? (choix : (b − a)²/12 ; (b − a)/12, (b − a)²/2, (a + b)/2) ; [a ; b] tiré : V (case, fraction exacte) ; σ (case exacte) ; uniforme sur [0 ; 1] : V = ∫₀¹ (x − 1/2)² dx = 1/12 (case, primitive d'un polynôme)                                                                                                                  |
| D7  | 312   | loi exponentielle       | La densité de la loi exponentielle                   | 2    | f(x) = ? (choix : λe^{−λx} ; e^{−λx}, λe^{λx}, 1 − e^{−λx}) ; f donnée (f(x) = 3e^{−3x}…) : λ = ? (case) ; λ donné : f(0) = ? (case : λ) ; courbe dessinée : lire λ sur f(0) (case) ; densité sur [0 ; +∞[ : ∫₀ˣ λe^{−λt} dt = 1 − e^{−λx} → 1 (choix, ltc-3)                                                                          |
| D8  | 375   | loi exponentielle       | La fonction de répartition de la loi exponentielle   | 3    | F(x) = ? (choix : 1 − e^{−λx} ; e^{−λx}, λe^{−λx}, 1 + e^{−λx}) ; λ donné : F(x) en fonction de x (case expression) ; F obtenue par ∫₀ˣ λe^{−λt} dt (étapes à compléter) ; F(t) exacte (case) ; P(X > t) = e^{−λt} (case) ; les probabilités plus loin restent à 315                                                                   |

Chaque modèle : erreurs prévues (trois par case), un coup de pouce par variation, `testSpecs` justes et fausses.
Rangement : chaque modèle sur le nœud de son point (colonne 3).

**Question d'accès** : modèles neufs au seul niveau T_COMP, publiés après relecture ; les classes de Tle compl. les
voient. Personne ne gagne d'accès à une donnée ; personne ne perd rien.

**Questions à David** :

- L34 Découpage : un modèle par point, 8 modèles dans un seul lot. [oui]
- L35 D1 (308) : le cours (positive, aire totale 1, P(X = a) = 0) et le choix d'une densité parmi des courbes à aires
  lisibles sur la grille, sans intégrale ni constante k (déjà 314, 3cfcc718). [oui]
- L36 D3 et D4 (310, 371) : on écrit l'intégrale, on ne la calcule pas (le calcul est 316, df88eea9). Variance par la
  définition ∫ (x − E)² f(x) dx, pas par ∫ x² f(x) dx − E² (comme L33). [oui]
- L37 D6 (374) : V = (b − a)²/12 utilisée, plus une variation qui la retrouve sur [0 ; 1] par ∫₀¹ (x − 1/2)² dx. [oui]
- L38 D7 et D8 (312, 375) : λ entier ou décimal à un chiffre dans les énoncés, aucun décimal dans les messages
  (piège du lot 6) ; F(x) = 1 − e^{−λx} obtenue par l'intégrale, et P(X > t) = e^{−λt} ; les autres probabilités restent à
  315 (c6b5894c). [oui]

**Décisions (David, 2026-12-12)** : « je valide », les cinq recommandations L34-L38.

Écrit : `docs/wip/questions/lot-tcomp-8-lois-a-densite.py` → `scripts/questions/tcomp-8-lois-a-densite/` (8 fichiers,
champ `rangement`, niveaux 1-2-2-3-1-2-2-3). Simulation `create-questions` toute verte (93 specs) ; `sonde-courbes` :
0 problème ; 483 formules distinctes des aperçus passées à `validateLatex` + accolades : 0 problème. Pièges vus : messages
réécrits encore (`F(t)` → `F\left( t \right)`, sauf dans `P(s < X \leqslant t)`) ; `x × 3x²` jugé `bad_form` puis
`unoptimal_form` face à `3x³` → `constraints` `form` et `products` à `off` sur D3 et D4 (une intégrande s'écrit
naturellement en produit) ; la bonne courbe de D1 était toujours C₁ → elle tourne entre les trois emplacements. Essai en
base locale (copie hors du dossier du lot) : 8 brouillons, plus 8 copies à une variation ; aperçu admin vu à l'écran
(`pnpm voir --chrome --ordi`) : trois courbes de D1, aire coloriée de D2, intégrales à trous de D3 et D4, densité
uniforme lue (D5), densité exponentielle lue (D7), primitive de D8, virgules décimales ; 0 erreur de console (une capture
prise trop tôt montrait les choix vides, refaite).

PR des fichiers mergée (#3903).
Brouillons créés en prod par David le 2026-12-12 : d0082259 (D1), 402235c3 (D2), 00363538 (D3), 85cdeead (D4), dcb2ce9c
(D5), 7e7533e9 (D6), ee932813 (D7), 970c2469 (D8), relus en base (draft, T_COMP, sans nœud ni point, niveaux
1-2-2-3-1-2-2-3). Migration générée `20261212154555_questions_tcomp_8_lois_a_densite_rangement_tags.sql` et sa
fixture : aucun refus ; `migrations-rangement-tags` vert (464), **rouge sans la migration** (4 tests du lot). Question
d'accès : celle de la phase 0 (aucun accès gagné ni perdu).
`security-auditor` : aucun finding bloquant (diff structurel identique au lot 7 à deux modèles près ; non bloquants
déjà admis : transaction implicite de `db push`, verrou bref de `disable trigger`).

Mergé (#3905). `db:migrate` joué le 2026-12-12 (seule migration en attente) ; relu en prod : les 8 brouillons sur
leur nœud (notion « Autres lois »), un point chacun. Relecture :
`/dev/modeles?noeud=T_COMP~99d61abc-f362-43c1-b745-d3e3da9003dd&statut=draft` (branche « Probabilités »).

Relu par David (« je valide », 2026-12-12), aucun verdict en base. `publier-lot.ts` : simulation 8/8, puis `--publier`
lancé par David ; relu en base : 8 modèles `published`. Reste 4 points sans modèle publié (175 / 179) : 201, 202, 331,
327 (statistique).

## 17. Lot 9 « statistique » : phase 0 (2026-12-12)

Recompte prod (lecture seule) : **4 points** sans modèle publié (175 / 179) : 201, 202, 331, 327. Aucun brouillon en
attente sur ces points. Lot 9 = les quatre, le dernier lot du niveau.

Candidats relus (sous-notions des quatre points et leurs notions, plus une recherche « décile, régression, moindres
carrés, triplet, n-uplet » dans tous les modèles, tous niveaux), tous écartés :

- 201 (sous-notion « produit cartésien ») : db8b5dc8 porte déjà 330 (un seul point par programme) ; les modèles de
  k-uplets de Tle spé (67b349ab, 0965c56c, bd9b293f) dénombrent (ltc-9 : notion seulement) et sont sur d'autres nœuds.
- 202, 331 (sous-notion « déciles et rapport interdécile ») : **aucun modèle de déciles**, à aucun niveau.
- 327 (sous-notion « ajustement affine ») : 3fec6b41 écarté (P4 : Mayer et jugé) ; a573d517 (328), 49fac266 (321),
  582f94b1 (329) portent déjà leur point ; 43f1fd84 et f88cc70d sont de Tle techno (moindres carrés cherchés, pas la
  droite déterminée).

Bornes : `tcomp.json`. 201 : notion seulement (ltc-9), pas de dénombrement ; 202 : convention des quartiles (ltc-5),
lecture graphique pour des données en classes ; 331 : rapport = D9 / D1 (quotient, pas l'écart D9 − D1) ; 327 :
calculatrice, logiciel ou calcul (P3 : formules données dans l'énoncé), r jamais calculé (ltc-4).
Outils (classe B, aucun neuf) : tableau markdown, ` ```frequences-cumulees ` (comme 2de-classes-c/02), case choix, case
nombre.

| #   | Point | Sous-notion (nœud)             | Modèle                              | Niv. | Variations (forme de réponse)                                                                                                                                                                                                                                                                                                                                                              |
| --- | ----- | ------------------------------ | ----------------------------------- | ---- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| S1  | 201   | produit cartésien              | Couples, triplets, n-uplets         | 1    | nombre de composantes de (2 ; 7 ; 7 ; 1) (case : 4) ; k-ième composante (case) ; (1 ; 2) = (2 ; 1) ? (choix : non, l'ordre compte) ; (3 ; 3 ; 1) et {3 ; 1} (choix : un n-uplet peut répéter, un ensemble non) ; trois lancers P, F, P : quel triplet ? (choix parmi (P ; F ; P), (F ; P ; P), {P ; F}) ; nom : couple, triplet, 4-uplet (choix)                                           |
| S2  | 202   | déciles et rapport interdécile | Déterminer les déciles D1 et D9     | 2    | définition (choix : au moins 10 % des valeurs ⩽ D1) ; 20 salaires rangés : D1 = 2e, D9 = 18e (case) ; 25 valeurs non rangées : D1 = 3e, D9 = 23e (case, 10 % de 25 = 2,5 → rang 3) ; tableau d'effectifs cumulés : D1, D9 (case) ; polygone des fréquences cumulées (classes) : D1, D9 lus (case, 10 % et 90 % tombent sur un sommet) ; interpréter D9 = 3 200 € (choix)                   |
| S3  | 331   | déciles et rapport interdécile | Le rapport interdécile D9 / D1      | 2    | définition (choix : D9 / D1 ; D9 − D1, D1 / D9, Q3 / Q1) ; D1, D9 donnés : rapport (case, entier ou décimal à un chiffre) ; interpréter « rapport = 3 » (choix : les 10 % les plus aisés gagnent au moins 3 fois ce que gagnent au plus les 10 % les moins aisés) ; deux pays ou deux années : lequel est le plus inégalitaire ? (choix) ; D1, D9 lus sur un polygone, puis rapport (case) |
| S4  | 327   | ajustement affine              | Déterminer une droite de régression | 3    | écran de calculatrice (a, b à quatre décimales) : équation arrondie au centième (cases a, b) ; sortie d'un tableur « pente ; ordonnée à l'origine » : y = ? (cases) ; par calcul, 5 points, formules a = Σ(xᵢ − x̄)(yᵢ − ȳ) / Σ(xᵢ − x̄)² et b = ȳ − a x̄ données (cases x̄, ȳ, a, b ; données choisies pour a et b exacts) ; a donné et G calculé : b (case, la droite passe par G)           |

Chaque modèle : erreurs prévues (trois par case), un coup de pouce par variation, `testSpecs` justes et fausses.
Rangement : chaque modèle sur le nœud de son point (colonne 3).

**Question d'accès** : modèles neufs au seul niveau T_COMP, publiés après relecture ; les classes de Tle compl. les
voient. Personne ne gagne d'accès à une donnée ; personne ne perd rien.

**Questions à David** :

- L39 Découpage : un modèle par point, 4 modèles dans un seul lot (le dernier). [oui]
- L40 S1 (201) : la notion seule (composantes, ordre, répétitions, écrire le n-uplet d'une situation), sans
  dénombrement (ltc-9) ni « appartient à A × B » (330, db8b5dc8). [oui]
- L41 S2 (202) : convention des quartiles (ltc-5), avec un effectif où 10 % ne tombe pas juste (25 → rang 3) ; pour
  des classes, lecture sur le polygone seulement quand 10 % et 90 % tombent sur un sommet (pas d'interpolation). [oui]
- L42 S3 (331) : rapport D9 / D1 calculé et interprété (« au moins … fois »), distracteur écart D9 − D1 ; une
  variation qui compare deux séries. [oui]
- L43 S4 (327) : trois voies du BO, calculatrice, tableur et calcul (formules en Σ données, sans le mot
  « covariance »), plus b retrouvé par le point moyen ; ni Mayer ni jugé (P4), r non calculé (ltc-4). [oui]

**Décisions (David, 2026-12-12)** : « je valide », les cinq recommandations L39-L43.

Écrit : `docs/wip/questions/lot-tcomp-9-statistique.py` → `scripts/questions/tcomp-9-statistique/` (4 fichiers,
champ `rangement`, niveaux 1-2-2-3). Simulation `create-questions` toute verte (54 specs) ; 491 formules distinctes des
aperçus (`question:specs --apercu 40`) passées à `validateLatex` + accolades : 0 problème. Pièges vus : dans le
tableau de S2, un salaire tiré à 45 k€ se confondait avec l'effectif cumulé 45 (erreur prévue « effectif ») →
conditions `x5 != 45`, `x6 != 45` ; `\unit{k€}` n'existe pas → `\text{k€}` ; arrondi du rapport de S3 : tirages
à égalité (…,x5) exclus par `mod(20*dneuf, 2*dun) != dun`. Le polygone n'a pas de lecture tracée des déciles
(`lecture:` ne connaît que médiane et quartiles) : le corrigé le dit en texte. Essai en base locale (copie hors du
dossier du lot) : 4 brouillons ; les copies à une variation n'ont pas été créées (refusées par le mode automatique) :
rendu vu à la place dans `/dev/modeles` déplié (Playwright connecté en admin local) : n-uplets, listes de 20 et 25
valeurs, tableau d'effectifs cumulés, polygone (10 % et 90 % sur des sommets), tableau des deux pays, écran de
calculatrice, cellules du tableur, tableaux de la régression, virgules décimales ; 0 erreur de console.

PR des fichiers mergée (#3908).
Brouillons créés en prod par David le 2026-12-12 : 71a12f45 (S1), 337d4c9f (S2), d0970fef (S3), e65efb64 (S4), relus en
base (draft, T_COMP, sans nœud ni point, niveaux 1-2-2-3). Migration générée
`20261212165012_questions_tcomp_9_statistique_rangement_tags.sql` et sa fixture : aucun refus ;
`migrations-rangement-tags` vert (469), **rouge sans la migration** (5 tests du lot). Question d'accès : celle de la
phase 0 (aucun accès gagné ni perdu).
`security-auditor` : aucun finding bloquant (diff identique au lot 8 hors identifiants, chemins, codes et compte de la
garde ; gardes mesurées en prod en lecture seule : elles passeront). Avant `db:migrate` : `migration list --linked`.

Mergé (#3909). `db:migrate` joué le 2026-12-12 (seule migration en attente, `migration list --linked`) ; relu en prod :
les 4 brouillons sur leur nœud, un point chacun. Relecture :
`/dev/modeles?noeud=T_COMP~93d0747b-f8df-4478-b98f-d8c51a1b4cfa&statut=draft` (n-uplets),
`/dev/modeles?noeud=T_COMP~22819fae-c673-4631-86be-20272ae1e654&statut=draft` (déciles et rapport interdécile),
`/dev/modeles?noeud=T_COMP~61aaeaa9-33cf-4147-bc08-ce66e50c5ec4&statut=draft` (droite de régression).

Relu par David (« je valide », 2026-12-12), aucun verdict en base. `publier-lot.ts` : simulation 4/4, puis `--publier`
lancé par David ; relu en base : 4 modèles `published`.

## 18. Clôture du niveau : recompte (2026-12-12)

Recompte prod (lecture seule) après le lot 9 : **179 / 179** points T_COMP actifs ont au moins un modèle publié au
niveau ; 230 modèles publiés `T_COMP`, **0 brouillon**. Deux modèles publiés au niveau n'ont aucun point T_COMP, par
décision : a6b6db45 (garde TSPE-441, Q8 du lot 0b) et 50feeefd (laissé tel quel, F1 ; trois modèles neufs 228, 342,
343 au lot 3).
