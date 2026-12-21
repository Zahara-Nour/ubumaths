# Chantier `series-4e-equations` — séries « Je vérifie que j'ai compris », équations du premier degré (4e)

## Reprendre ici

_Mis à jour le 2026-12-21 : chantier clos, journal archivé._

- **État** : chapitre 10 fait : 19 séries (18 du bloc + 1 de Préparation), `scripts/series/chapitres/4-equations.json`
  (#4400) ; 22 modèles neufs publiés (#4391, rangement #4396) ; erreurs prévues de 9 publiés écrites en prod ·
  **Prochaine action** : aucune · **En attente de David** : rien · **Worktree / branche** : aucun.

---

Skill `series-chapitre`, niveau `4`, chapitre 10 du journal d'année ([quatrieme-progress.md](../../wip/quatrieme-progress.md)).

## Chapitre (prod, lecture seule, 2026-12-21)

- Modèle de chapitre **« Trouver l'inconnue : les équations du premier degré »**,
  `3e0374bf-1041-440b-a4ff-581188f879b6`, grades `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 4 points reliés, sous « Équations : premier degré » (`f4d9a099`, sous « Algèbre ») : **4-024** (ax + b = c ; nœud
  « ax + b = c » `603fba3a`), **4-025** et **4-071** (ax + b = cx + d, mettre en équation ; « ax + b = cx + d »
  `3dc5bb7e`), **4-026** (conjecturer avec un algorithme ou un tableur ; sur « Équations : premier degré »).
- BO de 4e (`cycle-4/4-nombres.md`, calcul littéral) : automatismes « résoudre ax = c et x + b = c » et « tester si un
  nombre vérifie une égalité » (sans point : groupes « Équations en une étape » et « Solution d'une équation ») ; ni
  démonstration ni approfondissement ; 4-026 parle d'algorithme : une série Algorithmes.

## Inventaire (prod, publiés, 2026-12-21)

| Série visée                | Publiés                                                                          | Manque                     |
| -------------------------- | -------------------------------------------------------------------------------- | -------------------------- |
| Solution d'une équation    | `fd20acd6` (3e, 2 var., tester, erreurs prévues)                                 | Cours, choisir la solution |
| Équations en une étape     | `53b5e68d` (4), `6a60ed10` (2), `4466d293` (2), `d80e2e02` (2), tous 4-024       | Cours, Méthodes            |
| Résoudre ax + b = c        | `c81c5852` (4, erreurs), `dcf060e6` (8)                                          | Cours, Méthodes            |
| Résoudre ax + b = cx + d   | `779ee55a` (3, erreurs), `8c173562` (1)                                          | Cours, Méthodes            |
| Mettre en équation         | `5e2db3d1` (5, 4-071 : 2 choix, 3 à résoudre), `bf8a9d2d` (6, 4e et 3e, erreurs) | Cours, Méthodes            |
| Tableur, programme (4-026) | —                                                                                | tout                       |
| Préparation (5e)           | `b5fb27b0` (x + a = b), `aca32223` (ax = b), `1cd9dc60`, `d4668b2d` (traduire)   | Cours de 5e (aucun)        |

Aucun Cours ni Méthode d'équation en 4e ni en 5e ; ceux de 2de (`1474f433`, `bb72d7d0`, `70e48e00`) parlent
d'ensemble de solutions et d'équivalence. Specs vertes partout (`question:specs --template`). Sans erreur prévue sur
les variations retenues : `53b5e68d`, `6a60ed10`, `4466d293`, `d80e2e02`, `dcf060e6`, `8c173562`, `5e2db3d1` (v1, v3,
v4) ; Préparation `b5fb27b0`, `aca32223` → complétés dans le lot. Les choix n'en prennent pas.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-21)

Données : [`questions/series-4e-equations-composition.py`](../../wip/questions/series-4e-equations-composition.py)
(`--total` : 97 questions et 5 cartes, 19 séries dont 1 de Préparation, 22 modèles à écrire).
Page unique : https://claude.ai/artifact/RhuHtGv5NiPvRsqa3kqGBH

| Partie                            | Groupe                                 | Notion                    | Types                           |
| --------------------------------- | -------------------------------------- | ------------------------- | ------------------------------- |
| Résoudre une équation             | Solution d'une équation                | Équations : premier degré | Cours · Applications            |
| Résoudre une équation             | Équations en une étape                 | ax + b = c                | Cours · Méthodes · Applications |
| Résoudre une équation             | Résoudre ax + b = c                    | ax + b = c                | Cours · Méthodes · Applications |
| Résoudre une équation             | Résoudre ax + b = cx + d               | ax + b = cx + d           | Cours · Méthodes · Applications |
| Résoudre une équation             | —                                      | Équations : premier degré | Bilan (15 q.)                   |
| Mettre en équation et conjecturer | Mettre en équation                     | ax + b = cx + d           | Cours · Méthodes · Problèmes    |
| Mettre en équation et conjecturer | Conjecturer avec le tableur            | Équations : premier degré | Applications                    |
| Mettre en équation et conjecturer | Chercher une solution par un programme | Équations : premier degré | Algorithmes (hors bilan)        |
| Mettre en équation et conjecturer | —                                      | Équations : premier degré | Bilan (9 q.)                    |

**22 modèles à écrire** (`grades: ['4']`) : 5 cartes (C1 solution, C3 une étape, C5 ax + b = c, C7 ax + b = cx + d, C9
mettre en équation), 5 vrai/faux (C2, C4, C6, C8, C10), 7 Méthodes (M1 à M7), 1 Application (A1 choisir la solution),
2 tableur (T1, T2), 2 Algorithmes (AL1, AL2). Préparation « Équations et égalités à trou de 5e » (5 questions de 5e).

### Questions posées à David

1. Deux parties (résoudre ; mettre en équation et conjecturer), bilans de 15 et 9 questions ? Recommandation : oui.
2. Reprendre `fd20acd6` (« Tester si un nombre est solution », **de 3e**, déjà rangé sous « Équations : premier
   degré », erreurs prévues) en Applications de « Solution d'une équation », avec `niveauxAcceptes: ["3"]` ? C'est
   l'automatisme du BO de 4e mot pour mot. Recommandation : oui (sinon un modèle de 4e de plus à écrire).
3. Un groupe « Équations en une étape » à part (automatismes ax = c, x + b = c ; 4 publiés de 4e en Applications) ?
   Recommandation : oui.
4. 4-026 : une série Applications au tableur (T1, T2, gardée dans le bilan) et une série Algorithmes (programme en
   pseudo-code qui essaie x = 0, 1, 2…, comme les Algorithmes de 4e ; hors bilan) ? Recommandation : oui.
5. Préparation de 5e (`niveauxPreparation: ["5"]`), et erreurs prévues des 9 publiés repris qui n'en ont pas (liste
   sur la page), dans le même lot ? Recommandation : oui.

### Réponse de David (2026-12-21)

« Je valide » : découpage, composition et les 5 recommandations (deux parties, bilans de 15 et 9 ; `fd20acd6` de 3e
repris, `niveauxAcceptes: ["3"]` ; groupe « Équations en une étape » ; tableur en Applications dans le bilan et
Algorithmes hors bilan ; Préparation de 5e et erreurs prévues des 9 publiés dans le lot).

## Lot des modèles : phase 0 (proposée le 2026-12-21)

22 modèles neufs, en brouillon, `grades: ['4']`, un point de 4e par modèle, rangés sur le nœud de leur point (lu en
base : « ax + b = c » `603fba3a` pour 4-024 ; « ax + b = cx + d » `3dc5bb7e` pour 4-025 et 4-071 ; « Équations :
premier degré » `f4d9a099` pour 4-026). Titres libres en prod (vérifié, les 22). Question d'accès : personne ne lit
rien de neuf (brouillons, visibles des seuls admin et prof).

Formes : **Cours** = 5 cartes (`courseCard`, chacune un modèle à part) et 5 vrai/faux, `intent: "course"` ;
**Méthodes** = choix **simple** sans calcul, ou étapes à ranger (bloc `ranger`), `intent: "method"` ; A1, T1, T2
sans intention ; AL1, AL2 `intent: "algorithm"`, programme en pseudo-code dans un bloc ` ``` `, comme `a589c237`.
Énoncés : phrases à trou (« La solution de l'équation est $?$. ») ; aucune consigne commune (aucun énoncé n'est une
formule seule) ; `$$…$$` seulement en fin de phrase ; feuille de tableur en tableau Markdown, comme `5c092e43`,
**vertical** (une ligne par valeur de x). Les cases choix, vrai/faux et à ranger n'ont pas d'erreur prévue (le piège
de chaque option va dans la correction) ; chaque case à écrire en a trois, vérifiées par script sur tous les tirages.

| Id  | Titre                                                            | Point | Variations                                                                                                       |
| --- | ---------------------------------------------------------------- | ----- | ---------------------------------------------------------------------------------------------------------------- |
| C1  | Cours : équation et solution (carte)                             | 4-024 | carte : inconnue, deux membres, solution ; tester = calculer chaque membre et comparer ; 3 et 2x + 1 = 7         |
| C2  | Cours : vrai ou faux sur la solution d'une équation              | 4-024 | 3 : 3 solution de 2x + 1 = 7 (vrai) ; calculer le seul membre de gauche (faux) ; −2 et x × x = 4 (vrai)          |
| A1  | Choisir la solution d'une équation parmi quatre nombres          | 4-024 | 2 (ax + b = c ; ax + b = cx + d) : choix simple ; pièges : l'opposé, signe changé, un seul membre vrai           |
| C3  | Cours : résoudre une équation en une étape (carte)               | 4-024 | carte : même opération sur les deux membres ; x + b, x − b, ax (solution c/a), x/a ; vérifier                    |
| C4  | Cours : vrai ou faux sur les équations en une étape              | 4-024 | 3 : x + 5 = 2, ajouter 5 (faux) ; diviser par un même nombre non nul (vrai) ; 3x = 7 sans solution (faux)        |
| M1  | Méthode : quelle opération pour résoudre en une étape ?          | 4-024 | 4 (x + b = c ; −ax = c ; x/a = c ; a − x = c) : choix simple de l'opération                                      |
| C5  | Cours : résoudre ax + b = c (carte)                              | 4-024 | carte : enlever b des deux membres, diviser par a ; 3x + 5 = 17 ; a négatif : −2x = 6, x = −3                    |
| C6  | Cours : vrai ou faux sur ax + b = c                              | 4-024 | 3 : soustraire 5 au seul membre de gauche (faux) ; 2x + 3 = 4 a pour solution 1/2 (vrai) ; −2x = 6, x = 3 (faux) |
| M2  | Méthode : la première étape pour résoudre ax + b = c             | 4-024 | 3 (ax − b = c ; b − ax = c ; x/a + b = c) : choix simple de la première étape                                    |
| M3  | Méthode : résoudre ax + b = c, les étapes                        | 4-024 | 2 (ax + b = c ; b − ax = c) : étapes à ranger                                                                    |
| C7  | Cours : résoudre ax + b = cx + d (carte)                         | 4-025 | carte : regrouper les x (− cx des deux membres), puis ax + b = c ; développer d'abord ; 5x − 2 = 3x + 8          |
| C8  | Cours : vrai ou faux sur ax + b = cx + d                         | 4-025 | 3 : − 3x donne 2x − 2 = 8 (vrai) ; passer 3x sans changer son signe (faux) ; développer 2(x + 3) d'abord (vrai)  |
| M4  | Méthode : la première étape pour résoudre ax + b = cx + d        | 4-025 | 3 (ax − b = cx + d ; k(x − b) = cx + d ; b − x = cx + d) : choix simple                                          |
| M5  | Méthode : résoudre ax + b = cx + d, les étapes                   | 4-025 | 2 (sans, avec parenthèses) : étapes à ranger                                                                     |
| C9  | Cours : mettre un problème en équation (carte)                   | 4-071 | carte : choisir l'inconnue, exprimer, écrire, résoudre, vérifier dans l'énoncé, conclure                         |
| C10 | Cours : vrai ou faux sur la mise en équation                     | 4-071 | 3 : dire ce que représente x (vrai) ; x = 7,5 séances est la réponse (faux) ; vérifier dans l'énoncé (vrai)      |
| M6  | Méthode : mettre un problème en équation, les étapes             | 4-071 | 1 (tarifs de cinéma, nombres tirés) : étapes à ranger                                                            |
| M7  | Méthode : exprimer une quantité en fonction de x                 | 4-071 | 2 (longueur = largeur + n ; âge dans x ans) : choix simple                                                       |
| T1  | Tableur : chercher la solution d'une équation                    | 4-026 | 2 : colonnes x, ax + b, cx + d (x de 0 à 8) ; solution entière (case x) ; non entière (deux cases)               |
| T2  | Tableur : la formule pour tester une équation                    | 4-026 | 2 : formule de ax + b en B2 (=3*A2+5) ; formule de l'écart (=B2-C2) : choix simple                               |
| AL1 | Algorithme : un programme qui cherche la solution d'une équation | 4-026 | 2 : « le programme affiche ? » (case) ; « ce programme cherche… » (choix)                                        |
| AL2 | Algorithme : compléter un programme qui cherche une solution     | 4-026 | 2 (choix) : la condition d'arrêt pour 2x + 9 = 5x ; le pas 0,1 pour une solution non entière                     |

Pièges des options : ceux de la composition (`questions/series-4e-equations-composition.py`). A1 rangé sous 4-024
même en v1 (ax + b = cx + d) : il teste des nombres, c'est l'automatisme « tester si un nombre vérifie une égalité ».

**Erreurs prévues des modèles neufs** (cases à écrire) :

| Modèle | Case                        | Erreurs prévues                                                                                     |
| ------ | --------------------------- | --------------------------------------------------------------------------------------------------- |
| T1 v0  | x                           | la valeur commune des deux colonnes ; le numéro de la ligne de la feuille ; la valeur de x suivante |
| T1 v1  | entier inférieur, supérieur | les deux bornes échangées ; l'encadrement décalé d'une ligne ; la valeur d'une colonne à la place   |
| AL1 v0 | ce qu'affiche le programme  | la valeur commune des deux membres ; x + 1 (un tour de trop) ; x − 1 (un tour de moins)             |

**Erreurs prévues des publiés repris** (`export-question-templates.ts`, puis `update-published-questions.ts` par
David). Relues sur les variables en prod : les listes de la composition sont précisées ici.

| Modèle                                 | Var.    | Énoncé (réponse)                  | Erreurs prévues                                                  |
| -------------------------------------- | ------- | --------------------------------- | ---------------------------------------------------------------- |
| `53b5e68d` ax = c entier               | v0 à v3 | ax = ab (b)                       | ab − a (soustrait) ; a × ab (multiplié) ; −b (signe)             |
| `6a60ed10` ax = c en fraction          | v0, v1  | ax = b (b/a)                      | a/b (renversée) ; b − a ; a × b                                  |
| `4466d293` x/a = c                     | v0, v1  | x/a = b (ab)                      | b/a (divisé) ; a + b ; −ab (signe)                               |
| `d80e2e02` a − x = c                   | v0, v1  | (a + b) − x = a (b)               | 2a + b (ajouté) ; −b (signe) ; a (le second membre recopié)      |
| `dcf060e6` ax + b = 0                  | v0 à v7 | huit écritures (±b/a)             | l'opposé de la solution ; a/b renversée (avec le signe) ; −b − a |
| `8c173562` ax + b = cx + d             | v0      | cx + b = dx + a ((a − b)/(c − d)) | (a − b)/(c + d) ; (a + b)/(c − d) ; (b − a)/(c − d) (signe)      |
| `5e2db3d1` tarifs                      | v1      | b + ax = cx (b/(c − a))           | b/(c + a) ; b/c ; b/a                                            |
| `5e2db3d1` nombre pensé                | v3      | ax + b = cx + d ((d − b)/(a − c)) | (b − d)/(a − c) (signe) ; (d − b)/(a + c) ; d − b (non divisé)   |
| `5e2db3d1` cuves                       | v4      | b + ax = d + cx ((d − b)/(a − c)) | (d − b)/(a + c) ; d − b (non divisé) ; (d + b)/(a − c)           |
| `b5fb27b0` x + a = c (Préparation, 5e) | v0 à v3 | x + a = a + b (b)                 | 2a + b (ajouté) ; −b (signe) ; a + b (le second membre recopié)  |
| `aca32223` ax = c (Préparation, 5e)    | v0, v1  | ax = ab (b)                       | ab − a (soustrait) ; a × ab (multiplié) ; ab (le second membre)  |

Une erreur qui peut valoir la bonne réponse, une autre erreur de la case, ou un quotient décimal illimité sur un
tirage est gardée par un `{{if}}` (repli sur une autre vraie erreur) ou retirée, et le journal le dira. Un agent
`pedagogy-expert` (Sonnet) pour les 9 publiés ; contrôle par script que seuls `expectedErrors` et les specs ajoutées
changent.

## Lot écrit (2026-12-21)

- Générateurs : `questions/series-4e-equations.py` → 22 modèles dans `scripts/questions/4-series-equations/` ;
  `questions/series-4e-equations-erreurs.py` (agent `pedagogy-expert`, Sonnet) → les 9 publiés exportés de la prod
  (`scripts/questions/4-series-equations-publies/`) complétés dans `scripts/questions/4-series-equations-erreurs/`
  (86 specs ajoutées ; contrôle contre l'export : seuls `expectedErrors` et `testSpecs` changent), lot
  `equations-erreurs-4` dans `update-published-questions.ts`.
- `question:specs` : 31 fichiers importables, specs vertes, aucun avertissement « aucune erreur prévue » sur les
  variations retenues. Erreurs vérifiées sur tous les tirages (`soucis : 0`). Simulation contre la prod : 22 à créer,
  0 homonyme ; `update-published-questions --lot equations-erreurs-4` : 9 cibles prêtes.
- Base locale : 22 brouillons (copie) ; aperçus admin (`pnpm voir`) de T1, T2, AL1 (iPhone et SE), AL2 : feuille de
  tableur verticale, programme, formules rendus, 0 erreur de console.
- **Écarts à la phase 0** :
  - AL1, AL2 : boucle écrite « tant que … ≠ … » au lieu de « répéter jusqu'à ce que … = … » : la ligne de la
    condition sortait du cadre sur téléphone. AL2 v0 : options `≠` (piège `<` au lieu de `>`).
  - `5e2db3d1` v1 et v4 : une quatrième erreur prévue, en tête (v1 « b non divisé », v4 l'erreur de signe, comme v3) :
    sans elle, des tirages n'avaient aucune erreur valide (26 sur 504 en v1).
  - Ordre des erreurs revu (les erreurs sans garde d'abord, pour que chaque repli vise une erreur placée avant) ;
    contenus inchangés. `dcf060e6` : troisième erreur « σb − a », σ selon le signe de l'écriture.
  - Gardes `{{if}}` (doublon inerte sur les tirages où l'erreur tomberait juste, sur une autre erreur, ou sur un décimal
    illimité) : `53b5e68d` et `aca32223` (ab − a, a = b = 2) ; `4466d293` (a + b ; b/a quand le quotient est illimité,
    49 tirages sur 128) ; `d80e2e02` (2a + b et a, quand b = −a ou a = b) ; `b5fb27b0` (2a + b, a + b) ; `dcf060e6`
    (a = 2, b = 4) ; `5e2db3d1` v1, v3, v4 (quotients non entiers, très fréquents : la réponse attendue est un nombre
    de séances ou de minutes). `6a60ed10`, `8c173562` : aucune garde.

## Journal

- 2026-12-21 : chapitre retrouvé, 4 points relevés, 31 modèles exportés et lus (15 retenus) ; erreurs prévues
  manquantes relevées ; page unique créée, validation demandée.
- 2026-12-21 : découpage et composition validés (« je valide », les 5 recommandations) ; phase 0 du lot proposée.
- 2026-12-21 : phase 0 validée (« oui ») ; lot écrit (22 neufs, 9 publiés complétés), essai local, PR du lot.
- 2026-12-21 : PR du lot #4391 mergée ; worktree de rangement ouvert, brouillons demandés à David.
- 2026-12-21 : brouillons créés par David, rangement mergé (#4396) et migré (avec trois migrations d'autres sessions, prévenues), erreurs des 9 publiés écrites en prod ; relecture demandée.
- 2026-12-21 : relecture validée par David (« je valide ») ; simulation de `publier-lot` : 22 brouillons passent le contrôle.
- 2026-12-21 : 19 séries créées en prod par David (19 rattachées, 0 chapitre lié ; vérifié : aucune série typée sans notion
  ni partie), PR #4400 mergée ; chantier clos, journal archivé.
- 2026-12-21 : Préparations des années suivantes complétées en prod (David, « oui ») : 3e équations (+ 3 cartes), 2de équations
  (+ 2), 3e statistiques (+ 3 cartes du chapitre 9) ; branche `feat/preparations-cours-4e`.
