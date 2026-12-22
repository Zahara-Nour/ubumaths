# Chantier `series-5e-equations` — séries « Je vérifie que j'ai compris », Équations (5e)

## Reprendre ici

_Mis à jour le 2026-12-22 : chantier clos._

- **État** : chapitre 13 de 5e fait : 15 séries (14 du bloc + 1 de Préparation), `scripts/series/chapitres/5-equations.json` ;
  Préparation de 4e « Équations » complétée de 3 cartes · **Prochaine action** : aucune · **En attente de David** :
  rien · **Pièges** : aucun · **Worktree** : aucun.

---

Skill `series-chapitre`, niveau `5`, chapitre 13 du [journal d'année](../../wip/cinquieme-progress.md).

## Chapitre (prod, lecture seule, 2026-12-21)

- Modèle de chapitre **« Trouver le nombre inconnu : les équations »**, `808c66f8-4726-4552-a0a8-7cd0a8d17ab6`, grades
  `5`. Chapitres de classe liés : **0**. Aucune série rattachée.
- 5 points reliés, tous sur la notion « Équations : premier degré » (`f4d9a099`, sous « Algèbre ») : **5-043** (lettre
  inconnue), **5-044** (modéliser x + b = c), **5-125** (modéliser ax = c), **5-045** (résoudre x + b = c), **5-126**
  (résoudre ax = c). Sous-notions de la notion : « ax = b » (`78b687d6`), « ax + b = c » (`603fba3a`), « mettre en
  équation » (`d77439a1`), « ax + b = cx + d » (`3dc5bb7e`), sans point de 5e ; un modèle peut s'y ranger avec un
  point de la notion.
- BO (`cycle-4/5-nombres.md`) : ni démonstration ni algorithme pour ce chapitre (le point « conjectures avec un
  algorithme ou un tableur » est au ch. 11) ; prolongement culturel : Al Khwarizmi, « al-jabr » et « al-hatt ».

## Inventaire (prod, publiés, 2026-12-21)

| Groupe visé          | 5e (publiés)                                                                                                    | Autres niveaux utiles                            |
| -------------------- | --------------------------------------------------------------------------------------------------------------- | ------------------------------------------------ |
| Inconnue et solution | — (5-043 sans modèle) ; 462cc934 (méthode « tester une égalité », ch. 11)                                       | —                                                |
| Résoudre x + b = c   | b5fb27b0 (4, erreurs), 07de8610 (doublon), 2c695c23, 60274461, 91d67722, 8ad66c77 (fractions) ; à trou relatifs | —                                                |
| Résoudre ax = c      | aca32223 (2, erreurs), 1a6ff542 (x ÷ a), 59ac62a2 et 6 autres « multiplication à trou » décimales               | 1863c349 (6e, méthode facteur manquant)          |
| Mettre en équation   | 1cd9dc60 (5-044, choix), d4668b2d (5-125, choix)                                                                | —                                                |
| Préparation          | —                                                                                                               | 6661b9ae (CM2), 818d5e6b (CM2, 6), 9e0a8c36 (6e) |

**Aucun Cours ni Méthode de 5e** sur les équations. Les modèles de 4e (cartes, vrai/faux, méthodes en une étape) sont
d'un niveau postérieur et parlent de −ax = c. Specs vertes partout (`question:specs --template`, 24 modèles). **Sans
erreur prévue** parmi les retenus : 2c695c23, 60274461, 91d67722, 8ad66c77, 1a6ff542, 59ac62a2. Sans point (écartés) :
a73f55ba, c0c8920a, 3af94d7d.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-21)

Données : [`questions/series-5e-equations-composition.py`](../../wip/questions/series-5e-equations-composition.py) (totaux par
script : **14 séries typées + 1 de Préparation, 58 questions + 4 cartes** dans le bloc, Préparation 5 items, **15 modèles
à écrire**). Page à cocher : https://claude.ai/artifact/V74ZjRC85jJUEyf8eDCW89.

| Partie                   | Groupes (rangement) · types                                                                                                                              | Séries |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| 1. Résoudre une équation | Inconnue et solution C M A (« Équations : premier degré ») · Résoudre x + b = c C M A (« ax + b = c ») · Résoudre ax = c C M A (« ax = b ») · Bilan (14) | 10     |
| 2. Mettre en équation    | Traduire un problème par une équation C M P (« mettre en équation ») · Bilan (6)                                                                         | 4      |
| Préparation              | « Égalités à trou et choix du calcul avant la 5e » : 6661b9ae, 818d5e6b v0 v2, 9e0a8c36 v0 v3                                                            | 1      |

**15 modèles à écrire** (`grades: ['5']`) : 4 cartes (C1, C3, C5, C7), 4 vrai/faux (C2, C4, C6, C8), 3 Méthodes (M1,
M2 opération inverse ; M3 étapes à ranger), 2 Applications (A1 solution parmi quatre nombres, 5-043 ; A2 ax = c en
fraction), 2 Problèmes (P1 addition à trou, P2 multiplication à trou). Chaque série porte le nom de son groupe.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. `niveauxAcceptes: ["6"]` (1863c349 dans les Méthodes de « Résoudre ax = c ») et `niveauxPreparation: ["6", "CM2"]` ?
   Recommandation : oui.
3. Erreurs prévues des 6 publiés de 5e repris (2c695c23, 60274461, 91d67722, 8ad66c77, 1a6ff542, 59ac62a2), dans le lot
   de ce chapitre ? Recommandation : oui.
4. Le prolongement « Al Khwarizmi » : laissé de côté (pas de série « Pour aller plus loin ») ? Recommandation : oui.

### Réponse de David (2026-12-21)

« je valide », en réponse au message qui donnait une recommandation pour chacune des quatre questions : composition
validée ; **2. oui** (`niveauxAcceptes: ["6"]`, `niveauxPreparation: ["6", "CM2"]`) ; **3. oui** (erreurs prévues des 6
publiés dans ce lot) ; **4. oui** (Al Khwarizmi laissé de côté, pas de série « Pour aller plus loin »).

## Lot des modèles : phase 0 (proposée le 2026-12-21)

15 modèles neufs, en brouillon, `grades: ['5']`, un point de 5e par modèle. Les 5 points sont sur la notion
« Équations : premier degré » (`f4d9a099`, lu en prod) ; chaque modèle se range sur le nœud de son groupe, enfant de
cette notion : `f4d9a099` (C1, C2, A1), « ax + b = c » `603fba3a` (C3, C4, M1), « ax = b » `78b687d6` (C5, C6, M2, A2),
« mettre en équation » `d77439a1` (C7, C8, M3, P1, P2). Titres libres en prod (vérifié, les 15). Question d'accès :
personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

Formes : **Cours** = 4 cartes (`courseCard`, chacune un modèle à part) et 4 vrai/faux, `intent: "course"` ;
**Méthodes** = choix **simple** sans calcul, ou étapes à ranger (bloc `ranger`), `intent: "method"` ; A1, A2, P1, P2
sans intention. Énoncés : phrases à trou (« La solution est $?$. ») ; A2 est une formule seule : consigne commune
`Résous.` en `exerciseInstruction`, case `x = ?` (collège) ; `$$…$$` seulement en fin de phrase ; données tirées sans
±1 ni coefficient qui rend la question triviale. Les cases choix, vrai/faux et à ranger n'ont pas d'erreur prévue (le
piège de chaque option va dans la correction) ; chaque case à écrire en a trois, vérifiées par script sur tous les
tirages (aucune n'égale la bonne réponse, deux erreurs d'une case jamais égales entre elles).

| Id  | Titre                                                       | Point | Variations                                                                                                                                             |
| --- | ----------------------------------------------------------- | ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| C1  | Cours : équation, inconnue et solution (carte)              | 5-043 | carte : inconnue, deux membres, solution ; tester = remplacer x et calculer ; 7 et x + 5 = 12                                                          |
| C2  | Cours : vrai ou faux sur l'inconnue et la solution          | 5-043 | 4 : x désigne un nombre cherché (vrai) ; a solution de ax = ab (vrai) ; c + b solution de x + b = c (faux) ; dans ax = c, x vaut a (faux)              |
| A1  | Trouver la solution d'une équation parmi quatre nombres     | 5-043 | 3 (x + b = c ; x − b = c ; ax = c) : choix simple ; pièges c + b, c, b / c − b, c, b − c / c − a, c × a, a                                             |
| C3  | Cours : résoudre x + b = c (carte)                          | 5-045 | carte : opération inverse de « ajouter b » ; x + 7 = 12 → 12 − 7 ; x − 4 = 9 → 9 + 4 ; vérifier                                                        |
| C4  | Cours : vrai ou faux sur x + b = c                          | 5-045 | 3 : x + 8 = 15 donc x = 15 + 8 (faux) ; x − 6 = 10 donc x = 10 + 6 (vrai) ; 9 + x = 4 sans solution (faux)                                             |
| M1  | Méthode : l'opération inverse pour résoudre x + b = c       | 5-045 | 3 (x + b = c ; x − b = c ; b + x = c) : choix simple de l'opération, sans calcul                                                                       |
| C5  | Cours : résoudre ax = c (carte)                             | 5-126 | carte : 3x = 3 × x ; opération inverse de « multiplier par 3 » ; 3x = 12 → 12 ÷ 3 ; x ÷ 5 = 2 → 2 × 5 ; 3x = 7 → 7/3                                   |
| C6  | Cours : vrai ou faux sur ax = c                             | 5-126 | 3 : 4x = 20 donc x = 20 − 4 (faux) ; 3x = 7 a pour solution 7/3 (vrai) ; x ÷ 2 = 6 donc x = 3 (faux)                                                   |
| M2  | Méthode : l'opération inverse pour résoudre ax = c          | 5-126 | 3 (ax = c ; x ÷ a = c ; x × a = c) : choix simple de l'opération, sans calcul                                                                          |
| A2  | Résoudre ax = c quand la division ne tombe pas juste        | 5-126 | 2 (ax = c ; x × a = c), a de 2 à 9, c non multiple de a et c > a : réponse en fraction (une case)                                                      |
| C7  | Cours : traduire un problème par une équation (carte)       | 5-044 | carte : choisir l'inconnue et dire ce qu'elle représente ; addition à trou → x + b = c ; multiplication à trou → ax = c ; résoudre, vérifier, répondre |
| C8  | Cours : vrai ou faux sur la traduction d'un problème        | 5-125 | 3 : 5 cahiers à 12 € → x + 5 = 12 (faux) ; dire ce que représente x (vrai) ; l'équation est x = 12 − 5 (faux)                                          |
| M3  | Méthode : résoudre un problème par une équation, les étapes | 5-044 | 2 (un âge, un prix) : étapes à ranger                                                                                                                  |
| P1  | Problème : une addition à trou mise en équation             | 5-044 | 3 (billes gagnées, âge dans b ans, planche sciée) : l'équation (choix), puis la solution (saisie)                                                      |
| P2  | Problème : une multiplication à trou mise en équation       | 5-125 | 3 (cahiers identiques, aire d'un rectangle, paquet de sachets) : l'équation (choix), puis la solution (saisie)                                         |

**Erreurs prévues des modèles neufs** (cases à écrire) :

| Modèle | Case     | Erreurs prévues                                                                                    |
| ------ | -------- | -------------------------------------------------------------------------------------------------- |
| A2     | x        | a/c (quotient renversé) ; c − a (soustrait) ; le quotient entier de c par a (division euclidienne) |
| P1     | solution | c + b (opération non inversée) ; c (second membre recopié) ; b (le nombre de l'énoncé)             |
| P2     | solution | c × a (opération non inversée) ; c − a (soustrait) ; a/c (quotient renversé)                       |

**Erreurs prévues des publiés repris** (`export-question-templates.ts`, puis `update-published-questions.ts` par David) :

| Modèle                          | Var.   | Énoncé (réponse)         | Erreurs prévues                                                                         |
| ------------------------------- | ------ | ------------------------ | --------------------------------------------------------------------------------------- |
| `2c695c23` x − a = b            | v0     | a 5..9, b 2..9 (a + b)   | b − a (soustrait) ; b (recopié) ; −(a + b) (signe)                                      |
| `60274461` x − a = b, b négatif | v0     | a 2..9, b −9..−2 (a + b) | b − a (soustrait) ; b (recopié) ; a − b (signe de b perdu)                              |
| `91d67722` x + b/a = (b + c)/a  | v0, v1 | (c/a)                    | (2b + c)/a (ajouté) ; (b + c)/a (recopié) ; c (dénominateur oublié)                     |
| `8ad66c77` x − b/a = c/a        | v0     | ((b + c)/a)              | (c − b)/a (soustrait) ; c/a (recopié) ; (b + c)/(2a) (dénominateurs ajoutés)            |
| `1a6ff542` x ÷ a = b            | v0     | (a × b)                  | b ÷ a (divisé) ; b (recopié) ; a + b (ajouté)                                           |
| `59ac62a2` ? × 0,1 = c × 0,1    | v0, v1 | (c, décimal)             | c × 0,01 (encore multiplié par 0,1) ; c × 0,1 (recopié) ; c × 10 (décalé de deux rangs) |

Une erreur qui égale la bonne réponse ou une autre erreur sur un tirage est gardée par un `{{if}}` qui la remplace par
une autre vraie erreur (`b − a` de `60274461` ne peut pas égaler `a + b` ; `c` de `91d67722` peut égaler `(b + c)/a`).

### Réponse de David (2026-12-21)

« oui » : phase 0 validée telle quelle.

## Lot écrit (2026-12-21)

- Générateurs : [`questions/series-5e-equations.py`](../../wip/questions/series-5e-equations.py) → 15 modèles dans `scripts/questions/5e-series-equations/` ;
  [`questions/series-5e-equations-erreurs.py`](../../wip/questions/series-5e-equations-erreurs.py) → les 6 publiés exportés de la prod (`scripts/questions/5e-series-equations-publies/`)
  complétés dans `scripts/questions/5e-series-equations-erreurs/` (24 specs ajoutées ; contrôle contre l'export : seuls
  `expectedErrors` et `testSpecs` changent), lot `equations-erreurs-5` dans `update-published-questions.ts`. (Noms en texte
  jusqu'au merge de #4420 : le pre-push refuse un lien vers un fichier absent de `main`.)
- `question:specs` : 21 fichiers importables, specs vertes, aucun avertissement. Erreurs vérifiées sur tous les tirages
  (`soucis : 0`). Simulation contre la prod : 15 à créer, 0 homonyme ; `update-published-questions --lot equations-erreurs-5` :
  6 cibles prêtes, preuves rouges sur le contenu actuel.
- Base locale : 15 brouillons (copie) ; aperçus admin (`pnpm voir`) de A1, A2, P1, P2, M3, C2 : rendu correct, 0 erreur de
  console.
- **Écarts à la phase 0** :
  - A2 : tirages avec c > a + 1 (et non c > a) : pour c = a + 1, « c − a » et le quotient entier valent tous deux 1.
  - A2 : `acceptDecimal: true` (une fraction à écriture décimale finie, 3/2, s'accepte aussi en 1,5).
  - `91d67722` : l'erreur « le numérateur seul » (c) porte deux gardes (c égal à (b + c)/a ou à (2b + c)/a, 22 tirages
    sur 245) ; `8ad66c77` : « dénominateurs additionnés » gardée quand b = c (35 tirages) ; `1a6ff542` : « b ÷ a » gardée
    quand le quotient est un décimal illimité (24 tirages sur 64), « a + b » quand a = b = 2.

## Rangement (2026-12-22)

- **Écart** : le sous-nœud « mettre en équation » (`d77439a1`) est archivé en prod depuis le 2026-10-10 ;
  `migration-rangement.ts` l'a refusé. C7, C8, M3, P1, P2 sont rangés sur la notion « Équations : premier degré »
  (comme les publiés `1cd9dc60` et `d4668b2d`). Les séries « Traduire un problème par une équation » et le Bilan de la
  partie 2 prennent donc la notion « Équations : premier degré » au lieu de « mettre en équation ».

## Journal

- 2026-12-21 : chapitre retrouvé, 5 points relevés, 24 modèles de 5e passés à `question:specs` ; page unique créée.
- 2026-12-21 : découpage et composition validés (« je valide », 4 recommandations) ; phase 0 proposée.
- 2026-12-21 : phase 0 validée (« oui ») ; lot écrit, essai local, PR #4420.
- 2026-12-21 : PR #4420 mergée ; worktree de rangement ouvert, brouillons demandés à David.
- 2026-12-22 : 15 brouillons créés en prod par David ; rangement (5 modèles sur la notion, sous-nœud archivé), PR #4432.
- 2026-12-22 : PR #4432 mergée ; `db:migrate` et erreurs des publiés demandés à David.
- 2026-12-22 : migration déjà poussée par le `db:migrate` d'une autre session (rangement vérifié en prod) ; erreurs des 6
  publiés écrites par David ; relecture demandée.
- 2026-12-22 : relecture validée (« je valide ») ; publication refusée d'abord sur les 4 vrai/faux (V340 : réponse collée
  au corrigé, corrigée sur `main` par une autre session après la création des brouillons) ; `--mettre-a-jour` puis
  `publier-lot` par David : 15/15 publiés.
- 2026-12-22 : fichier des séries (générateur `questions/series-5e-equations-fichier.py`) : 15 séries, 67 items (58
  questions + 4 cartes + Préparation 5) ; simulation prod 15 prêtes, 0 chapitre lié ; essai local (« Équations 5e
  (essai) », sans `462cc934`, absent en local) : 14 enregistrées, rattachées, publiées, relance sans écriture ; page prof
  vue, 0 erreur de console. `--publier` par David : 15 enregistrées et rattachées ; vérifié en prod (seule la
  Préparation sans notion ; partie 2 sur « Équations : premier degré »).
- 2026-12-22 : Préparation de 4e « Équations et égalités à trou de 5e » complétée (« oui » de David) : cartes `da75c330`,
  `ebf5f9ed`, `2c9cadb9` en tête ; `--publier` par David (1 complétée), vérifié en prod. Chantier clos, journal archivé.
