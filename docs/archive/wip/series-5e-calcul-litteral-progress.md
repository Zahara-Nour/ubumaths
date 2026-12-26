# Chantier `series-5e-calcul-litteral` — séries « Je vérifie que j'ai compris », Calcul littéral (5e)

## Reprendre ici

_Mis à jour le 2026-12-21 : chantier clos, journal archivé._

- **État** : fini — 36 séries en prod (`5-calcul-litteral.json`), 33 modèles neufs publiés, 17 publiés complétés,
  « écriture simplifiée » fusionnée dans « réduction », 6 cartes de 5e en tête de deux Préparations de 4e ·
  **Prochaine action** : aucune (chapitre suivant : `/series-chapitre 5`) · **En attente de David** : rien ·
  **Pièges** : une migration qui change l'arbre va dans `TREE_CHANGES` (`tests/helpers/database/later-migrations.ts`)
  · **Worktree / branche** : aucun.

---

Skill `series-chapitre`, niveau `5`, chapitre 11 du [journal d'année](../../wip/cinquieme-progress.md).

## Chapitre (prod, lecture seule, 2026-12-21)

- Modèle de chapitre **« Écrire une règle pour tous les nombres : le calcul littéral »**,
  `f9a03ec7-8286-4446-a991-322675913099`, grades `5`, `draft`, six sections dont « Préparation » (`0a18cb07`).
  Chapitres de classe liés : **0**. Aucune série rattachée.
- 14 points reliés. Arbre (`curriculum_points.node_id`) : 5-034, 5-124, 5-037, 5-040 (démonstration), 5-041, 5-042 →
  « Calcul littéral » (`ce9818ba`, sous Algèbre) ; 5-033, 5-035, 5-036 → « substitution » (`2c5a0016`) ; 5-039 →
  « réduction » (`59d5a739`) ; 5-107 → « développement » (`f5dfa3d0`) ; 5-038 → « factorisation » (`2c0359a2`) ; ces
  quatre nœuds sont sous « Calcul littéral ». 5-102, 5-103 (algorithme) → « Variables et instructions » (`506c3771`).
- BO : démonstration 5-040 (générale, « démontrer une propriété générale par le calcul littéral ») ; aucun
  approfondissement ; automatismes : suites de motifs évolutifs.

## Inventaire (prod, publiés, 2026-12-21)

Export dans le scratchpad, lu variation par variation.

| Groupe visé        | 5e (publiés)                                                                          | Autres niveaux utiles                |
| ------------------ | ------------------------------------------------------------------------------------- | ------------------------------------ |
| Écrire une formule | 9815bed5 (6 var.), 61ffb696 (5), eca43ba8 (6, choix)                                  | 050c8807 v2 (4e, maison)             |
| Calculer la valeur | d0e52256, 6f196b0c, 11aa8848, 027d1e21, e1f18ff5 (5-033) ; 4cf28652, 57bf8629 (blocs) | 554496dd (4e, négatifs : écarté)     |
| Tester une égalité | 13d31ece (4, choix), 8263693b (2, choix)                                              | —                                    |
| Somme ou produit   | ee9256c0 (5, choix)                                                                   | —                                    |
| Réduire            | 9356e80e, 378f7535, 8af22815, ac5d0413, 08a3f943, 7410800b                            | —                                    |
| Développer         | d4679e2d (8), 2f556139 (4)                                                            | 3e, 4e : hors 5e                     |
| Factoriser         | e66089e0, 9231b54b, 1e68327e                                                          | 3e, 4e : hors 5e                     |
| Prouver ou réfuter | c18da717 (6, choix, 5-041)                                                            | 43c4f21f (4e, démonstration, 5 var.) |

**Aucun Cours ni Méthode de 5e.** **17 publiés de 5e retenus sans aucune erreur prévue** (liste `SANS_ERREUR` de la
composition). **3 publiés de 5e sans point** (rangés sous « réduction ») : `08a3f943`, `7410800b`, `8af22815`.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-21)

Données : [`questions/series-5e-calcul-litteral-composition.py`](../../wip/questions/series-5e-calcul-litteral-composition.py)
(totaux par script). Page à cocher : https://claude.ai/artifact/HwJgQQN3iprZLFZysJAGmL.

| Partie                               | Groupes (rangement) · types                                                                                                                                                    | Séries |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------ |
| 1. Écrire et calculer une expression | Écrire une formule C A P (« Calcul littéral ») · Calculer la valeur d’une expression C M A Alg P (« substitution ») · Tester une égalité C M A (« substitution ») · Bilan (15) | 12     |
| 2. Transformer une expression        | Somme ou produit C M A (« Calcul littéral ») · Réduire C M A P (« réduction ») · Développer C M A P · Factoriser C M A P · Bilan (20)                                          | 16     |
| 3. Prouver avec des lettres          | Prouver ou réfuter C M D A Alg P (« Calcul littéral ») · Bilan (4)                                                                                                             | 7      |
| Préparation                          | « Formules, distributivité et motifs avant la 5e » : 6aef6255 v0, 0d55c1de v0, 533bb8d0 v0 (6e), 26d4c7c5, 98f54315 v1 (CM2), 5a9211c9 (carte), 3ffa86cd (CM2), 39bafe0e v0    | 1      |

35 séries typées + 1 de Préparation, **163 questions + 8 cartes** dans le bloc (compte du script) ; Préparation
7 questions + 1 carte. **33 modèles à écrire** (`grades: ['5']`) : 8 cartes, 8 vrai/faux, 7 Méthodes, 1 Application,
7 Problèmes, 1 Démonstration à ranger, 1 Algorithme (conjecture, 5-042). Les séries « Somme ou produit » et
« Calculer la valeur » portent un nom de groupe (le nœud n’est pas le groupe), comme les autres.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. `niveauxPreparation: ["6", "CM2"]`, et `niveauxAcceptes: ["4"]` pour `43c4f21f` (Démonstrations, ses 5 variations
   ne demandent que réduire et factoriser) et `050c8807` v2 (aire de la maison) ? Recommandation : oui.
3. Erreurs prévues des 17 publiés de 5e repris, dans le lot de ce chapitre (gros lot : un générateur par partie,
   confié à des agents) ? Recommandation : oui.
4. Poser le point 5-039 (réduire) sur les 3 publiés sans point (`08a3f943`, `7410800b`, `8af22815`) dans la
   migration de rangement du lot ? Recommandation : oui.

### Réponse de David (2026-12-21)

« je valide », en réponse au message qui donnait une recommandation pour chacune des quatre questions (lu comme aux
chapitres précédents) : composition validée ; **2. oui** (`niveauxPreparation: ["6", "CM2"]`, `niveauxAcceptes: ["4"]`
pour `43c4f21f` et `050c8807` v2) ; **3. oui** (erreurs prévues des 17 publiés de 5e dans ce lot) ; **4. oui** (point
5-039 sur `08a3f943`, `7410800b`, `8af22815`, dans la migration de rangement).

## Lot des modèles : phase 0 (proposée le 2026-12-21)

33 modèles neufs, en brouillon, `grades: ['5']`, un point de 5e par modèle, rangés sur le nœud de leur point (lu en
prod, tous sur leur nœud : « Calcul littéral » `ce9818ba` pour 5-034, 5-037, 5-040, 5-041, 5-042 ; « substitution »
`2c5a0016` pour 5-035, 5-036 ; « réduction » `59d5a739` pour 5-039 ; « développement » `f5dfa3d0` pour 5-107 ;
« factorisation » `2c0359a2` pour 5-038). **Titres grepés en prod le 2026-12-21 : aucun pris** (ceux des brouillons de
4e, « Cours : vrai ou faux sur le développement », « Problème : calculer vite en développant »…, évités). Question
d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

Formes : **Cours** = 8 cartes (`courseCard`, chacune un modèle à part, non évaluable) et 8 vrai/faux,
`intent: "course"` ; **Méthodes** = choix **simple**, sans calcul, `intent: "method"` ; **D1** = étapes à ranger,
`intent: "proof"` ; **AL1** = choix sur un bloc `scratch` (ou `tableur`), `intent: "algorithm"` ; Applications et
Problèmes à saisie. Chaque variation a un coup de pouce et une correction en étapes (sans « 1. » en tête). Énoncés
selon [enonces-redaction.md](../../pratiques/enonces-redaction.md) : phrases à trou ; consigne commune (`Calcule.`,
`Écris.`, `Développe.`) en `exerciseInstruction` seulement quand l'énoncé n'est que la formule ; `$$…$$` seulement
seule ou en fin de phrase. Variables : jamais `e` ni `i`. Erreurs prévues : trois par case à écrire, vérifiées par
script sur tous les tirages (aucune n'égale la bonne réponse ni une autre erreur de la case ; sinon garde `{{if}}` vers
une autre vraie erreur) ; les choix, vrai/faux et étapes à ranger n'en reçoivent pas, le piège de chaque option va dans
la correction.

| Id  | Titre                                                               | Point | Variations (détail : composition)                               |
| --- | ------------------------------------------------------------------- | ----- | --------------------------------------------------------------- |
| C1  | Carte : écrire une formule avec une lettre                          | 5-034 | carte                                                           |
| C2  | Cours : vrai ou faux sur l'écriture d'une formule                   | 5-034 | 4 : 3n = 3 + n ; n × n = 2n ; n + n + n = 3n ; 5 × n s'écrit 5n |
| A1  | Écrire une formule en deux temps                                    | 5-034 | 3 : 3(n + 1) ; 2n + 5 ; (n + 1)²                                |
| P1  | Problème : écrire une formule en situation                          | 5-034 | 3 : prix a n + b ; âge n + k ; périmètre 4x + 2a                |
| P2  | Problème : la formule d'un motif                                    | 5-034 | 2 : allumettes 3n + 1 ; croix de jetons 4n + 1 (figure)         |
| C3  | Carte : calculer une expression pour une valeur                     | 5-035 | carte                                                           |
| C4  | Cours : vrai ou faux sur le calcul d'une expression pour une valeur | 5-035 | 4 : 3x = 34 ; x² = 10 ; 2x + 1 = 11 ; 4x² = 144 (nombres tirés) |
| M1  | Méthode : calculer une expression pour une valeur                   | 5-035 | 3 : 5 × 3 ; 3² d'abord ; 3 × x d'abord                          |
| P3  | Problème : utiliser une formule                                     | 5-035 | 3 : taxi 2x + 4 ; aire c² ; allumettes 3n + 1                   |
| C5  | Carte : tester une égalité                                          | 5-036 | carte                                                           |
| C6  | Cours : vrai ou faux sur le test d'une égalité                      | 5-036 | 3                                                               |
| M2  | Méthode : tester une égalité                                        | 5-036 | 2                                                               |
| C7  | Carte : somme ou produit                                            | 5-037 | carte                                                           |
| C8  | Cours : vrai ou faux sur somme ou produit                           | 5-037 | 3                                                               |
| M3  | Méthode : somme ou produit ?                                        | 5-037 | 2                                                               |
| C9  | Carte : réduire une expression                                      | 5-039 | carte                                                           |
| C10 | Cours : vrai ou faux sur la réduction                               | 5-039 | 4                                                               |
| M4  | Méthode : réduire une somme                                         | 5-039 | 2                                                               |
| P4  | Problème : réduire un périmètre                                     | 5-039 | 2 : triangle 4x + a ; rectangle 8x + 2b (figure)                |
| C11 | Carte : développer avec k(a + b)                                    | 5-107 | carte                                                           |
| C12 | Cours : vrai ou faux sur le développement avec k(a + b)             | 5-107 | 4                                                               |
| M5  | Méthode : développer avec k(a + b)                                  | 5-107 | 2                                                               |
| P5  | Problème : développer pour calculer vite                            | 5-107 | 2 : 7 × 102 ; aire k(x + b) développée                          |
| C13 | Carte : factoriser avec k(a + b)                                    | 5-038 | carte                                                           |
| C14 | Cours : vrai ou faux sur la factorisation avec k(a + b)             | 5-038 | 3                                                               |
| M6  | Méthode : factoriser avec k(a + b)                                  | 5-038 | 2                                                               |
| P6  | Problème : factoriser pour calculer vite                            | 5-038 | 2 : 37 × 8 + 37 × 2 ; prix k a + k b                            |
| C15 | Carte : prouver ou réfuter                                          | 5-040 | carte                                                           |
| C16 | Cours : vrai ou faux sur exemple, contre-exemple et preuve          | 5-041 | 4                                                               |
| M7  | Méthode : prouver ou réfuter                                        | 5-040 | 3                                                               |
| D1  | Prouver avec des lettres : étapes à ranger                          | 5-040 | 2 : programme qui double ; trois consécutifs, multiple de 3     |
| AL1 | Conjecturer avec un programme                                       | 5-042 | 2 : « toujours le double » ; « toujours le nombre plus 5 »      |
| P7  | Problème : deux programmes de calcul                                | 5-040 | 2 : k(x + a) − k a = k x ; 3(x + a) = 3x + 3a                   |

**Erreurs prévues des modèles neufs** (cases à écrire) :

| Modèle | Case                | Erreurs prévues                                                |
| ------ | ------------------- | -------------------------------------------------------------- |
| A1     | 3(n + 1)            | 3n + 1 (parenthèses oubliées) ; 3 + n + 1 ; n + 3              |
| A1     | 2n + 5              | 2(n + 5) ; 2 + n + 5 ; 7n                                      |
| A1     | (n + 1)²            | n² + 1 ; n + 1² (= n + 1) ; 2(n + 1)                           |
| P1     | a n + b             | (a + b) n ; a + n + b ; a n                                    |
| P1     | n + k               | k n ; n − k ; k                                                |
| P1     | 4x + 2a             | 2x + a (demi-périmètre) ; 4x + a ; x(x + a)                    |
| P2     | 3n + 1              | 4n (côtés de chaque carré) ; 3n ; n + 3                        |
| P2     | 4n + 1              | 5n ; 4n ; n + 4                                                |
| P3     | taxi 2x + 4         | (2 + 4) × x ; 2 + x + 4 ; 2 × (x + 4)                          |
| P3     | aire c²             | 2 × c ; 4 × c ; c + 2                                          |
| P3     | allumettes 3n + 1   | 3 × (n + 1) ; 4 × n ; 3 × n                                    |
| P4     | 4x + a              | 3x + a (un x oublié) ; 4x ; 4x + 2a                            |
| P4     | 8x + 2b             | 4x + b (demi-périmètre) ; 8x + b ; 3x(x + b)                   |
| P5     | 7 × 102             | 7 × 100 + 2 = 702 ; 7 × 12 = 84 ; 7 × 100 = 700                |
| P5     | k(x + b) développée | k x + b ; k + x + b ; x + k b                                  |
| P6     | 37 × 8 + 37 × 2     | 37 × 8 + 2 ; 37 + 10 ; 37 × 16                                 |
| P6     | prix k a + k b      | k × a + b ; a + b ; k + a + b                                  |
| P7     | k(x + a) − k a      | k x + k a (soustraction oubliée) ; x + a k − k a = x ; k x − a |
| P7     | 3(x + a) développé  | 3x + a ; x + 3a ; 3 + x + a                                    |

**Erreurs prévues des 17 publiés de 5e** (`export-question-templates.ts`, puis `update-published-questions.ts` lancé par
David ; un générateur par partie, confié à des agents `pedagogy-expert`, puis contrôle par script : seuls
`expectedErrors` et les specs ajoutées changent) :

| Modèle                            | Var.   | Erreurs prévues                                                                                                                                                              |
| --------------------------------- | ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `9815bed5` formules en mots       | v0–v5  | double : n², n + 2, 2 + n · triple : n³, n + 3, 3 + n · moitié : 2n, n − 2, 2/n · carré : 2n, n + 2, n³ · successeur : n − 1, 2n, n + 2 · prédécesseur : n + 1, 1 − n, n − 2 |
| `61ffb696` périmètre et aire      | v0–v4  | 4c : c + 4, c⁴, 2c · c² : 4c, 2c, c + 2 · L × l : 2(L + l), L + l, 2 × L × l · 2(L + l) : L × l, L + l, 2L + l · 3a : a + 3, a³, 4a                                          |
| `d0e52256` k x, k + x             | v0–v3  | produit : nombres accolés (k et v écrits côte à côte), k + v, k · somme : k × v, nombres accolés, k                                                                          |
| `6f196b0c` a x + b, deux lettres  | v0–v2  | r q accolés + s, r × (q + s), r + q + s · deux lettres : nombres accolés, s + u + r + q, (s u + r) q                                                                         |
| `027d1e21` avec un carré, un cube | v0–v3  | a x² : (a x)², 2 a x, a + x² · − b : idem − b · (a x)² − b : a x² − b, 2 a x − b, a² x − b · x³ + b : 3x + b, x² + b, x³ − b                                                 |
| `e1f18ff5` carré d'un décimal     | v0–v2  | 2x, virgule mal placée (X²/10), X² (virgule oubliée) ; avec a et + b, les mêmes                                                                                              |
| `9356e80e` q x ± r x              | v0, v1 | (q ± r) x², q r x (produit des nombres), q ± r (lettre oubliée)                                                                                                              |
| `378f7535` s + q x + r x          | v0–v5  | (s + q + r) x (tout additionné), (q ± r) x² + s, (q ± r) x (nombre oublié)                                                                                                   |
| `8af22815` deux lettres           | v0–v2  | tout sur une lettre, (q + r + t + u) p ; lettres au carré, (q + r) p² + (t + u) s² ; un groupe oublié                                                                        |
| `ac5d0413` relatifs               | v0     | (q + r) p², signe de r changé, q + r (lettre oubliée)                                                                                                                        |
| `08a3f943` réduire un produit     | v0–v5  | nombres additionnés (3 × z × 3 → 6z), z × z → 2z (v3–v5), lettre oubliée                                                                                                     |
| `7410800b` x × x, x × x × x       | v0, v1 | carré : 2x, x, x + 2 · cube : 3x, x², x + 3                                                                                                                                  |
| `d4679e2d` k(a + b)               | v0–v7  | second terme non multiplié, signe du second produit changé (v4–v7 : + au lieu de −), tout multiplié (p q r au lieu de p q + p r)                                             |
| `2f556139` facteur décimal        | v0–v3  | second terme non multiplié, virgule du second produit mal placée, signe changé (v1, v3) ou x non multiplié                                                                   |
| `e66089e0` facteur commun         | v0–v5  | l'autre facteur (b ou c), le terme entier (a × b), la somme des facteurs non communs                                                                                         |
| `9231b54b` factoriser             | v0–v5  | facteur gardé dans la parenthèse (a(a b + a c)), un terme non divisé, signe changé (v2, v3, v5) ou la mauvaise lettre en facteur                                             |
| `1e68327e` (a ± b) x              | v0–v5  | case 3 seule : a × b, a ∓ b, virgule mal placée (v1–v5 décimaux) ; cases 1 et 2 (recopier un nombre) : aucune erreur d'élève prévisible, avertissement gardé                 |

Les modèles empruntés à la 4e (`43c4f21f`, `050c8807`) ont déjà leurs erreurs prévues sur les cases à écrire.

### Question posée à David

Phase 0 du lot : oui ? Recommandation : oui.

**Réponse de David (2026-12-21)** : « oui ». Phase 0 du lot validée.

## Lot écrit (2026-12-21)

- Worktree `../ubumaths-wt-series-5e-calcul-litteral`, branche `feat/series-5e-calcul-litteral`, PR #4374 (mergée).
- Générateurs `questions/series-5e-calcul-litteral-p1.py`, `-p2.py`, `-p3.py` (écrits par trois agents
  `pedagogy-expert`, relus) : 33 modèles dans `scripts/questions/5e-series-calcul-litteral/`, **33/33
  `question:specs` en code 0**, sans avertissement ; tirages des saisies vérifiés (137 + 728 + 72 : aucune erreur
  sur la bonne réponse, aucune paire d'erreurs d'une case égale).
- Erreurs des publiés : `-erreurs-p1.py`, `-erreurs-p2.py`, instantané `5e-series-calcul-litteral-publies/`, sortie
  `5e-series-calcul-litteral-erreurs/`, lot `calcul-litteral-erreurs-5` d'`update-published-questions.ts`. 75 723 +
  20 102 tirages vérifiés ; **17/17 en code 0** ; seul avertissement : `1e68327e` cases 1 et 2 (validé). Contrôle par
  script : seuls `expectedErrors` et les specs ajoutées changent. Simulation contre la prod : 17 à modifier, specs
  ajoutées rouges sur le contenu actuel, vertes sur les fichiers.
- Simulation `create-questions` contre la prod : 33 à créer, 0 déjà en base. Essai local (copie dans le scratchpad) :
  33 brouillons ; aperçu admin (`pnpm voir`) de P2 (motif d'allumettes), P4 (rectangle et ses côtés), AL1 (programme
  Scratch et tableau), D1 (étapes à ranger) : 0 erreur de console.

### Écarts à la phase 0 (à valider)

1. A1, P1, P2 : toute écriture juste acceptée (`form: 'off'`, réglage du modèle entier) : 3n + 3 pour 3(n + 1). Donc
   le périmètre de P1 v2 est juste même non réduit, 2(2x + 3) : la réduction vient en partie 2 ; la correction montre
   la forme réduite. (`3 × (n + 1)` reste « forme non optimale » : le × se sous-entend.)
2. `9815bed5` : « 2 + n » et « 3 + n » valent n + 2 et n + 3 (jamais lues) ; remplacées par n/2 et n/3.
3. P5 v0 : k × 102 avec k tiré de 3 à 9 (7 × 102 est un des tirages), une seule case (le total) ; P6 v0 et v1 tirés
   (n de 12 à 98 ; a de 3 à 7, b = 10 − a, sinon deux erreurs égales).
4. AL1 : programme en bloc Scratch, résultats pour 1 à 4 dans un tableau (le bloc tableur ne sait pas seulement
   afficher) ; pièges retouchés pour ne pas être vrais (« toujours pair » l'est pour 1 à 4 : la question demande la
   conjecture qui prévoit le résultat pour tout nombre) ; v1 : k x + 5 − (k − 1)x = x + 5.
5. P7 v0 : le programme B (multiplier par k) est montré à côté du programme A.
6. Pièges des choix complétés là où la composition en donnait deux (M1, M2, M3, M4) ; M7 garde trois options.
7. Erreurs des publiés précisées : `08a3f943` complété à trois erreurs ; `9231b54b` « la mauvaise lettre en facteur »
   devient « un facteur qui n'est que dans un terme » (une seule lettre dans ces expressions) ; `1e68327e` v0
   (entiers) : deux erreurs seulement, la virgule mal placée n'existe pas pour un entier ; gardes `{{if}}` vers une
   autre vraie erreur là où deux erreurs ou une erreur et la réponse coïncident sur un tirage (`9356e80e`,
   `378f7535`, `ac5d0413`, `08a3f943`, `1e68327e`, `d0e52256`, `6f196b0c`, `027d1e21`, `e1f18ff5`).
8. P4 rangé sous 5-039 seul (un point par modèle).

Question à David : ces écarts, oui ? Recommandation : oui.

Réponse de David (2026-12-21) : « oui ».

## Journal

- 2026-12-21 : chapitre retrouvé (14 points, 0 classe liée), inventaire, découpage et composition proposés (page à
  cocher). Journal d'année : chapitre 11 en cours.
- 2026-12-21 : composition validée (« je valide », recommandations comprises). Phase 0 du lot proposée.
- 2026-12-21 : phase 0 validée (« oui »). Worktree ouvert, instantané des 17 publiés ; cinq agents `pedagogy-expert`
  écrivent les générateurs (trois pour les neufs, deux pour les erreurs des publiés).
- 2026-12-21 : lot écrit et vérifié (50/50 `question:specs` en code 0, simulations prod, essai local, aperçus). PR
  #4374. Écarts à la phase 0 soumis à David.
- 2026-12-21 : écarts validés (« oui ») ; #4374 mergée à la main (diff > 20 000 lignes) ; worktree `-rangement`.
- 2026-12-21 : David a créé les 33 brouillons en prod (ids dans les fichiers du worktree `-rangement`) et mis à jour
  les 17 publiés (17 modifiés, relus conformes). `7410800b` est sous « écriture simplifiée » (pas « réduction ») :
  5-039 y serait refusé ; question posée à David (recommandation : le laisser sans point de 5e).
- 2026-12-21 : David refuse 5-034 (modélisation) ; pour lui les 4 modèles de 5e sans point d'« écriture simplifiée »
  (`7410800b`, `6fbf1ab2`, `077c01e0`, `33b1b496`) sont de la réduction. **Décision (« oui ») : fusionner « écriture
  simplifiée » (`ab358f48`) dans « réduction » (`59d5a739`, nom gardé)** : ses 8 modèles, ses 2 exercices et le point
  3-012 y passent, l'ancien nœud est archivé ; 5-039 posé sur les 4 modèles de 5e. Migration écrite à la main dans la
  PR de rangement.
- 2026-12-21 : question d'accès tranchée par David (personne ne gagne ni ne perd d'accès). Migration générée
  `20261221081601_…_rangement_tags` (33 brouillons + 5-039 sur `08a3f943`, `8af22815`) ; fusion écrite à la main
  `20261221081901_…_rangement_fusion_ecriture_simplifiee` (8 modèles, 2 rangements d'exercices, point 3-012, nœud
  archivé, 5-039 sur les 4 de 5e), test 18/18, rouge sans elle. La fusion cassait les tests qui rejouent d'anciennes
  migrations sur l'arbre actuel : `treeOfItsTime` / `TREE_CHANGES` (`tests/helpers/database/later-migrations.ts`)
  rejoue chacune dans l'arbre de son époque ; seeds retouchés (`ARCHIVES_DEPUIS`, `RERATTACHES_DEPUIS`).
  `security-auditor` : rien de bloquant (écart L234 au registre, générateur) ; `code-reviewer` : corrigé.
- 2026-12-21 : #4385 mergée ; `db:migrate` par David (les deux migrations seules). Vérifié en prod : source archivée
  et vide, 3-012 sur « réduction », 2 exercices déplacés, 33 brouillons de 5e rangés et tagués, 13 modèles de
  « réduction » portent 5-039. Relecture demandée.
- 2026-12-21 : relecture validée par David (« je valide ») ; simulation `publier-lot` : 33 brouillons passent ;
  publication demandée à David.
- 2026-12-21 : 33 modèles publiés (statut relu). Fichier des séries (worktree `-fichier`, générateur
  `questions/series-5e-calcul-litteral-fichier.py`) : 36 séries, 179 items (163 questions + 8 cartes + Préparation 8) ; simulation prod : 36 prêtes, 0 refus, 0 chapitre lié ; essai local (« Calcul littéral 5e (essai) », classe
  6B West Bay) : 36 enregistrées, rattachées, publiées, relance sans écriture ; page du chapitre côté prof vue,
  0 erreur de console. Écriture en prod demandée à David.
- 2026-12-21 : `--publier` par David : 36 séries enregistrées et rattachées au modèle (0 chapitre lié, donc 0
  publication) ; vérifié en prod (36 rattachements, seule la Préparation sans notion). Fichier commité avec ses ids.
- 2026-12-21 : Préparations de 4e complétées (« oui » de David) : `7be2717d`, `b97344e7` en tête de « Programmes de
  calcul et formules de 5e » ; `1155fc26`, `51323225`, `85433dfd`, `f20431d6` en tête de « Réduire, développer et
  factoriser en 5e » ; `--publier` par David (1 complétée chacune), vérifié en prod. `cinquieme-progress` coché,
  `quatrieme-progress` à jour. Chantier clos, journal archivé.
