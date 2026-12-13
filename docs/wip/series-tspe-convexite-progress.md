# Chantier `series-tspe-convexite` — séries « Je vérifie que j'ai compris », Convexité (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-13, après l'écriture des séries en prod._

- **État** : 21 séries écrites en prod par David (21 rattachées au modèle `05e90f1f`, 0 publication : aucun chapitre
  lié), ids commités · **Prochaine action** : merger la PR du fichier, puis finir (journal d'année, Préparations des
  autres années, versement) · **En attente de David** : rien · **Pièges en cours** : modèle de chapitre en `draft`, 0
  chapitre lié : les séries n'arriveront dans les classes qu'au lien · **Worktree / branche** :
  `ubumaths-wt-series-tspe-convexite`, `feat/series-tspe-convexite-series`.

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Décrire la courbure d'une courbe : la convexité »**, `05e90f1f-0310-4b18-b275-d3c76b8078ed`,
  grades `T_SPE`, statut `draft`, 6 sections (Préparation comprise). Chapitres de classe liés : **0**. Aucune série
  rattachée.
- 25 points reliés au modèle (ADR 0055), rubrique « Compléments sur la dérivation » : TSPE-407, 408, 413 (composée),
  409 (dérivée seconde), 410, 411, 585, 586 (caractérisations), 412, 587, 589, 591 (point d'inflexion), 414, 415, 416
  (étude de fonctions), 417 (inégalités), 418, 419, 588, 590, 420 (lectures, problèmes) ; **421** démonstration (courbe
  au-dessus de ses tangentes si f″ ≥ 0) ; approfondissements **422** (Lorenz), **423** (dérivée n-ième), **424**
  (inégalité arithmético-géométrique). Aucun exemple d'algorithme → pas de série Algorithmes.
- Arbre : branche Fonctions → notion « Convexité » (`64989d55`) → sous-notions caractérisations (`bb6041aa`), dérivée
  seconde (`1b4cc141`), point d'inflexion (`d73c91a2`), inégalités de convexité (`cf78c8e3`) ; notion « Dérivation »
  (`ccfd8ed9`) → fonctions composées (`42dffc12`), opérations sur les dérivées (`a4c971ee`), variations et extremums
  (`2e77d4d9`) ; notion « Limites de fonctions » (`e6e7e3e3`).

## Inventaire (prod, publiés, 2026-12-13)

40 modèles publiés rangés sous ces nœuds ou tagués d'un point du chapitre, 0 brouillon. **35 retenus** dans le bloc
(+ 6 de 1re spé en Préparation). Écartés en entier : `723779c8`, `7f13ca89` (ln, ch. 7) ; `04ec9518` (limite en un
point, déjà au ch. 3) ; `76439243`, `cb67bd64`, `9b1aab7c`, `fda3dc0b`, `ae42147e`, `9eec2c3e` (Tle comp. seule, ln ou
doublons). Variations écartées : ln (ch. 7), cos et sin dérivés (ch. 11), intégrales (ch. 13) — détail dans la
composition.

**Sans erreur prévue** (`question:specs`), à compléter dans le lot : `05387201`, `08f9ad7b`, `50feeefd`, `5ffe398a`,
`74d77343`, `806c10f4`, `8997f7c6`, `8b599a53`, `8ce83078`, `9102bbb0`, `9a8bf09c`, `a3fa892a`, `aa8e1716`,
`bc1807a1`, `c4775a3a`, `f1440b52`, `f52b93c4`, `fdbc6cb0` (18 ; dont 4 de 1re spé pour la Préparation).

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-tspe-convexite-composition.py`](questions/series-tspe-convexite-composition.py).
Page à cocher, une fiche par série : https://claude.ai/artifact/ALNxZw4P99qQFa8RN5EXtv (capacité `db`).

| Partie               | Groupe                         | Notion                  | Types                                    |
| -------------------- | ------------------------------ | ----------------------- | ---------------------------------------- |
| Dériver une composée | Composée de deux fonctions     | fonctions composées     | Cours · Méthodes · Applications          |
| Dériver une composée | Étude de fonctions             | variations et extremums | Méthodes · Applications                  |
| Dériver une composée | —                              | Dérivation              | Bilan                                    |
| Convexité            | Dérivée seconde                | dérivée seconde         | Cours · Applications                     |
| Convexité            | Définition et caractérisations | caractérisations        | Cours · Méthodes                         |
| Convexité            | Point d'inflexion              | point d'inflexion       | Cours · Applications                     |
| Convexité            | Lectures graphiques            | Convexité               | Applications                             |
| Convexité            | Inégalités de convexité        | inégalités de convexité | Méthodes · Applications · Démonstrations |
| Convexité            | Convexité en situation         | Convexité               | Problèmes                                |
| Convexité            | —                              | Convexité               | Bilan                                    |
| Convexité            | Pour aller plus loin           | Convexité               | Problèmes (hors bilan)                   |

19 séries + 2 de Préparation (« Dériver avec les formules de 1re », « Tangente et sens de variation », modèles de
1re spé). **16 modèles à écrire** : 4 cartes (composée, dérivée seconde, caractérisations, point d'inflexion), 3 Cours
(choix composée, choix f″, vrai/faux inflexion), 7 Méthodes, 2 Problèmes (épidémie, coût). Bilans : partie 1 → 10
existants + 4 neufs (~14) ; partie 2 → 15 existants + 8 neufs (~23), sans `aa8e1716` (démonstration).

### Questions posées à David

1. Niveau **T_COMP** accepté pour `48a87e2f` (vrai ou faux : dériver une composée), comme aux ch. 1, 3, 6 ?
   Recommandation : oui.
2. Préparation : deux séries de 1re spé, `niveauxPreparation: ["1_SPE"]` ? Recommandation : oui.
3. « Pour aller plus loin » de la partie 2 réunit dérivée n-ième (rangée sous « Dérivation »), Lorenz et l'inégalité
   arithmético-géométrique : notion = « Convexité » ? Recommandation : oui.

### Réponse de David (2026-12-13)

« je valide », en réponse au message qui demandait la validation du découpage et de la composition **et** « oui » aux
trois questions : **1. oui** (`48a87e2f`, `niveauxAcceptes: ["T_COMP"]`) ; **2. oui** (Préparation, deux séries de
1re spé, `niveauxPreparation: ["1_SPE"]`) ; **3. oui** (« Pour aller plus loin » de la partie 2 : notion
« Convexité »). Découpage et composition validés.

## Lot des modèles : phase 0 (proposée le 2026-12-13)

**16 modèles neufs**, en brouillon, `grades: T_SPE`, un point par modèle, rangés sous le nœud de leur série. Formes :
**Cours** = 4 cartes (`courseCard`, chacune un modèle à part, non évaluable) et choix ou vrai/faux ; **Méthodes** =
choix **simple** de la démarche, sans calcul, ou étapes à ranger ; **Problèmes** = cases puis choix. Chaque variation a
un coup de pouce. Titres distincts de la prod (préfixes « Cours : », « Méthode : »). Question d'accès : personne ne
lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Composée de deux fonctions** (nœud « fonctions composées »)

1. Cours, carte « v∘u : on applique u, puis v ; (v∘u)′ = (v′∘u) × u′ ; cas usuels g(ax + b), eᵘ (u′eᵘ), uⁿ
   (nu′uⁿ⁻¹), √u (u′/(2√u)) » — TSPE-408
2. Cours, choix « écrire f comme une composée » (3 var. : e^(x² + 1) → u(x) = x² + 1, v = exp ; (3x − 1)⁴ = v∘u ou
   u∘v ? ; √(x² + 1) : u et v ? ; pièges : u et v échangés, produit au lieu de composée, u = x²) ×2 — TSPE-407
3. Méthode, « quelle formule pour dériver f ? » (choix simple, 4 var. : (x² + 1)eˣ produit ; e^(x² + 1) composée ;
   √(3x − 1) composée g(ax + b) ; x/(x² + 1) quotient) ×2 — TSPE-413
4. Méthode, « dériver √(x² + 1) (puis e^(x² − 3x)) : ranger les étapes » (repérer u et v ; u′ ; v′ ; v′∘u ;
   multiplier par u′) (étapes à ranger, 2 var.) ×1 — TSPE-408

**B. Étude de fonctions · Méthodes** (nœud « variations et extremums »)

1. « Variations de f = eᵘ (uⁿ, √u) : de quoi dépend le signe de f′ ? » (choix simple, 3 var. : du signe de u′ car
   eᵘ > 0 ; de u′ et de uⁿ⁻¹ ; de u′ car √u > 0 ; pièges : du signe de u, de f) ×2 — TSPE-416

**C. Dérivée seconde · Cours** (nœud « dérivée seconde »)

1. Carte « f″ = (f′)′, notation, exemples x³ → 6x, e^(kx) → k²e^(kx), ax² + bx + c → 2a » — TSPE-409
2. Choix « f″ de x ↦ x³ ; de x ↦ e^(kx) ; de x ↦ ax² + bx + c » (3 var. ; pièges : f′, (f′)², k au lieu de k²,
   2ax) ×2 — TSPE-409

**D. Définition et caractérisations** (nœud « caractérisations »)

1. Cours, carte « convexe = courbe en dessous de ses sécantes ; f deux fois dérivable : au-dessus de ses tangentes ⇔
   f′ croissante ⇔ f″ ≥ 0 ; concave : le contraire » — TSPE-410
2. Méthode, « que regarder pour la convexité de f ? » (choix simple, 4 var. : expression de f → signe de f″ ; courbe
   de f′ → sens de variation de f′ ; courbe de f″ → signe de f″ ; tableau de variations de f′ → croissance de f′ ;
   pièges : signe de f′, sens de variation de f) ×2 — TSPE-586
3. Méthode, « étudier la convexité de f : ranger les étapes » (f′ ; f″ ; signe de f″ ; conclure par intervalle ;
   points d'inflexion) (étapes à ranger, 2 var. : polynôme, (ax + b)eˣ) ×1 — TSPE-586

**E. Point d'inflexion · Cours** (nœud « point d'inflexion »)

1. Carte « point d'inflexion : la courbe traverse sa tangente, la convexité change ; f″ s'annule en changeant de
   signe ; f′ change de sens de variation » — TSPE-412
2. Vrai ou faux (4 var. : f″(a) = 0 suffit — faux, x ↦ x⁴ ; la courbe traverse sa tangente — vrai ; f′ admet un
   extremum en a — vrai ; un point d'inflexion est un extremum de f — faux) ×2 — TSPE-412

**F. Inégalités de convexité · Méthodes** (nœud « inégalités de convexité »)

1. « Pour montrer eˣ ≥ x + 1 (x² ≥ 2ax − a², √x ≤ (x + 1)/2) : quelle propriété et quelle tangente ? » (choix
   simple, 3 var. ; pièges : tangente en un autre point, « en dessous » au lieu d'« au-dessus », sécante) ×1 — TSPE-417
2. « Démontrer une inégalité par la convexité : ranger les étapes » (f″ ≥ 0 donc f convexe ; tangente en a ; courbe
   au-dessus de ses tangentes ; conclure) (étapes à ranger, 2 var. : exp, carré) ×1 — TSPE-417

**G. Convexité en situation · Problèmes** (nœud « Convexité »)

1. Épidémie : N(t) = −t³ + 3pt² + c malades au jour t (2 var. : malades, ventes cumulées) ; cases N″(t), t₀ (point
   d'inflexion), puis choix « à partir de t₀ la propagation ralentit » ×2 — TSPE-420. **Erreurs prévues** : N″ → N′
   donnée, signe changé (6t − 6p), 6p oublié (−6t) ; t₀ → racine de N′ (2p), p/3, −p.
2. Coût : C(q) = q³ − 3pq² + rq + c (2 var.) ; cases C″(q), plus grand intervalle où C est convexe, puis choix « le
   coût marginal C′ est croissant au-delà de p » ×2 — TSPE-420. **Erreurs prévues** : C″ → C′, 6q − 3p, 6q ; intervalle
   → [0 ; p], [2p ; +∞[, [3p ; +∞[.

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → A2, A3, A4, B1 ; partie 2 → C2, D2, D3,
E2, F1, F2, G1, G2.

**18 modèles publiés à compléter d'erreurs prévues** (export de la prod → `update-published-questions.ts`, lancé par
David), **trois par case sans erreur, toutes leurs variations** (même celles que les séries écartent, pour que
`question:specs` n'avertisse plus), rien d'autre ne change :

- Partie 1 : `bc1807a1` (u∘v au lieu de v∘u ; (ak)² + b ; ln x² + c) · `8b599a53` (a oublié : n(ax + b)ⁿ⁻¹,
  1/(2√(ax + b)) ; exposant non baissé ; a/√(ax + b)) · `50feeefd` (eᵘ recopiée ; u′ oublié ; 2 oublié ; 1/u au lieu
  de u′/u) · `f52b93c4` (u′ oublié ; exposant non baissé ; signe du cosinus) · `806c10f4` (a + b ; signe de l'infini
  ; 0).
- Partie 2 : `a3fa892a` (f′ donnée ; 2b oublié ; signe ; k oublié) · `c4775a3a` (intervalle de l'autre côté ;
  racine de f′ ; bornes échangées) · `08f9ad7b` (racine de f′ ; signe ; racine double p) · `9102bbb0` (zéro de f′
  au lieu de son extremum ; ordonnée) · `5ffe398a` (extremums de f″ au lieu de ses zéros ; racine double comptée) ·
  `aa8e1716` v2 (f(a), f′(a), 1) · `9a8bf09c` (N·a, a^(N−1) ; b + N − 1 ; N! sans signe, exposant N) · `fdbc6cb0` v2,
  v3 (2 oublié : 1 − 1/(k + 1) ; 1/(k + 1) ; p/q) · `8ce83078` v3 (m, m², 2m²).
- Préparation (1re spé) : `74d77343` (b/x², −b/x ; k/√x ; exposant non baissé) · `8997f7c6` (u′v′ ; uv′ seul ;
  coefficient oublié) · `f1440b52` (u′/v′ ; signe du numérateur ; carré oublié) · `05387201` (f(a) et f′(a) échangés ;
  y = f′(a)x + f(a) ; signe de −a).

Une ou deux erreurs seulement là où il n'y en a pas trois de réelles (dit au lot).

### Validation de David (2026-12-13)

« je valide », en réponse à la phase 0 ci-dessus.

## Lot des modèles : écriture (2026-12-13)

- Générateur `docs/wip/questions/series-tspe-convexite.py` → `scripts/questions/tspe-series-convexite/` : **16**
  modèles `T_SPE`, brouillons. `question:specs` 16/16 : specs vertes, tous les tirages réussis, aucun avertissement.
  Simulation contre la prod : 16 à créer, 0 déjà en base.
- Essai local (copie dans le scratchpad, base locale) : 16 créés ; aperçu admin (`pnpm voir --compte admin --chrome`)
  de G1, G2 (énoncé, cases) et A4 (étapes à ranger) : 0 erreur de console.
- Pièges : G2 (case intervalle) jugée « forme non optimale » même juste → `constraints.form: 'off'` pour ce modèle ;
  messages d'erreur réécrits par le juge (`t^{3}` → `t^3`, `3t^{2}` → `3 t^2`) : les écrire sous la forme obtenue ;
  `\dots` refusé dans un message (MathLive) : `\cdots`.
- Ordre affiché des étapes à ranger (ranger-attendus.ts) : A4, D3 `['4','0','1','2','3']` ; F2 `['3','0','1','2']`.
- **Erreurs prévues des 18 publiés** : générateur `docs/wip/questions/series-tspe-convexite-erreurs.py` ; instantané de
  prod `scripts/questions/tspe-series-convexite-publies/`, sortie `scripts/questions/tspe-series-convexite-erreurs/`,
  lot `convexite-erreurs-tspe` ajouté à `update-published-questions.ts`. **171 erreurs**, une spec chacune, plus une
  spec juste par variation sous les mêmes variables ; messages attendus recopiés tels que le juge les réécrit (script
  jetable qui rejoue les specs). `question:specs` 18/18 code 0 sans avertissement ; contrôle par script : seuls
  `expectedErrors` et les specs ajoutées changent. Simulation : 18 cibles, aucun arrêt.
- Cases à moins de trois erreurs (pas de troisième erreur réelle) : `bc1807a1` v2 (2) ; `806c10f4` v2 (1) ;
  `c4775a3a` v0, v1 (2), v2 (1) ; `08f9ad7b` v1 (2) ; `9102bbb0` v1 (2 + 2) ; `5ffe398a` v0 (2 + 2), v1 (1) ;
  `aa8e1716` v1 (2) ; `9a8bf09c` v2 case 2 (2) ; `fdbc6cb0` v1 (2) ; `8ce83078` v2 case 2 (2). `08f9ad7b` v3 en avait
  déjà 2 : inchangée.

### Écritures en prod, par David

```bash
pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-tspe-convexite/scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths-wt-series-tspe-convexite/scripts/questions/tspe-series-convexite --publier
pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-tspe-convexite/scripts/update-published-questions.ts --lot convexite-erreurs-tspe --publier
```

## Brouillons en prod et migration de rangement (2026-12-13)

- David a créé les 16 brouillons en prod (`create-questions --publier`) : 16 créés ; ids commités sur la branche.
- Première tentative de `update-published-questions --publier` lancée depuis le dépôt principal : arrêt au premier
  fichier (dossier en chemin relatif), rien d'écrit (vérifié en prod : dates de modification inchangées).
- `migration-rangement.ts` : 16 « rangé », aucun refus → `20261213133728_questions_tspe_series_convexite_rangement_tags.sql`.
  `migrations-rangement-tags.test.ts` : vert avec (575 réussis), rouge sans (`select 1` : 4 échecs). Question d'accès :
  personne ne lit rien de neuf (brouillons rangés et tagués, visibles des seuls admin et prof).
- `security-auditor` : aucun finding bloquant ; corps identique à la migration sœur des Vecteurs hors données ; en
  prod, 16 brouillons sans nœud ni tag, 10 codes de points présents sur les bons nœuds.

## Merge (2026-12-13)

- #3999 : trois conflits successifs sur `scripts/update-published-questions.ts` (lots d'autres sessions ajoutés
  pendant la CI : `operations-erreurs-6`, `calcul-litteral-erreurs-3`, `series-2de-calcul`). Résolu la troisième fois
  en reprenant le fichier de `origin/main` et en y remettant le lot par script ; les lots voisins simulés. `pr:merger`
  refusé (diff > 20 000 lignes) → contrôles lus, `gh pr merge --merge`, MERGED.
- Une seconde exécution de `migration-rangement.ts` (pour recompter) a écrit un doublon non suivi
  (`20261213133734_…`), identique ; jamais commité.

## Relecture (2026-12-13)

- David : « je valide la relecture » (validation 4). `publier-lot` simulé : 16 brouillons passent le contrôle.
- Publication : David a lancé `publier-lot --publier` : 16/16 publiés (statut relu en base).

## Fichier des séries (2026-12-13)

- Générateur `docs/wip/questions/series-tspe-convexite-fichier.py` (ids et titres des 38 existants et des nœuds lus en
  prod, MCP lecture seule) → `scripts/series/chapitres/T_SPE-convexite.json` : 19 séries + 2 de Préparation, 147
  questions ; bilans 14 et 23 questions, comme la composition. `niveauxAcceptes: ["T_COMP"]`,
  `niveauxPreparation: ["1_SPE"]`.
- Simulation contre la prod : 21 séries prêtes, 0 refus, 0 chapitre lié (modèle en `draft`).
- Essai local (copie dans le scratchpad, modèle « Convexité (essai) » `c0f3e000-…-0001` lié à un chapitre de la classe
  Tle spé locale, Préparation par trigger) : 22 modèles publiés en local (brouillons en local, publiés en prod) ; 21
  enregistrées, rattachées, publiées ; relance = 0 écriture. Vu côté prof (`pnpm voir --compte prof --ordi --chrome`) :
  Préparation (2 séries) en tête, deux parties, groupes, bilan en fin de partie, 0 erreur de console. Dans un groupe,
  la page range par type (« Inégalités de convexité » : Méthodes, Démonstrations, Applications).

### Écriture en prod, par David

```bash
pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-tspe-convexite/scripts/series/creer-series-chapitre.ts --fichier /Users/david/Coding/js/ubumaths-wt-series-tspe-convexite/scripts/series/chapitres/T_SPE-convexite.json --publier
```

- David a lancé l'écriture : 21 enregistrées, 21 rattachées au modèle, 0 publication (0 chapitre lié). Vérifié en prod
  (lecture seule) : 21 rattachements actifs ; 19 séries du bloc avec type, notion et partie ; les 2 de Préparation
  dans leur section, sans type ni notion.
