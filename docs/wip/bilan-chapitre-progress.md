# bilan-chapitre — séries « Je vérifie que j'ai compris » dans les chapitres

## Reprendre ici

_Mis à jour le 2026-12-01, après #3584._

- **État** : 22 séries de 1re spé en prod (modèle + 1SPE 1 / 1SPE 2) ; #3584 mergée : l'éditeur du chapitre et du modèle range les séries typées dans une zone « Je vérifie que j'ai compris » (pas encore en prod : au prochain `deploy:prod`, demandé par David seul). À côté : #3581 (admin, classes archivées ; migration jouée) et #3583 (corpus de complexité découpé) mergées
- **Prochaine action** : écrire le skill qui refait la démarche pour un autre chapitre (découpage, modèles manquants, composition, fichier, script) ; puis verser le chantier (`docs/systeme/`) et archiver ce journal
- **En attente de David** : rien
- **Pièges en cours** : base LOCALE : 22 séries d'essai dans « Quantifier le hasard (essai) » (modèle `d305a879…`) ; le fichier `scripts/series/chapitres/1_SPE-quantifier-le-hasard.json` porte `base` = la prod : un essai local se fait sur une copie sans ids
- **Worktree / branche** : aucun (le skill se fait dans un worktree neuf)

---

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

## Lot des modèles : publication (2026-12-01)

- Relecture validée par David dans la conversation (« je valide la relecture des brouillons ») ; aucun verdict en base (`question_template_reviews` vide pour les 48).
- David a lancé `publier-lot.ts --publier` sur les 3 dossiers ; vérifié en prod : **48 publiés**.
- Piège : `pnpm -s` refusé ici (« unexpected argument »), écrire `pnpm tsx …`.

## Les 22 séries à composer (2026-12-01)

Depuis la composition validée (page à cocher) et les 48 modèles neufs. Chapitre : « Quantifier le hasard - les probabilités », séries rattachées **au modèle de chapitre**. Titre = `1ère Spé · groupe · type`. Les champs notion, type, groupe et partie sont ceux des PR #3549 et #3555 : **pas en prod tant que `deploy:prod` n’est pas fait**.

1. **1ère Spé · Probabilité conditionnelle · Cours** — 8 modèles
   groupe « Probabilité conditionnelle » · partie « Probabilités conditionnelles » · rangement : notion Probabilités conditionnelles · type Cours · Flash-cards
   - Traduire un énoncé en notations de probabilités
   - Cours : définition de la probabilité conditionnelle _(neuf)_
   - Cours : énoncer la définition de la probabilité conditionnelle _(neuf)_
   - Cours : « et », « parmi », « sachant » _(neuf)_
   - Cours : probabilité conditionnelle dans un tableau croisé _(neuf)_
   - Cours : formule du produit _(neuf)_
   - Cours : vrai ou faux sur la probabilité conditionnelle _(neuf)_
   - Cours : probabilité du contraire sachant A _(neuf)_
2. **1ère Spé · Probabilité conditionnelle · Méthodes** — 5 modèles
   groupe « Probabilité conditionnelle » · partie « Probabilités conditionnelles » · rangement : notion Probabilités conditionnelles · type Méthodes · Saisie
   - Méthode : que calculer avec P(A) et P(A ∩ B) ? _(neuf)_
   - Méthode : que calculer avec P(A) et P_A(B) ? _(neuf)_
   - Méthode : dans un tableau croisé, quelle division ? _(neuf)_
   - Méthode : quelle probabilité est demandée ? _(neuf)_
   - Méthode : un pourcentage, quelle probabilité ? _(neuf)_
3. **1ère Spé · Probabilité conditionnelle · Applications** — 6 modèles
   groupe « Probabilité conditionnelle » · partie « Probabilités conditionnelles » · rangement : notion Probabilités conditionnelles · type Applications · Saisie
   - Tableau croisé : probabilité de A sachant B
   - Tableau croisé : probabilités conditionnelles sachant A
   - Tableau croisé : intersection et probabilité d'un événement
   - Parmi les… : modéliser un tableau croisé ou un sondage
   - Probabilité conditionnelle et intersection : P(A ∩ B) = P(A) × P_A(B)
   - Faux positifs : P_M(T) ou P_T(M)
4. **1ère Spé · Arbres pondérés et probabilités totales · Cours** — 6 modèles
   groupe « Arbres pondérés et probabilités totales » · partie « Probabilités conditionnelles » · rangement : notion Probabilités conditionnelles · type Cours · Flash-cards
   - Cours : formule des probabilités totales
   - Cours : ce que porte une branche d'un arbre pondéré _(neuf)_
   - Cours : la règle du nœud dans un arbre pondéré _(neuf)_
   - Cours : probabilité d'un chemin dans un arbre pondéré _(neuf)_
   - Cours : partition de l'univers _(neuf)_
   - Cours : inverser le conditionnement _(neuf)_
5. **1ère Spé · Arbres pondérés et probabilités totales · Méthodes** — 5 modèles
   groupe « Arbres pondérés et probabilités totales » · partie « Probabilités conditionnelles » · rangement : notion Probabilités conditionnelles · type Méthodes · Saisie
   - Méthode : d'un énoncé à l'arbre, quel premier niveau ? _(neuf)_
   - Méthode : quand utiliser les probabilités totales ? _(neuf)_
   - Méthode : calculer une probabilité « inverse » (étapes) _(neuf)_
   - Méthode : quels chemins additionner ? _(neuf)_
   - Méthode : avec trois probabilités, que peut-on retrouver ? _(neuf)_
6. **1ère Spé · Arbres pondérés et probabilités totales · Applications** — 5 modèles
   groupe « Arbres pondérés et probabilités totales » · partie « Probabilités conditionnelles » · rangement : notion Probabilités conditionnelles · type Applications · Saisie
   - Construire un arbre pondéré à partir d'un énoncé
   - Formule des probabilités totales
   - Partition de l'univers
   - Probabilité « inverse » à partir d'un arbre
   - Retrouver P(A) par la formule des probabilités totales
7. **1ère Spé · Arbres pondérés et probabilités totales · Problèmes** — 3 modèles
   groupe « Arbres pondérés et probabilités totales » · partie « Probabilités conditionnelles » · rangement : notion Probabilités conditionnelles · type Problèmes · Saisie
   - Contrôle qualité : d'où vient la pièce défectueuse ?
   - Test de dépistage
   - Problème à données mélangées : retrouver P_A(B), puis P(B), puis inverser
8. **1ère Spé · Indépendance · Cours** — 5 modèles
   groupe « Indépendance » · partie « Probabilités conditionnelles » · rangement : sous-notion indépendance · type Cours · Flash-cards
   - Indépendance de deux événements
   - Cours : indépendants ou incompatibles ? _(neuf)_
   - Cours : l'indépendance en mots _(neuf)_
   - Cours : indépendance et évènements contraires _(neuf)_
   - Cours : comment justifier que deux évènements sont indépendants _(neuf)_
9. **1ère Spé · Indépendance · Applications** — 3 modèles
   groupe « Indépendance » · partie « Probabilités conditionnelles » · rangement : sous-notion indépendance · type Applications · Saisie
   - Tester l'indépendance de deux événements
   - Indépendance lue sur un tableau d'effectifs
   - Probabilité d'une réunion d'événements indépendants
10. **1ère Spé · Épreuves successives · Applications** — 10 modèles
    groupe « Épreuves successives » · partie « Probabilités conditionnelles » · rangement : sous-notion épreuves indépendantes successives · type Applications · Saisie

- Compléter l'arbre de deux épreuves
- Probabilité lue sur l'arbre
- Compléter le tableau de deux épreuves
- Probabilité lue sur le tableau
- Deux épreuves indépendantes : « au moins une fois »
- Succession de plusieurs épreuves indépendantes
- Répéter une épreuve de Bernoulli
- Arbre de trois épreuves de Bernoulli
- Probabilités d'une répétition (n ⩽ 4)
- Marche aléatoire sur une droite graduée

11. **1ère Spé · Monte-Carlo · Algorithmes** — 4 modèles
    groupe « Monte-Carlo » · partie « Probabilités conditionnelles » · rangement : notion Probabilités conditionnelles · type Algorithmes · Saisie

- Estimation de π par Monte-Carlo
- Estimer π par la méthode de Monte-Carlo en Python
- Aire sous la parabole par Monte-Carlo
- Estimer une aire sous une parabole par Monte-Carlo en Python

12. **1ère Spé · Probabilités conditionnelles · Bilan** — 9 modèles
    partie « Probabilités conditionnelles » · rangement : notion Probabilités conditionnelles · type Bilan · Contrôle blanc

- Probabilité conditionnelle et intersection : P(A ∩ B) = P(A) × P_A(B)
- Faux positifs : P_M(T) ou P_T(M)
- Formule des probabilités totales
- Probabilité « inverse » à partir d'un arbre
- Test de dépistage
- Tester l'indépendance de deux événements
- Probabilité d'une réunion d'événements indépendants
- Deux épreuves indépendantes : « au moins une fois »
- Probabilités d'une répétition (n ⩽ 4)

13. **1ère Spé · Loi d’une variable aléatoire · Cours** — 6 modèles
    groupe « Loi d’une variable aléatoire » · partie « Variables aléatoires » · rangement : sous-notion loi d’une variable aléatoire · type Cours · Flash-cards

- De la phrase à la notation
- De la notation à la phrase
- Cours : qu'est-ce qu'une variable aléatoire ? _(neuf)_
- Cours : la somme des probabilités d'une loi vaut 1 _(neuf)_
- Cours : calculer P(X ⩽ a) et P(X > a) _(neuf)_
- Cours : valeurs possibles d'une variable aléatoire _(neuf)_

14. **1ère Spé · Loi d’une variable aléatoire · Applications** — 11 modèles
    groupe « Loi d’une variable aléatoire » · partie « Variables aléatoires » · rangement : sous-notion loi d’une variable aléatoire · type Applications · Saisie

- Valeurs possibles d'une variable aléatoire
- Image d'une issue par une variable aléatoire
- Événements {X = a} et {X ⩽ a}
- Probabilité d'une valeur de X à partir d'un énoncé
- Déterminer la loi de X : tableau à compléter
- Probabilités de la loi de X à partir d'un arbre pondéré
- Lire une probabilité dans le tableau de la loi
- Probabilité d'un événement du type X ≥ a, X < a ou a ≤ X ≤ b
- Compléter une loi : une probabilité manquante
- Compléter une loi : deux probabilités manquantes liées
- Compléter une loi : trouver le paramètre p

15. **1ère Spé · Espérance · Cours** — 8 modèles
    groupe « Espérance » · partie « Variables aléatoires » · rangement : sous-notion espérance · type Cours · Flash-cards

- Interpréter une espérance
- Cours : formule de l'espérance _(neuf)_
- Cours : définition de l'espérance (carte) _(neuf)_
- Cours : vrai ou faux sur l'espérance _(neuf)_
- Cours : linéarité de l'espérance _(neuf)_
- Cours : jeu équitable, favorable ou défavorable _(neuf)_
- Cours : espérance du gain algébrique _(neuf)_
- Cours : unité et sens de l'espérance _(neuf)_

16. **1ère Spé · Espérance · Méthodes** — 4 modèles
    groupe « Espérance » · partie « Variables aléatoires » · rangement : sous-notion espérance · type Méthodes · Saisie

- Méthode : un jeu est-il favorable ? _(neuf)_
- Méthode : trouver la mise qui rend un jeu équitable _(neuf)_
- Méthode : calculer une espérance (étapes) _(neuf)_
- Méthode : espérance de aX + b, sans la loi _(neuf)_

17. **1ère Spé · Espérance · Applications** — 4 modèles
    groupe « Espérance » · partie « Variables aléatoires » · rangement : sous-notion espérance · type Applications · Saisie

- Espérance à partir de la loi
- Espérance à partir d'un énoncé
- Gain algébrique moyen
- Linéarité de l'espérance

18. **1ère Spé · Espérance · Problèmes** — 4 modèles
    groupe « Espérance » · partie « Variables aléatoires » · rangement : sous-notion espérance · type Problèmes · Saisie

- Jeu favorable, équitable ou défavorable
- Mise rendant un jeu équitable
- Problème : rentabilité d'une extension de garantie _(neuf)_
- Problème : jeu en deux tirages sans remise _(neuf)_

19. **1ère Spé · Variance et écart type · Cours** — 5 modèles
    groupe « Variance et écart type » · partie « Variables aléatoires » · rangement : sous-notion variance et écart-type · type Cours · Flash-cards

- Variance et écart type
- Cours : formule de König-Huygens _(neuf)_
- Cours : variance et écart type de aX + b _(neuf)_
- Cours : vrai ou faux sur la variance et l'écart type _(neuf)_
- Cours : comparer la dispersion de deux lois _(neuf)_

20. **1ère Spé · Variance et écart type · Applications** — 5 modèles
    groupe « Variance et écart type » · partie « Variables aléatoires » · rangement : sous-notion variance et écart-type · type Applications · Saisie

- Variance à partir de la loi
- Variance par la formule de König-Huygens
- Écart-type : valeur exacte
- Écart-type : valeur arrondie
- Étudier la fonction x ↦ E((X − x)²)

21. **1ère Spé · Python et simulation · Algorithmes** — 6 modèles
    groupe « Python et simulation » · partie « Variables aléatoires » · rangement : notion Variables aléatoires · type Algorithmes · Saisie

- Espérance avec Python
- Programmer le calcul d'une espérance en Python
- Variance et écart type avec Python
- Programmer le calcul d'une variance et d'un écart type en Python
- Écart entre la moyenne d'un échantillon et l'espérance
- Simuler N échantillons : moyenne à moins de 2σ/√n de l'espérance _(neuf)_

22. **1ère Spé · Variables aléatoires · Bilan** — 9 modèles
    partie « Variables aléatoires » · rangement : notion Variables aléatoires · type Bilan · Contrôle blanc

- Déterminer la loi de X : tableau à compléter
- Probabilité d'un événement du type X ≥ a, X < a ou a ≤ X ≤ b
- Compléter une loi : trouver le paramètre p
- Espérance à partir d'un énoncé
- Linéarité de l'espérance
- Jeu favorable, équitable ou défavorable
- Variance à partir de la loi
- Variance par la formule de König-Huygens
- Écart-type : valeur arrondie

## PR 3 — maîtrise côté élève : phase 0 (validée par David le 2026-12-01, « je te suis »)

Worktree `ubumaths-wt-bilan-chapitre-maitrise`, branche `feat/bilan-chapitre-maitrise`. Les réponses lues sont
celles de la table des réponses de l'élève (toutes les sources : série, travail libre, révision, contrôle,
« Réussi » des flash-cards). Aucune migration, aucun accès nouveau : l'élève lit déjà ses propres réponses.

Règle (validée) : pour chaque modèle, on garde la dernière réponse de chaque jour (heure de Paris) ; réussi si
c'est juste sur les deux derniers jours où il a répondu.

- M1. Carte grise : aucune réponse à aucun modèle de la série. Orange : au moins une réponse, pas tous réussis.
  Verte : tous réussis.
- M2. Ronds : les pleins d'abord (`●●●●○○ 4 / 6`), pas dans l'ordre des modèles de la série.
- M3. Un modèle réussi ailleurs (autre série, travail libre) compte dans toutes les séries qui le contiennent.
- M4. Plus de 12 modèles différents → une barre remplie à 4/6, avec « 4 / 6 ».
- M5. Réponses illisibles → cartes sans couleur ni ronds, et « Progression indisponible » sous le titre du bloc.

Questions :

- Q1. Le lien de consultation (sans compte) range encore les séries typées dans leur section. Y amener le bloc
  demande de changer la fonction de base qui sert ce lien (migration). Proposé : PR à part, après celle-ci.
- Q2. M1 à M5 te conviennent-ils ?

Réponses : M1 à M5 tels quels (seuil de M4 vérifié à l'écran, baissé si 12 ronds débordent sur iPhone) ;
Q1 → PR à part, après celle-ci.

## PR 3 — avancement (2026-12-01)

- `src/lib/server/series-mastery.ts` : `templateMastery` (règle des deux derniers jours, jour de Paris
  `schoolDay`), `seriesMastery` (chaque modèle une fois), `readStudentMastery` (traces de l'élève, par lots et
  pages, `null` si illisibles) ; `ChapterSeries.templateIds` ; `ChapterCheckBlock` : couleur, ronds, barre,
  « Progression indisponible ». Aucune migration.
- Vu à l'écran (`pnpm voir --chrome`, iPhone et iPhone SE, base locale, réponses fictives d'`eleve01`
  ajoutées puis retirées) : vert, orange, gris, M3 (un modèle réussi allume deux séries). **M4 : 12 ronds
  débordent sur iPhone SE → seuil baissé à 10** (10 ronds tiennent, le compte passe à la ligne ; barre à 11).
- Contraste : jetons `success` (#a3d651, ~1,7:1) et `warning` (~3,2:1) trop clairs pour du petit texte →
  texte en `green-700` / `amber-700`, bordures en jetons.

## PR 3 — revue (code-reviewer, 2026-12-01)

Aucun bloquant (règle, jour de Paris, pagination, RLS `skill_attempts_select_own`, Svelte vérifiés). À faire :

- Faux client de `series-mastery.test.ts` : asserter `.not('success','is',null)` et un cas de plus de 1000 lignes (pagination).
- `aria-hidden` sur la barre (`role="progressbar"` répète « 4 / 6 » juste à côté) — ou retirer le rôle.
- Facultatif : `templateIds` lus aussi pour les séries sans lien ; lecture sans borne de date (agrégat SQL plus tard si lent).
- Écarté : `loadCheckMastery` en séquence — il dépend des séries lues, il ne peut pas entrer dans le `Promise.all`.

## PR 3 — revue (security-auditor, 2026-12-01)

Aucun finding bloquant ni élevé : identité = `requireRole`, client de l'élève sous RLS (`skill_attempts_select_own`),
au navigateur seulement `{mastered, total, started}` par série, UUID tronqué dans les journaux. Aucun accès gagné ni perdu.

- **Question pour David** : les réponses d'un **contrôle** comptent (règle « toute réponse compte »). Si un jour un
  contrôle cache ses résultats jusqu'à ce que le prof les publie, la carte qui passe au vert laisserait deviner le
  verdict. Aujourd'hui aucun réglage ne cache les résultats d'un contrôle (rien trouvé en base). Recommandation :
  garder tel quel, le noter dans la doc. **Validé par David le 2026-12-01 (« ok ») → ajouter la phrase dans
  `docs/systeme/cours-et-chapitres.md` (§ Maîtrise de l'élève) avec les corrections.**
- Mineur : passer l'UUID en argument du journal plutôt que dans le message.

## PR 3 — corrections après revue (2026-12-01)

- Faux client de `series-mastery.test.ts` : asserte `.not('success', 'is', null)` et pagine comme PostgREST ;
  cas de 1002 réponses (deux pages lues, les deux jours justes de la page 2 font foi).
- Barre de M4 : `role="progressbar"` retiré, `aria-hidden` (« 4 / 11 » est lu à côté) ; repère de test `data-bar`.
- Journal : identifiant de l'élève passé en argument, plus dans le message.
- Doc `cours-et-chapitres.md` : les réponses d'un contrôle comptent (validé), à écarter si un jour un contrôle
  cache ses résultats.
- Facultatifs de la revue non faits : `templateIds` des séries sans lien, lecture sans borne de date.

## PR « lien de consultation → bloc » : phase 0 (2026-12-01, en attente de David)

Worktree `ubumaths-wt-bilan-chapitre-lien`, branche `feat/bilan-chapitre-lien`. Suite de Q1 (PR 3) et de L4
(phase 0 du chantier) : sur le lien de consultation sans compte, les séries typées sont encore rangées dans
leur section. La fonction de base qui sert ce lien ne rend ni le type, ni la notion, ni le nom de groupe,
ni la partie d'une série → une migration qui les ajoute à ce qu'elle rend.

- C1. Par le lien, dans chaque chapitre, les séries publiées qui ont un type quittent leur section et vont
  dans le bloc « Je vérifie que j'ai compris », en bas, rangées exactement comme chez l'élève (parties,
  groupes, ordre des types, bilans) ; une section qui n'avait que ces séries disparaît.
- C2. Cartes sans maîtrise : ni couleur, ni ronds, ni « 4 / 6 », ni « Progression indisponible » (il n'y a
  pas d'élève).
- C3. Clic sur une carte → même lancement qu'aujourd'hui par le lien (entraînement libre, sans compte).
- L1. Série sans type → reste dans sa section, comme aujourd'hui.
- L2. Série dont la composition est illisible → carte sans lien (comme aujourd'hui dans la section).

Question d'accès (à David, avant tout SQL) : qui pourra lire quoi, qu'il ne pouvait pas lire avant ?
→ celui qui a le lien d'une classe verra en plus, pour chaque série **déjà publiée** d'un chapitre **déjà
visible** : son type (Cours, Applications…), son nom de groupe et sa partie (textes écrits par le prof),
et le nom de sa notion de l'arbre (et de la notion au-dessus). Rien sur les élèves, rien d'une série non
publiée.

Réponse de David (2026-12-01) : « oui » — C1 à C3, L1, L2 et la question d'accès validés.

## PR « lien de consultation → bloc » : avancement (2026-12-01)

- Migration `20261201152640_lien_cours_bloc_du_chapitre.sql` : `get_class_course_by_share_token` rend
  `series_type`, `notion_node_id`, `group_name`, `part_name` (identique à l'ancienne définition sinon).
  Test d'intégration vu rouge sans elle, vert avec.
- `buildPublicCourseView(course, notions)` sort les séries typées du plan (`splitPublicCheckSeries`) et
  les range par le même `buildCheckBlock` (générique sur `CheckSeries`) ; notions lues par
  `readSeriesNotions` (exportée de `chapter-series.ts`) avec le client anon de la requête.
- `ChapterCheckBlock` : `headingLevel` (3 sur le lien, sous le chapitre h2), identifiant du titre par
  `$props.id()` (un bloc par chapitre sur le lien).
- Vu à l'écran (`pnpm voir --chrome`, base locale, lien de 1SPE 1) : bloc en bas du chapitre d'essai,
  parties et groupes, sans maîtrise ; la série sans type reste dans sa section ; 0 erreur de console.
- Revues : `code-reviewer` aucun bloquant (préfixe de journal de `readSeriesNotions` renommé) ;
  `security-auditor` aucun bloquant (définition identique en prod par md5, droits gardés, 0 série
  concernée en prod aujourd'hui) ; mineur : groupe et partie publics par le lien → phrase dans la doc.

## PR 4 — tableau du prof : phase 0 (validée par David le 2026-12-01, « oui »)

Worktree `ubumaths-wt-bilan-chapitre-tableau`, branche `feat/bilan-chapitre-tableau`. Suite de P1. Même règle de
maîtrise que l'élève (`series-mastery.ts`), lue pour tous les élèves d'un coup. **Accès : aucun nouveau** — le prof
lit déjà les réponses de ses élèves (policy `skill_attempts_select_teacher`, `is_my_student`) ; aucune migration.

Prof, nominal :

- T1. Page du chapitre (côté prof), une section « Je vérifie que j'ai compris » **juste au-dessus** de « Progression
  des élèves » : une ligne par élève actif de la classe (ordre alphabétique), une colonne par série **publiée** du
  bloc, dans l'ordre du bloc de l'élève (parties, groupes, types, bilans).
- T2. En-tête de colonne : le groupe sur une ligne (cellule fusionnée sur ses types), le type en abrégé dessous
  (C, M, D, Alg, A, P, B) ; le titre complet de la série en infobulle.
- T3. Case : la couleur de l'élève pour cette série (grise / orange / verte) et « 4/6 » en petit.
- T4. Dernière ligne : par série, le nombre d'élèves au vert (« 12/30 »).
- T5. Mode test : élèves de test si le prof est en mode test, vrais élèves sinon.

Cas limites :

- L1. Aucune série publiée dans le bloc → la section ne s'affiche pas.
- L2. Aucun élève actif → « Aucun élève dans cette classe. »
- L3. Beaucoup de colonnes (22) → le tableau défile de côté, la colonne des noms reste fixe (iPhone compris).
- L4. Chapitre relié à un modèle : séries du modèle comprises, comme chez l'élève ; une série masquée dans ce
  chapitre n'apparaît pas.
- L5. Élève sorti de la classe → plus de ligne (élèves actifs seulement).

Erreur :

- X1. Réponses illisibles → le tableau s'affiche avec des cases sans couleur et « Progression indisponible » ; le
  reste de la page s'ouvre.

Questions :

- Q1. Le tableau « Progression des élèves » (objectifs) montre aujourd'hui **toujours les vrais élèves**, même en
  mode test. Proposé : une seule liste d'élèves pour les deux tableaux, qui suit le mode test.
- Q2. Cliquer sur une case : rien dans cette PR (proposé), ou ouvrir quelque chose (détail des modèles de la série
  pour cet élève) dans une PR suivante ?

Réponses de David (2026-12-01, « oui ») : T1 à T5, L1 à L5, X1 validés ; Q1 → une liste d'élèves pour les
deux tableaux, qui suit le mode test ; Q2 → clic sur une case : rien dans cette PR.

## PR 4 — avancement (2026-12-01)

- `src/lib/server/chapter-check-table.ts` : `publishedCheckSeries` (filtre de la RLS élève refait, même plan,
  même bloc), `buildCheckTable`, `loadCheckTable` ; `readClassMastery` dans `series-mastery.ts` (toute la classe
  en une lecture, client du prof). `ChapterCheckTable.svelte` au-dessus de « Progression des élèves ». Liste des
  élèves de la page triée et soumise au mode test. Aucune migration.
- Vu à l'écran (`pnpm voir --chrome`, ordi et iPhone, base locale) : 7 séries × 6 élèves, parties et groupes,
  défilement de côté sur iPhone ; réponses fictives d'`eleve01` ajoutées puis retirées → vert, orange, « Au vert » ;
  mode test du prof activé puis remis → « Aucun élève dans cette classe. ».
- Revues : `security-auditor` aucun bloquant (aucun accès nouveau, vérifié sur la prod) ; `code-reviewer` aucun
  bloquant → corrigés : case vide lue par `sr-only`, « Aucun modèle » distinct de « Progression indisponible »,
  légende du tableau, bordure de la colonne fixe. Non faits (facultatifs) : test d'intégration du contrat
  « le prof lit les réponses de sa classe » ; `.in('student_id')` sans lots (> ~150 élèves) ; lecture sans agrégat.

## Script des 22 séries (2026-12-01)

- `scripts/series/chapitres/1_SPE-quantifier-le-hasard.json` : les 22 séries de § « Les 22 séries à composer »,
  générées depuis cette section et les ids lus en prod (113 modèles, tous publiés ; « Linéarité de l'espérance »
  existe deux fois, celle de 1re spé retenue). Chaque modèle 1 fois, durée par défaut (`delay: 0`) : 131 questions.
- `scripts/series/creer-series-chapitre.ts` (logique `scripts/lib/series-chapitre.ts`, testée) : simulation par
  défaut ; `--publier` enregistre chaque série (id écrit aussitôt dans le fichier, avec `base`), la rattache au
  modèle de chapitre avec sa forme (diffusion par la base dans 1SPE 1 et 1SPE 2), la publie dans chaque chapitre
  lié. Relance = reprise sans doublon ; série existante jamais modifiée (écart signalé). Forme imposée par le type
  (Cours → flash, Bilan → Contrôle blanc, autres → Saisie). Ids d'une autre base → refus.
- Niveaux acceptés en plus de 1re spé : `2` (les 18 modèles passés en 2de) et **`1_TECHNO`** : « Cours : formule des
  probabilités totales » (Arbres · Cours) n'est que de 1re techno en prod — **gardée, validé par David le 2026-12-01** (« je valide »).
- Simulation en prod : 22 séries prêtes, 0 refus, 2 chapitres liés (1SPE 1, 1SPE 2), modèle de chapitre sans série.
- Essai local (copie du fichier, modèle d'essai `--modele-de-chapitre`, `--modeles-par-titre`) : 22 enregistrées,
  rattachées, publiées ; relance = 0 écriture ; copie locale lancée vers la prod → refusée. Pour l'essai, 54
  brouillons locaux de ces titres publiés en base locale et 4 modèles Python absents en local retirés de la copie.
  Vu (`pnpm voir --chrome`, `eleve01`) : bloc « Je vérifie que j'ai compris », deux parties, groupes, bilans en fin
  de partie, 0 erreur de console.
- Revue `code-reviewer` (Sonnet) → corrigé (David : « je valide » mes recos, 2026-12-01) : série homonyme du
  professeur sans id dans le fichier → refus (reste d'une exécution interrompue) ; lien masqué → non publié,
  averti ; publication seulement des séries rattachées dans l'exécution (`--republier` pour reprendre une panne
  entre rattachement et publication) ; sonde des colonnes et des notions avant toute écriture ; lien retiré →
  refus clair ; `--publier` en local refusé sur le fichier du dépôt ; écarts fichier / base sans dépendre de l'ordre
  des clés jsonb. Rejoué en local : chaque cas donne le comportement attendu ; simulation prod toujours 22 / 0 refus.
- Lancé en prod par David le 2026-12-01 (simulation puis `--publier`) : 22 séries, 22 rattachements au modèle,
  44 publications (2 chapitres) ; vérifié en lecture seule, aucune série sans notion ni partie.

## Éditeur : zone « Je vérifie que j'ai compris » (2026-12-01)

Constat de David : dans l'éditeur du modèle (et du chapitre de classe), les 22 séries étaient en « Non classé »
(« Ces ressources ne sont dans aucune section »), alors que chez l'élève elles vont dans le bloc.

Comportements validés par David (« on corrige l'éditeur ») :

- une série typée quitte sa section et « Non classé » pour une zone « Je vérifie que j'ai compris », sous
  « Non classé », rangée comme chez l'élève (parties, groupes, ordre des types) ; chapitre ET modèle ;
- pas de glisser-déposer dans la zone ; chaque ligne garde ses gestes (forme, publication, masquage, retrait) ;
- série sans type : inchangée ; aucune série typée → pas de zone ; rien en base.

Fait : `buildCheckBlock` déplacé, pur, dans `src/lib/utils/chapter-check-block.ts` (réexporté par le serveur ;
contrainte `CheckPlacement`) ; l'éditeur range la zone avec ; le modèle relit type, notion, groupe et partie.
Tests d'abord (5 nouveaux, rouges puis verts) ; vu à l'écran en local (modèle d'essai et 1SPE 1 d'essai),
0 erreur de console.
