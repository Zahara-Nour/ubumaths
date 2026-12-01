# bilan-chapitre — séries « Je vérifie que j'ai compris » dans les chapitres

## Reprendre ici

_Mis à jour le 2026-12-01, après #3560._

- **État** : PR 1 (#3549) et PR 2 (#3555, nom de groupe + partie) mergées ; migrations `20261201090117` et `20261201105031` **jouées en prod** ; code des deux PR **pas en prod** (attend un `deploy:prod` demandé par David)
- **Prochaine action** : **gros lot des modèles à écrire** (≈ 45 : Cours de chaque groupe, Méthodes proba conditionnelle / arbres / espérance, 1 à 2 Problèmes d'espérance, 1SPE-365), démarche `couvrir-niveau` (brouillons en prod, relecture dans `/dev/modeles`, publication) ; en parallèle PR 3 = maîtrise côté élève (phase 0 validée plus bas), puis PR 4 = tableau du prof ; une fois les modèles publiés, préparer pour David la liste exacte des 22 séries à composer depuis le panier
- **En cours** : 48 brouillons en prod, rangés et tagués (migration `20261201130148` jouée le 2026-12-01, vérifiée : 48 nœuds, 48 tags). **En attente de David** : relecture dans `/dev/modeles` — 1re spé (29) https://chiph.re/dev/modeles?statut=draft&noeud=1_SPE~99d61abc-f362-43c1-b745-d3e3da9003dd ; 2de (18) https://chiph.re/dev/modeles?statut=draft&noeud=2~99d61abc-f362-43c1-b745-d3e3da9003dd ; Python (1) https://chiph.re/dev/modeles?statut=draft&noeud=1_SPE~791e7312-fbcd-4fa7-a0c0-54e82300f638 . **Prochaine action** : lire les verdicts en base (`question_template_reviews`, compter 48), corriger les « À revoir » (instantané d'abord), puis `publier-lot.ts` (3 `--dir`) en simulation, publication par David ; ensuite la liste des 22 séries à composer ; en parallèle PR 3 (maîtrise côté élève). Worktree : aucun
- **Pièges en cours** : chapitre et séries d'essai en base LOCALE (« Probabilités conditionnelles (essai) », classe 1SPE 1, `teacher@local.test`), avec groupes, parties et un modèle « Quantifier le hasard (essai) » relié ; le lien de consultation range encore les séries typées dans leur section
- **Worktree / branche** : aucun (PR 2 retirée)
- **Après ce chapitre** : écrire un skill qui refait la démarche pour un autre chapitre (demandé par David le 2026-12-01)

## Décisions de David (2026-12-01)

- Pour chaque chapitre, des séries pour que l'élève vérifie qu'il a compris.
- **Types de série** : Cours, Méthodes, Démonstrations, Algorithmes (Python / Blockly), Applications, Problèmes, Bilan.
  - **Méthodes** = choisir la démarche sans faire le calcul (« On connaît P(A) et P_A(B). Que peut-on calculer ? »).
  - **Problèmes** = modéliser une situation en contexte ; **Applications** = application directe.
  - **Démonstrations** : le programme de 1re spé n'en liste aucune en probabilités → facultatif.
- **Petites séries** : une notion × un type, 5 à 10 questions. Plus un **Bilan** du chapitre, de la taille qu'il faut
  (au moins une question par notion) ; au-delà de ~30 questions, le couper en `Bilan 1`, `Bilan 2`.
- **Nommage** : `niveau · notion · type`, ex. `1re spé · Arbres pondérés · Applications`. Niveau toujours écrit pareil
  (`2de`, `1re spé`, `Tle spé`) ; notion = nom de l'arbre des notions ; type pris dans la liste fixe. Bilan :
  `1re spé · <chapitre> · Bilan`.
- **Forme de série** : Cours → Flash-cards ; Méthodes, Applications, Problèmes, Algorithmes → Saisie ; Bilan → Contrôle blanc.
- Les séries vivent dans « Mon cours », dans le chapitre, publiées / dépubliées comme tout contenu (déjà possible).
- **Retour visuel de maîtrise** par série pour l'élève (à construire) : on juge chaque modèle de la série, pas la
  série (tirée à neuf). Carte grise (pas commencée) / orange (commencée) / verte (tous les modèles réussis), avec
  `●●●●○○ 4 / 6`.

## Découpage des probabilités de 1re spé (validé)

**Chapitre « Probabilités conditionnelles »**

1. Probabilité conditionnelle (tableaux croisés, définition, distinguer P(A∩B), P_A(B), P_B(A)) : Cours, Méthodes, Applications
2. Arbres pondérés et probabilités totales (inversion du conditionnement comprise) : Cours, Méthodes, Applications, Problèmes
3. Indépendance : Cours, Applications (+ Démonstrations facultatif)
4. Épreuves successives, Bernoulli n ⩽ 4 : Applications
5. Monte-Carlo : Algorithmes
6. Bilan

**Chapitre « Variables aléatoires »**

1. Loi d'une variable aléatoire (notations {X = a}, langue naturelle ↔ symboles) : Cours, Applications
2. Espérance (jeu équitable) : Cours, Méthodes, Applications, Problèmes
3. Variance, écart type, linéarité, König-Huygens : Cours, Applications
4. Espérance en Python, simulation d'échantillons : Algorithmes
5. Bilan

## Inventaire des modèles existants (prod, 2026-12-01)

Tous publiés. Ids courts (8 premiers caractères).

| Série                                  | Modèles existants                                                                                                                                                                      | Manque                                              |
| -------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------- |
| Proba conditionnelle · Cours           | aucun                                                                                                                                                                                  | tout                                                |
| Proba conditionnelle · Méthodes        | aucun                                                                                                                                                                                  | tout                                                |
| Proba conditionnelle · Applications    | **2de seulement** : `f3e68e4b` P(A sachant B) tableau, `4016b05c`, `cf548ea1`, `77d6fedc`, `289a085b` P(A∩B) = P(A)×P_A(B), `31096bae` traduire en notations, `94b22887` faux positifs | à voir : réutiliser les 2de ou écrire des 1re spé   |
| Arbres / probas totales · Cours        | `699b1aae` carte de cours, **1re techno**                                                                                                                                              | le reste                                            |
| Arbres / probas totales · Méthodes     | aucun                                                                                                                                                                                  | tout                                                |
| Arbres / probas totales · Applications | `6dd2f133` construire l'arbre, `5ba712bc` formule, `0bcf9fae` retrouver P(A), `e0520082` partition, `69a05f98` probabilité « inverse »                                                 | —                                                   |
| Arbres / probas totales · Problèmes    | `2c116f4d` contrôle qualité, `a9c71276` test de dépistage, `201e64fd` données mélangées                                                                                                | —                                                   |
| Indépendance · Cours                   | aucun                                                                                                                                                                                  | tout                                                |
| Indépendance · Applications            | `21f42c7f`, `ebe7e788` tester, `ab35bb06` tableau d'effectifs, `36010981` réunion                                                                                                      | —                                                   |
| Épreuves successives · Applications    | `fe6f5606`, `82e6baff`, `2f4f4ae0`, `22332630`, `d5780995`, `f2ed0ea0`, `d8c9cb60`, `42bb2d66`, `b535b8fd`, `4bd92a32` marche aléatoire                                                | —                                                   |
| Monte-Carlo · Algorithmes              | `e05ecec7`, `7652fee6`, `a58eb1f2` (Python), `4b209669` (Python)                                                                                                                       | —                                                   |
| Loi · Cours                            | aucun                                                                                                                                                                                  | tout                                                |
| Loi · Applications                     | `97a4df30`, `477016d2`, `9c04693a`, `3bd19f82`, `a362079f`, `448894f3`, `570f91d5`, `97b3a376`, `505ee05a`, `d683e906`, `b83f1392`, `f3addbe3`, `7e9b9b32`                             | —                                                   |
| Espérance · Cours                      | aucun (`a3f92832` interpréter une espérance s'en approche)                                                                                                                             | tout                                                |
| Espérance · Méthodes                   | aucun                                                                                                                                                                                  | tout                                                |
| Espérance · Applications               | `8354a0e7`, `6fbc355c`, `eafd17a1`, `0417223e` linéarité                                                                                                                               | —                                                   |
| Espérance · Problèmes                  | `0718f490` jeu favorable, `ad555cb1` mise équitable                                                                                                                                    | un ou deux de plus                                  |
| Variance… · Cours                      | aucun                                                                                                                                                                                  | tout                                                |
| Variance… · Applications               | `2af6296f`, `fba01378`, `58c55bba` König-Huygens, `bad86bec`, `35ad8891`, `69b52906`                                                                                                   | —                                                   |
| Python / simulation · Algorithmes      | `f526526e` et `bc59d5ce` (espérance, doublon ?), `5f74d207` et `40caf131` (variance, doublon ?), `006fce09` écart moyenne / espérance                                                  | 1SPE-365 (N échantillons, écart ⩽ 2σ/√n) : 0 modèle |

**Bilan** : les applications sont couvertes. Il manque surtout les **Cours** (une seule carte, en 1re techno) et
**toutes les Méthodes**.

## Réponses de David (2026-12-01)

1. Un modèle est réussi après **deux réussites de suite**.
2. L'auto-évaluation des flash-cards **compte**.
3. Le prof voit-il la maîtrise ? → recommandation donnée (voir questions ouvertes), en attente.
4. **Bloc à part** « Je vérifie que j'ai compris », groupé par notion (à coder).
5. Terme : **type de série**.
6. Pour composer les séries, on peut prendre des modèles **des programmes des années antérieures** s'ils sont adaptés.

Validé ensuite par David (2026-12-01) : **le prof voit aussi** (tableau élèves × séries dans le chapitre) ;
réussites comptées **d'où qu'elles viennent** ; **deux jours différents**.

## Phase 0 — comportements (validés par David le 2026-12-01)

Règle de maîtrise d'un modèle, pour un élève : on garde sa **dernière réponse de chaque jour** (heure de Paris) ; le
modèle est **réussi** si, sur les **deux derniers jours** où il y a répondu, cette dernière réponse était juste. Toute
réponse compte (série, travail libre, révision, contrôle ; « Réussi » des flash-cards compris).

Élève, nominal :

- E1. Dans son chapitre, un bloc « Je vérifie que j'ai compris », à part des sections ; il n'y voit que les séries
  publiées.
- E2. Séries groupées par notion (ordre des notions choisi par le prof) ; dans une notion, ordre fixe : Cours,
  Méthodes, Démonstrations, Algorithmes, Applications, Problèmes ; le Bilan en dernier.
- E3. Chaque carte : le type, un rond par modèle (plein = réussi), « 4 / 6 », couleur grise / orange / verte.
- E4. Clic sur la carte → la série se lance dans sa forme, comme aujourd'hui.

Élève, cas limites :

- L1. Série modifiée par le prof → la maîtrise se calcule sur la composition actuelle.
- L2. Un modèle répété dans la série ne compte qu'une fois.
- L3. Série de plus de 12 modèles (bilan) → une barre au lieu des ronds.
- L4. Lien de consultation sans compte → le bloc s'affiche, sans maîtrise.
- L5. Une série rattachée sans notion ni type (les séries d'avant) reste dans sa section, comme aujourd'hui.

Prof :

- P1. Dans le chapitre, un tableau : une ligne par élève actif de la classe, une colonne par série publiée du bloc,
  case de la couleur de l'élève ; le mode test s'applique (élèves de test ou vrais).
- P2. Au rattachement, le prof choisit la notion et le type de série.

Erreur :

- X1. Les réponses ne se lisent pas → le bloc s'affiche sans maîtrise, avec « Progression indisponible ».

Accès : aucun nouveau (le prof lit déjà les réponses de ses élèves ; un élève, les siennes seules).

Découpage proposé : PR 1 = notion et type de série + bloc élève (sans maîtrise) ; PR 2 = maîtrise côté élève ;
PR 3 = tableau du prof.

Questions de phase 0 :

- Où ranger la notion et le type ? Sur la série elle-même (proposé), ou seulement au rattachement au chapitre.
- La forme **Saisie** n'est pas proposée au rattachement aujourd'hui (Flash-cards et Contrôle blanc seulement) :
  l'ajouter (proposé, puisque Applications → Saisie).
- Place du bloc dans le chapitre : en bas, après les sections (proposé), ou en haut.

Réponses de David (2026-12-01) : tout validé.

- Notion et type de série **sur la série**, **facultatifs tous les deux**, sans obligation hors chapitre ; modifiables
  plus tard. Série avec type sans notion → groupe « Plusieurs notions » juste avant le Bilan ; Bilan sans notion ;
  série sans type → hors du bloc, dans sa section comme aujourd'hui. Titre proposé à partir des deux choix.
- Forme **Saisie** ajoutée au rattachement.
- Bloc **en bas** du chapitre, après les sections.

## Nom de groupe (décision de David, 2026-12-01)

Le découpage ne colle pas à l'arbre (point 2 = trois sous-notions ; point 1 = la notion « Probabilités
conditionnelles » entière, sans sous-notion à lui). David choisit la **solution B** : un **nom de groupe**
facultatif sur la série, écrit par le prof ; rempli, le bloc range la série sous ce nom ; vide, sous le nom
de la notion. Deux séries vont ensemble si leur nom de groupe est identique ; le champ propose les noms déjà
utilisés. La notion de l'arbre reste (rangement, suite). Petite PR : une colonne facultative, le champ dans
les deux formulaires, le bloc groupe par nom de groupe puis par notion. Phase 0 à écrire.

## Un chapitre, des parties, le tableau final (décisions de David, 2026-12-01)

- **Un seul chapitre** : « Quantifier le hasard - les probabilités » (1SPE 1 et 1SPE 2, reliés au même modèle de
  chapitre : rattacher les séries **au modèle**). Le découpage en deux « chapitres » devient deux **parties** du bloc.
- **Partie** : champ **libre facultatif** sur la série (David préfère pouvoir choisir le nom). Vide → la partie est
  la notion de l'arbre de la série (la notion elle-même, ou la notion au-dessus de sa sous-notion).
- **Bilan partiel** : une série Bilan appartient à sa partie et se place à sa fin. Sans partie : bilan du chapitre.
- **Règle de rangement dans l'arbre** : la plus petite notion qui contient tout ce que couvre la série (une
  sous-notion → elle ; plusieurs sous-notions d'une notion → la notion ; rien de commun → aucune).
- **Titre** : `niveau · nom du groupe · type` ; bilan : `niveau · partie · Bilan`. Niveau = « 1ère Spé » (nom court
  du site).

Tableau final (partie · groupe · rangement · types) :

- Probabilités conditionnelles · Probabilité conditionnelle · notion Probabilités conditionnelles · Cours, Méthodes, Applications
- Probabilités conditionnelles · Arbres pondérés et probabilités totales · notion Probabilités conditionnelles · Cours, Méthodes, Applications, Problèmes
- Probabilités conditionnelles · Indépendance · sous-notion indépendance · Cours, Applications (+ Démonstrations en option)
- Probabilités conditionnelles · Épreuves successives · sous-notion épreuves indépendantes successives · Applications
- Probabilités conditionnelles · Monte-Carlo · notion Probabilités conditionnelles · Algorithmes
- Probabilités conditionnelles · (bilan) · notion Probabilités conditionnelles · Bilan
- Variables aléatoires · Loi d'une variable aléatoire · sous-notion loi d'une variable aléatoire · Cours, Applications
- Variables aléatoires · Espérance · sous-notion espérance · Cours, Méthodes, Applications, Problèmes
- Variables aléatoires · Variance et écart type · sous-notion variance et écart-type · Cours, Applications
- Variables aléatoires · Python et simulation · notion Variables aléatoires · Algorithmes
- Variables aléatoires · (bilan) · notion Variables aléatoires · Bilan

Soit 22 séries (23 avec la démonstration).

## PR 2 — nom de groupe et partie : phase 0 (validée par David le 2026-12-01)

Deux champs libres facultatifs sur la série, « Nom du groupe » et « Partie » (80 caractères au plus, espaces en
trop retirés), avec les noms déjà utilisés par le prof proposés à la saisie. Accès : aucun nouveau.

- N1. Groupe d'une série = son nom de groupe, sinon le nom de sa notion ou sous-notion, sinon « Plusieurs notions ».
- N2. Partie d'une série = sa partie, sinon sa notion (niveau notion), sinon aucune.
- N3. Parties dans l'ordre d'apparition dans le plan ; dans une partie, groupes dans l'ordre d'apparition, types
  dans l'ordre de la liste ; le bilan de la partie en dernier. Séries sans partie après les parties ; bilan sans
  partie tout à la fin (« Bilan du chapitre »).
- N4. Titres de partie affichés seulement à partir de deux parties.
- N5. Titre proposé : `niveau · groupe · type` (groupe : nom de groupe, sinon notion) ; bilan : `niveau · partie · Bilan`.
- L1. Deux noms identiques à la casse près ou aux espaces près = le même groupe (même partie).
- L2. Deux bilans dans une même partie : deux tuiles, chacune avec son titre en infobulle (cas non prévu, pas bloqué).
- L3. Séries rattachées par un modèle de chapitre : même bloc (vérifié à l'écran dans cette PR).

## PR 2 — avancement (2026-12-01)

- Migration `20261201105031_serie_groupe_et_partie.sql` : `series.group_name`, `series.part_name`
  (non vides, 80 caractères au plus), additive, rollback en commentaire. Test d'intégration
  `tests/integration/serie-groupe-et-partie.test.ts` : **rouge sans la migration (7/7), vert avec**.
- Rangement `buildCheckBlock` → `CheckPart[]` ; notion parente relue (`readNotions`) ; titres de
  partie à partir de deux parties ; bilan de partie « Bilan », bilan sans partie « Bilan du chapitre ».
- Saisie : `SeriesPlacementFields` (datalist des noms déjà utilisés, `listPlacementNames`) dans le
  panier et l'éditeur ; titre proposé N5.
- Vu à l'écran (`pnpm voir`, base locale) : deux parties, groupes, bilan de partie, L1 (partie en
  minuscules fusionnée), L3 (série reliée par un modèle), formulaire du prof.
- Revues : `code-reviewer` (aucun bloquant ; saut h2 → h4 corrigé, parente vérifiée `kind = notion`,
  noms triés par date) ; `security-auditor` (aucun finding bloquant, aucun accès gagné ni perdu ;
  borne de la chaîne brute ajoutée).
- `db:migrate` : conditions (1) question d'accès tranchée (« aucun nouveau », phase 0) ; (2) rouge
  vérifié ; (3) audit sans bloquant ; (4) additive + rollback → **jouée en prod le 2026-12-01** (`db push --include-all`, une migration
  plus récente d'une autre session était déjà en prod ; essai à blanc d'abord).

## Composition des séries : proposition (2026-12-01)

Page à cocher publiée (lien dans « Reprendre ici »), générée par `scripts/questions/page-a-cocher.ts` puis
réarrangée par série (script jetable du scratchpad). Points saillants de la proposition — **validée en bloc par David le 2026-12-01** (« je valide toutes tes recos » : Loi · Applications garde ses 11 modèles, non coupée) :

- les « doublons » Python de l'inventaire **n'en sont pas** : `bc59d5ce` / `40caf131` = faire tourner,
  compléter ; `f526526e` / `5f74d207` = écrire la fonction (progression lire → écrire) ; idem Monte-Carlo ;
- « À savoir » à choix déplacés en **Cours** : `21f42c7f` (indépendance), `fba01378` (variance),
  `3bd19f82` / `9c04693a` (phrase ↔ notation) ;
- « Probabilité conditionnelle · Applications » = les 6 modèles de 2de ; `31096bae` (notations) en Cours ;
- Loi · Applications garde 11 modèles (question posée : la couper en deux ?) ;
- bilans de partie : 9 modèles déjà retenus chacun, rien à écrire ;
- à écrire (≈ 45 modèles) : Cours de chaque groupe, Méthodes (proba conditionnelle, arbres, espérance),
  1 à 2 Problèmes d'espérance, 1 modèle pour 1SPE-365.

## Lot des modèles : phase 0 (validée par David le 2026-12-01, « je valide »)

46 modèles neufs, en brouillon, `grades: 1_SPE`. Un point par modèle (le cours de la probabilité
conditionnelle est au programme de **2de** : points 2-3xx, rangés sous la notion Probabilités
conditionnelles ou sa sous-notion). Formes : **Cours** = questions de cours (marqueur « question de
cours ») en choix, vrai/faux ou petite case, quelques cartes à retourner ; **Méthodes** = choix de la
démarche (choix, ou étapes à ranger), jamais de calcul ; **Problèmes** = cases. Chaque variation a un
coup de pouce ; chaque case d'écriture mathématique, ses erreurs prévues (3 visées).
Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof comme
tout brouillon).

**A. Probabilité conditionnelle · Cours** (+ `31096bae` déjà retenu → 7)

1. Définition de $P_A(B)$ : la formule $\frac{P(A\cap B)}{P(A)}$ parmi 4 ; condition $P(A)\neq0$ ; carte « énonce la définition » — 2-390
2. « Et », « parmi », « sachant » : distinguer $P(A\cap B)$, $P_A(B)$, $P_B(A)$ d'après une phrase — 2-400
3. Tableau croisé d'effectifs : quelle division donne $P_A(B)$ (effectif de $A\cap B$ sur effectif de $A$, pas sur le total ni sur $B$) — 2-396
4. Formule du produit : $P(A\cap B)=P(A)\times P_A(B)=P(B)\times P_B(A)$ (choix, vrai/faux) — 2-390
5. Vrai ou faux : $P_A(B)=P_B(A)$ ? $0\le P_A(B)\le1$ ; $P_A(A)=1$ — 2-390
6. Contraire sous condition : $P_A(\overline B)=1-P_A(B)$ (choix + case avec un nombre) — 2-390

**B. Arbres pondérés et probabilités totales · Cours** (+ `699b1aae` → 6)

1. Ce que porte une branche du 2e niveau : $P_A(B)$ (pas $P(A\cap B)$ ni $P(B)$) — 2-398
2. Règle du nœud : les branches issues d'un même nœud ont pour somme 1 (vrai/faux + compléter une branche) — 2-398
3. Un chemin = produit des probabilités = $P(A\cap B)$, sur un arbre dessiné — 2-399
4. Partition de l'univers : définition ; « coche les partitions » avec un dé — 1SPE-337
5. Inversion : $P_B(A)=\frac{P(A\cap B)}{P(B)}$, ce que l'arbre ne donne pas directement — 2-400

**C. Indépendance · Cours** (+ `21f42c7f` → 5)

1. Indépendants ≠ incompatibles (vrai/faux, cas $P(A)$, $P(B)$ non nuls) — 1SPE-336
2. En mots : « savoir que $A$ est réalisé ne change pas la probabilité de $B$ » ↔ $P_A(B)=P(B)$ — 1SPE-336
3. $A$, $B$ indépendants ⟹ $\overline A$ et $B$ indépendants (vrai/faux, choix) — 1SPE-336
4. Comment justifier l'indépendance : comparer $P(A\cap B)$ et $P(A)\times P(B)$ ; sur un arbre, mêmes probabilités de $B$ après $A$ et après $\overline A$ — 1SPE-424

**D. Loi d'une variable aléatoire · Cours** (+ `3bd19f82`, `9c04693a` → 6)

1. Une variable aléatoire associe un nombre réel à chaque issue (choix) — 1SPE-347
2. Somme des probabilités d'une loi = 1 (vrai/faux + probabilité manquante) — 1SPE-348
3. $P(X\le a)$ = somme des $P(X=x_i)$, $x_i\le a$ ; $P(X>a)=1-P(X\le a)$ — 1SPE-428
4. Valeurs possibles d'une variable dans une situation (nombre de Pile en 3 lancers → $\{0;1;2;3\}$) — 1SPE-354

**E. Espérance · Cours** (6)

1. Formule $E(X)=\sum x_i\,P(X=x_i)$ (choix) ; carte « énonce la définition » — 1SPE-349
2. Vrai ou faux : $E(X)$ est une valeur prise par $X$ ? $E(X)$ est entre la plus petite et la plus grande valeur — 1SPE-349
3. Linéarité : $E(aX+b)=aE(X)+b$ (choix + case) — 1SPE-351
4. Jeu équitable ⟺ $E(G)=0$ ; favorable ⟺ $E(G)>0$ — 1SPE-358
5. Gain algébrique : $G=X-m$ donc $E(G)=E(X)-m$ — 1SPE-358
6. Unité et sens : $E(X)$ s'exprime dans l'unité de $X$, moyenne sur un grand nombre de répétitions — 1SPE-349

**F. Variance et écart type · Cours** (+ `fba01378` → 5)

1. König-Huygens : $V(X)=E(X^2)-E(X)^2$ (choix, vrai/faux sur $E(X^2)$ et $E(X)^2$) — 1SPE-352
2. $V(aX+b)=a^2V(X)$, $\sigma(aX+b)=|a|\,\sigma(X)$ — 1SPE-350
3. Vrai ou faux : $V(X)\ge0$ ; $\sigma$ dans l'unité de $X$ ; $V(X)=0$ quand $X$ est constante — 1SPE-350
4. Deux lois de même espérance : laquelle a le plus grand écart type (lecture, sans calcul) — 1SPE-350

**G. Probabilité conditionnelle · Méthodes** (5)

1. On connaît $P(A)$ et $P(A\cap B)$ : que peut-on calculer directement ? — 2-390
2. On connaît $P(A)$ et $P_A(B)$ : que peut-on calculer, et par quelle opération ? — 2-390
3. Tableau croisé : « parmi les … » → quelle case diviser par quelle autre — 2-396
4. Énoncé en contexte : quelle probabilité est demandée ($P_A(B)$, $P_B(A)$, $P(A\cap B)$) — 2-400
5. « 30 % des $A$ sont $B$ » : c'est $P_A(B)$, pas $P(A\cap B)$ — 2-395

**H. Arbres pondérés et probabilités totales · Méthodes** (5)

1. D'un énoncé à l'arbre : quel évènement au premier niveau — 2-393
2. Pour $P(B)$ quand $B$ dépend de $A$ : probabilités totales (pas $P_A(B)+P_{\overline A}(B)$) — 1SPE-340
3. Calculer $P_B(A)$ : remets les étapes dans l'ordre ($P(A\cap B)$, $P(B)$ par probabilités totales, quotient) — 2-400
4. Quels chemins additionner pour $P(\overline B)$ (coche, arbre dessiné) — 1SPE-421
5. On connaît $P(A)$, $P_A(B)$ et $P(B)$ : ce qu'on peut retrouver ($P_{\overline A}(B)$) et avec quelle formule — 1SPE-340

**I. Espérance · Méthodes** (4)

1. Un jeu est-il favorable ? On calcule $E(G)$ et on le compare à $0$ — 1SPE-358
2. Mise équitable : écrire $E(G)$ en fonction de $m$, résoudre $E(G)=0$ — 1SPE-358
3. Calculer une espérance : remets les étapes (valeurs, probabilités, loi, somme) — 1SPE-356
4. On connaît $E(X)$ et $Y=aX+b$ : linéarité plutôt que la loi de $Y$ — 1SPE-351

**J. Espérance · Problèmes** (2) — 1SPE-358

1. Extension de garantie : prix du contrat, probabilité de panne, coût de réparation → bénéfice moyen par contrat (case) ; variation : prix minimal pour ne pas perdre d'argent
2. Jeu en deux tirages sans remise (arbre) : loi du gain, $E(G)$, le jeu est-il favorable ?

**K. Python et simulation · Algorithmes** (1) — 1SPE-365

1. $N$ échantillons de taille $n$ : (a) lire un programme qui compte les échantillons dont la moyenne $m$ vérifie $|m-\mu|\le\frac{2\sigma}{\sqrt n}$, que renvoie-t-il ; (b) écrire `est_proche(m, mu, sigma, n)` (bloc Python à écrire, essais fixes) ; (c) interpréter une proportion trouvée (≈ 0,95)

Total : 29 Cours, 14 Méthodes, 2 Problèmes, 1 Algorithmes = **46**.

## Lot des modèles : écriture (2026-12-01)

- Scripts `docs/wip/questions/bilan-chapitre-{cours-probas,cours-va,methodes}.py` → `scripts/questions/1spe-bilan-chapitre-{cours-probas,cours-va,methodes}/` : 16 + 15 + 17 = **48** modèles.
- Écarts à la phase 0 : la carte « énonce la définition » de A1 et de E1 devient un modèle à part (A1b, E1b) : `courseCard` vaut pour tout le modèle et le rend non évaluable. D2 n'a que 2 erreurs prévues (pas de troisième vraie erreur).
- Pièges : variable `e` interdite (Euler) ; messages d'erreur sans `P(A)` ni `E(Y)` (réécrits à la résolution) ; choix multiple incomplet = « forme non optimale », pas faux ; dans un bloc ```python, jamais `{{eval:…}}` (rend `\dfrac{1}{5}` dans le code) : écrire `0.{{p}}`.
- Vérifié : `create-questions` en simulation 48 verts ; sonde des formules 0 problème ; créés en base locale (copie des fichiers) et rendus dans `/dev/modeles` (A1b, A6, B3, D3, F4, H3, H4, J2, K1), 0 erreur de console.

## Lot des modèles : prod (2026-12-01)

- David a créé les 48 brouillons (`create-questions --publier`, 3 dossiers) ; ids commités.
- `migration-rangement.ts` a refusé le lot : un point doit être d'un niveau du modèle (il lit les niveaux **en base**). Décision de David : les **18** modèles à point de 2de (A1–A6, A1b, B1–B3, B5, G1–G5, H1, H3) passent au **niveau 2de seul** (contenu du programme de 2de ; une série de 1re spé peut prendre un modèle de 2de). Fichiers changés, David a lancé `--mettre-a-jour` (seuls les niveaux changeaient).
- Piège pour la phase 0 d'un prochain chapitre : un point d'un autre niveau impose ce niveau au modèle.
