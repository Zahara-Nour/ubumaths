# Chantier `series-3e-equations` — séries « Je vérifie que j'ai compris », Équations et inéquations (3e)

## Reprendre ici

_Mis à jour le 2026-12-14, après la validation de la relecture._

- **État** : 14 brouillons relus et validés par David ; simulation de `publier-lot` verte (14 passent) ; générateur du
  fichier des séries écrit (`questions/series-3e-equations-fichier.py`), essayé contre la prod : 18 séries, 87 items
  (84 questions + 3 cartes), seuls refus = les 14 brouillons · **Prochaine action** : après la publication, worktree
  `series-3e-equations-fichier`, générer `scripts/series/chapitres/3-equations.json`, simulation, essai local,
  `--publier` par David · **En attente de David** : `pnpm tsx scripts/questions/publier-lot.ts --dir
scripts/questions/3-series-equations --publier` · **Pièges en cours** : Préparation, `779ee55a` mis une fois ×2 sur
  les variations 0, 1, 2 (le schéma refuse un modèle deux fois dans une série) · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Trouver toutes les solutions : équations et inéquations »**,
  `d5d46267-e9a6-4f60-97fe-01a31003d692`, grades `3`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 5 points reliés :
  - **3-015** (résoudre une équation produit nul) → nœud « produit nul » (`17987933`, Algèbre › Équations : produit et
    quotient) ;
  - **3-017** (analyse-synthèse dans une résolution d'équation) → nœud « Équations : premier degré » (`f4d9a099`,
    Algèbre) ;
  - **3-014**, **3-057** (résoudre ax ⩾ b par le calcul, graphiquement) → nœud « ax + b < c » (`eab18112`, Algèbre ›
    Inéquations : premier degré) ;
  - **3-048** (conditions composées) → nœud « instructions conditionnelles » (`195147df`, Algorithmique › Variables et
    instructions).
- Nœud commun des équations : « Algèbre » (`600d983b`) seulement. Algorithmique : aucun nœud commun avec l'algèbre.
- Pas de prolongement du BO pour ces points (Sophie Germain : chapitre 4).

## Inventaire (prod, publiés, 2026-12-14)

3e sur les points : `2ab49a6f` (produit nul, 9 var.), `24aff7b0` (ax ⩾ b, 3), `06601c87` (ax ⩾ b et droite graduée, 3),
`320f5ac7` (ax ⩾ b graphiquement, 2), `9f9bddbd` (conditions composées en Scratch, 6), `a63f24b7` (conditions composées
en blocs, 4) ; 4e-3e : `bf8a9d2d` (résoudre un problème par une équation, 6). Repris du chapitre 7 : `f63c8200` (méthode,
lire f(x) ⩽ 6), `77500c81` (f(x) ⩽ k sur un graphique). Préparation (4e) : `c81c5852` (ax + b = c), `779ee55a`
(ax + b = cx + d, avec parenthèses), `5e2db3d1` (mettre en équation). Aucun Cours ni Méthode de 3e ; rien sur
l'analyse-synthèse. Cours et méthodes de 2de (`bb72d7d0`, `3cf9da89`, `13bd1001`, `e7cb67d5`, `2f757541`…) : niveau
suivant, non repris.

Sans erreur prévue sur les variations retenues (`pnpm question:specs --template`, numéros depuis 0) : `2ab49a6f` (0 à
8), `24aff7b0` (0 à 2), `320f5ac7` (0, 1) ; Préparation `c81c5852` (0, 1), `779ee55a` (0), `5e2db3d1` (2 ; 3 et 4 hors
séries) → complétés dans le lot. `06601c87` (droite graduée), `9f9bddbd`, `a63f24b7` : sans case à écriture
mathématique ou déjà complets.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-14)

Données : [`questions/series-3e-equations-composition.py`](questions/series-3e-equations-composition.py)
(`--total` : 80 questions dans le bloc, plus 3 cartes ; 4 en Préparation).
Page unique : https://claude.ai/artifact/KWX1i3wtMxm4uPUFuLRLvK (découpage et composition en tête, puis les 12 modèles
publiés retenus).

| Partie               | Groupe               | Notion                       | Types                                       |
| -------------------- | -------------------- | ---------------------------- | ------------------------------------------- |
| Équations            | Équation produit nul | produit nul                  | Cours · Méthodes · Applications · Problèmes |
| Équations            | Analyse et synthèse  | Équations : premier degré    | Cours · Méthodes · Applications · Problèmes |
| Équations            | —                    | Algèbre                      | Bilan (11 q.)                               |
| Inéquations          | Par le calcul        | ax + b < c                   | Cours · Méthodes · Applications · Problèmes |
| Inéquations          | Graphiquement        | ax + b < c                   | Méthodes · Applications                     |
| Inéquations          | —                    | ax + b < c                   | Bilan (8 q.)                                |
| Conditions composées | Conditions composées | instructions conditionnelles | Algorithmes (8 q., sans bilan)              |

17 séries du bloc ; **14 modèles à écrire** (`grades: ['3']`) : 3 cartes (produit nul ; analyse-synthèse ; inéquation
ax ⩾ b), 3 vrai/faux, 4 Méthodes, 1 Application (tester une solution), 3 Problèmes (produit nul en contexte ; carré et
rectangle, une solution à écarter ; mettre en inéquation). Préparation : « Équations du premier degré » (4 q., 4e).

### Questions posées à David

1. Trois parties (Équations ; Inéquations ; Conditions composées), un bilan pour les deux premières, la troisième en
   Algorithmes seuls comme « Variables en programmation » au chapitre 4 ? Recommandation : oui.
2. Bilan des Équations rangé sous « Algèbre » (seul nœud commun à « produit nul » et « Équations : premier degré ») ?
   Recommandation : oui.
3. Groupe « Analyse et synthèse » (3-017), avec des modèles neufs seulement (rien n'existe) : carte, vrai/faux, ranger
   les étapes, tester une solution, problème où une solution est à écarter ? Recommandation : oui.
4. Reprendre au groupe « Graphiquement » deux modèles du chapitre 7 (`f63c8200` v1, `77500c81`), proches de `320f5ac7`
   mais écrits avec f(x) ? Recommandation : oui (la maîtrise compte dans les deux chapitres).
5. Modèles de 4e : `bf8a9d2d` (4e et 3e, déjà au niveau) dans les séries ; Préparation de 4e : `niveauxAcceptes` = `[]`,
   `niveauxPreparation` = `["4"]` ? Recommandation : oui.

### Réponse de David (2026-12-14)

« oui », en réponse au message qui reprenait la page et les cinq recommandations : **1. oui** (trois parties, bilan pour
Équations et Inéquations, Conditions composées en Algorithmes seuls) ; **2. oui** (bilan des Équations sous « Algèbre ») ;
**3. oui** (groupe « Analyse et synthèse » en modèles neufs) ; **4. oui** (`f63c8200` v1 et `77500c81` repris) ; **5. oui**
(`niveauxPreparation` = `["4"]`, `niveauxAcceptes` vide).

Correction après validation : `5e2db3d1` v2 (Préparation) est un choix, sans erreur prévue possible ; il sort des publiés à
compléter (5 au lieu de 6). L'avertissement de `question:specs` portait sur ses variations 1, 3 et 4 (numéros depuis 0),
hors séries.

## Lot des modèles : phase 0 (proposée le 2026-12-14)

14 modèles neufs, en brouillon, `grades: ['3']`, un point de 3e par modèle, titres vérifiés distincts des modèles de la
prod. Cartes = modèles à part (`courseCard`, non évaluables) ; vrai/faux et Méthodes = choix **simple** ou étapes à
ranger, sans calcul (le piège de chaque option va dans la correction : une case à choix ne porte pas d'erreur prévue) ;
cases à écriture = nombre ou ensemble, **3 erreurs prévues par case**, avec leur message. Chaque variation a un coup de
pouce. Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof). Rangement = nœud
du point (3-015 → « produit nul » ; 3-017 → « Équations : premier degré » ; 3-014, 3-057 → « ax + b < c »).

**A. Équation produit nul** (3-015)

1. C1 « Cours : l'équation produit nul », carte : un produit est nul si et seulement si l'un au moins de ses facteurs
   est nul ; (x − 2)(x + 5) = 0 ⇔ x − 2 = 0 ou x + 5 = 0 ⇔ x = 2 ou x = −5, S = {2 ; −5} ; la règle ne vaut que si un
   membre est 0 ; sinon tout passer dans un membre et factoriser (x² = 3x ⇔ x(x − 3) = 0, S = {0 ; 3}).
2. C2 « Cours : équation produit nul, vrai ou faux », 4 var. : (x − 3)(x + 1) = 0 a pour solutions 3 et −1 (vrai) ;
   (x − 3)(x + 1) = 5 équivaut à x − 3 = 5 ou x + 1 = 5 (faux) ; x(x + 4) = 0 n'a qu'une solution, −4 (faux : 0 aussi) ;
   (2x − 1)² = 0 n'a qu'une solution (vrai).
3. M1 « Méthode : équation produit nul, quelle première étape ? », choix simple, 3 var. : (x + 2)(3x − 1) = 0 → écrire
   x + 2 = 0 ou 3x − 1 = 0 (pièges : développer ; diviser par x + 2 ; ajouter 1) ; x² − 5x = 0 → factoriser par x
   (pièges : diviser par x ; écrire x² = 5x puis x = 5 ; prendre la racine) ; (x + 1)(x − 2) = (x + 1)(2x + 3) → tout
   passer dans le membre de gauche puis factoriser par x + 1 (pièges : diviser par x + 1, qui perd −1 ; développer
   chaque membre et s'arrêter ; écrire x − 2 = 2x + 3 seulement).
4. P1 « Problème : trouver des nombres par un produit nul », une case S = {…}, 2 var., k, a, b tirés : « son carré est
   égal à k fois ce nombre » (S = {0 ; k}) ; erreurs : {k} (division par x : 0 perdu) ; {0 ; −k} (signe) ; {−k}. « J'ajoute
   a, je multiplie par le nombre de départ, j'obtiens b fois le nombre de départ » (x(x + a) = bx, S = {0 ; b − a}, b ≠ a) ;
   erreurs : {b − a} (0 perdu) ; {0 ; −a} (bx oublié) ; {0 ; a − b} (signe).

**B. Analyse et synthèse** (3-017 ; P2 aussi 3-015, rangé sous 3-017)

5. C3 « Cours : raisonner par analyse-synthèse », carte : analyse : on suppose que x est solution, on en déduit les
   valeurs possibles ; synthèse : on vérifie que chaque valeur trouvée est solution et convient au problème (longueur
   positive, nombre entier de personnes) ; vérifier = remplacer x dans chaque membre et comparer ; exemple du carré et du
   rectangle : (x + 3)(4 − x) = 0, analyse x = −3 ou x = 4, synthèse : −3 donne un côté nul, x = 4.
6. C4 « Cours : analyse-synthèse, vrai ou faux », 3 var. : une valeur trouvée à l'analyse est toujours solution du
   problème (faux) ; pour vérifier que 2 est solution, on remplace x par 2 dans les deux membres (vrai) ; si les deux
   membres ont la même valeur pour x = 2, alors 2 est solution (vrai).
7. M2 « Méthode : résoudre un problème par analyse-synthèse », 2 var. : 5 étapes à ranger (choisir l'inconnue ; mettre
   en équation ; résoudre : analyse ; vérifier que chaque valeur convient : synthèse ; conclure) ; choix simple « On
   cherche une longueur ; l'équation donne 4 et −3. Que conclure ? » → 4 seulement, après vérification (pièges : les
   deux ; −3, la plus petite ; aucune, puisqu'il y en a deux).
8. A1 « Tester si un nombre est solution d'une équation », deux cases (membre de gauche, membre de droite) puis un choix
   (solution ou non), 2 var. : ax + b = cx + d, x tiré entre −5 et 5 (solution une fois sur deux) ; erreurs, chaque case :
   −ax + b (signe de x perdu), ax − b, (a + b)x (priorité). x² − bx = c − x, x tiré négatif ; erreurs, gauche : −x² − bx
   ((−3)² lu −3²), x² + bx (signe de −b × x), 2x − bx (carré pris pour le double) ; droite : c + x, x − c, −c − x.
9. P2 « Carré et rectangle de même aire : une solution à écarter », une case S = {…}, 2 var. (a, b tirés ; carré de côté
   x + a, rectangle de côtés x + a et 2x − b ; v2 avec une figure dans un repère sans nombres, v1 en texte) : (x + a)² =
   (x + a)(2x − b) ⇔ (x + a)(a + b − x) = 0 ; −a donne un côté nul : S = {a + b}. Erreurs : {−a ; a + b} (synthèse
   oubliée) ; {a − b} (signe de −(−b)) ; {−a}.

**C. Inéquations par le calcul** (3-014)

10. C5 « Cours : l'inéquation ax ⩾ b », carte : une solution rend l'inégalité vraie ; en général une infinité ; diviser
    par un nombre positif garde le sens, par un négatif le change ; 3x ⩾ 12 ⇔ x ⩾ 4 ; −2x < 6 ⇔ x > −3 ; droite
    graduée : nombre compris (⩾, ⩽) crochet tourné vers les solutions, exclu (>, <) tourné vers l'extérieur (convention
    de `06601c87`).
11. C6 « Cours : inéquation ax ⩾ b, vrai ou faux », 4 var. : 5 est solution de 3x ⩾ 12 (vrai) ; −2x < 6 équivaut à
    x < −3 (faux) ; 4x > 8 et x > 2 ont les mêmes solutions (vrai) ; 4 est solution de 3x > 12 (faux).
12. M3 « Méthode : inéquation ax ⩾ b, quel calcul et quel sens ? », choix simple, 3 var. : −4x ⩾ 20 → diviser par −4 et
    changer le sens (pièges : diviser sans changer ; ajouter 4 ; changer le sens parce que 20 est positif) ; 3x < −12 →
    diviser par 3, sens inchangé (piège : changer parce que −12 est négatif) ; dessin de x ⩾ 4 → 4 compris, vers la
    droite (pièges : 4 exclu ; vers la gauche ; les deux sens).
13. P3 « Problème : mettre en inéquation », une case (entier), 3 var. : places de cinéma à p € avec B € (px ⩽ B, le plus
    grand entier) ; ascenseur 630 kg, personnes de m kg (m ∈ {70, 75, 80, 85}) ; économiser m € par semaine pour S €
    (mx ⩾ S, le plus petit entier). Quotient jamais entier. Erreurs : arrondi dans l'autre sens ; le quotient arrondi au
    dixième ; B − p (v3 : S − m).

**D. Inéquations graphiquement** (3-057)

14. M4 « Méthode : résoudre ax ⩾ b graphiquement », choix simple, 2 var., droite y = ax et horizontale y = b tracées (bloc
    ` ```courbe `, comme `320f5ac7`) : ax ⩾ b, a > 0 → abscisses des points de la droite sur l'horizontale ou au-dessus
    (pièges : au-dessous ; les ordonnées ; l'abscisse du seul point d'intersection) ; ax < b, a < 0, même question.

**E. Modèles publiés à compléter** (erreurs prévues seulement, `export-question-templates.ts` puis
`update-published-questions.ts` lancé par David ; numéros depuis 0) :

- `2ab49a6f` (0 à 8) : v0 {−p ; −q} (signes), {p} (une seule), {p ; −q} ; v1, v2 {b/a ; d/c} (signe), {−a/b ; −c/d}
  (quotient renversé), {−b ; −d} (a oublié) ; v3, v5 {−b/a} (0 perdu), {0 ; b/a}, {0 ; −a/b} ; v4 signes inversés, second
  facteur fait par différence, −a perdu ; v6 {b/a} (l'opposé oublié), {b²/a²}, {a/b ; −a/b} ; v7 {b/a}, {−a/b}, {−b} ;
  v8 {a ; −b} (signes), {−a}, {b}.
- `24aff7b0` (0 à 2) : v0 sens inversé, x ⩾ ak − a (soustraction au lieu de division), strict et large confondus ; v1
  (a < 0) sens gardé, −k (signe du quotient), strict et large confondus ; v2 sens gardé si a < 0, a/b (quotient renversé),
  b − a.
- `320f5ac7` (0, 1) : l'ordonnée mz lue au lieu de z ; v1 (a < 0) sens recopié de l'inéquation ; v0 sens inversé ; strict et
  large confondus.
- Préparation `c81c5852` (0, 1) : (c + b)/a ; (c − b) × a ; c/a − b.
- Préparation `779ee55a` (0) : (b − a)/(c − d) (signe) ; (a − b)/(c + d) ; (a + b)/(c − d).

Une erreur qui peut valoir la bonne réponse pour un tirage est écartée par une condition ou retirée (générateur qui
énumère les tirages, comme aux chapitres 5 à 7). Lot écrit par moi (14 neufs, générateur Python), un agent
`pedagogy-expert` pour les 5 publiés ; contrôle par script que seuls `expectedErrors` et les specs ajoutées changent.

## Lot écrit (2026-12-14)

- Générateurs : `questions/series-3e-equations.py` → 14 modèles dans `scripts/questions/3-series-equations/` ;
  `questions/series-3e-equations-publies.py` (agent `pedagogy-expert`) → 5 publiés dans
  `scripts/questions/3-series-equations-publies/`, lot `equations-erreurs-3`.
- `question:specs` : 19 importables, aucun avertissement. Aucune erreur ne vaut la bonne réponse : tirages énumérés
  (A1, P1, P2, P3 ; les 5 publiés par leur générateur). Contrôle contre l'export : seuls `expectedErrors` et des specs
  ajoutées changent. Simulations contre la prod : 14 à créer, 0 homonyme ; 5 cibles prêtes.
- Base locale : 14 brouillons (copie) ; aperçus admin (`pnpm voir`, iPhone) de A1, P2, M4 : énoncés, graphique, cases
  et choix rendus, 0 erreur de console.
- **Écarts à la phase 0** :
  - P2 sans figure : deux variations en texte, rectangle de côtés x + a et 2x − b, puis x + a et 3x − b (division par 2 ;
    erreur « division oubliée » à la place de « {−a} »).
  - Cases en ensemble (P1, P2) : `answerKind: 'intervalles'`, comme `2ab49a6f`.
  - Publiés : aucune erreur retirée ; là où une erreur vaut la bonne réponse sur certains tirages, elle bascule par
    `{{if:…}}` sur une erreur écrite avant elle (liste dans la docstring du générateur) ; ordre des erreurs changé dans
    `2ab49a6f` v0, v1, v2, v8 pour le permettre.
- PR #4084 (lot), sans revue de code (données).

## Journal

- 2026-12-14 : relecture validée par David ; simulation de `publier-lot` verte ; générateur du fichier des séries
  écrit et simulé (refus = brouillons seulement). Préparation : `779ee55a` ×2 sur v0–v2 en un seul item.
- 2026-12-14 : `db:migrate` lancé par David ; nœuds et points des 14 brouillons vérifiés en prod. Relecture demandée.

- 2026-12-14 : chapitre retrouvé, 5 points relevés, 12 modèles publiés retenus exportés et lus ; erreurs prévues
  manquantes relevées ; page unique publiée.
- 2026-12-14 : découpage et composition validés (« oui », cinq recommandations) ; phase 0 du lot proposée.
- 2026-12-14 : phase 0 du lot validée (« oui »). Lot écrit (14 neufs ; 5 publiés complétés par un agent), essai
  local, PR #4084 ouverte. Premier `pr:merger` arrêté par un conflit avec `main` (liste des lots) : résolu, relancé.
- 2026-12-14 : #4084 mergée. Worktree de rangement ouvert sur `origin/main`. Création des brouillons et mise à jour
  des publiés demandées à David.
- 2026-12-14 : 14 brouillons créés en prod par David (A1 `fd20acd6`, C1 `54d3f47b`, C2 `e01ccec1`, C3 `2ceb0932`, C4
  `b102a557`, C5 `b9f25c01`, C6 `d3f013a5`, M1 `f5ba9615`, M2 `8c9af3f0`, M3 `bf0a07dc`, M4 `13b63bec`, P1 `380089fb`,
  P2 `f702d75c`, P3 `509369d6`). Migration de rangement générée
  (`20261214200323_questions_3_series_equations_rangement_tags.sql`) ; `migrations-rangement-tags.test.ts` vert avec
  (698 passés), rouge sans (4 échecs). `security-auditor` en cours.
- 2026-12-14 : 5 publiés mis à jour par David (`equations-erreurs-3`, 5/5 relus conformes). `security-auditor` sans
  finding (même SQL que la migration sœur, prod relue : 14 brouillons sans nœud ni tag). PR #4087 ouverte.
- 2026-12-14 : #4087 mergée. `migration list --linked` : 2 en attente, la nôtre et celle de `series-tspe-trigo`
  (mergée) ; `db:migrate` demandé à David.
