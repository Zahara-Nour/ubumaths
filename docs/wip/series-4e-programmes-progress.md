# Chantier `series-4e-programmes` — séries « Je vérifie que j'ai compris », les programmes de calcul (4e)

## Reprendre ici

_Mis à jour le 2026-12-19 : relecture validée, publication attendue ; fichier des séries prêt et essayé._

- **État** : David a validé la relecture des 12 brouillons ; simulation `publier-lot` : 12 passent. Fichier des
  séries `scripts/series/chapitres/4-programmes.json` (16 séries, 91 items dont 4 cartes) écrit et commité sur la
  branche `feat/series-4e-programmes-fichier` ; essai local fait (modèle « Programmes de calcul 4e (essai) »,
  `4e4e0000-…-0006`, chapitre `…-0007` : 16 séries enregistrées, rattachées, publiées ; relance sans écriture ;
  capture côté prof sans erreur) · **Prochaine action** : quand les 12 sont publiés, simulation contre la prod, puis
  `--publier` par David, vérification, PR, merge · **En attente de David** : `publier-lot.ts --dir
scripts/questions/4e-series-programmes --publier` depuis le dépôt principal · **Worktree / branche** :
  `../ubumaths-wt-series-4e-programmes-fichier`, `feat/series-4e-programmes-fichier`.

---

Skill `series-chapitre`, niveau `4`, chapitre 6 du journal d'année ([quatrieme-progress.md](quatrieme-progress.md)).

## Chapitre (prod, lecture seule, 2026-12-19)

- Modèle de chapitre **« Suivre et remonter un calcul : les programmes de calcul »**,
  `b95ee0da-4949-457f-9464-247fb935ad2e`, grades `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 7 points reliés : **4-060** (appliquer un programme à un nombre), **4-081** (à une variable), **4-061** (remonter
  un programme), **4-062** (produire une formule), **4-063** (représenter par un graphique), **4-064** (formule,
  graphique et tableau traduisent la dépendance), tous sur le nœud « Généralités sur les fonctions » `acb6a17e` (sous
  « Fonctions ») ; **4-067** (manipuler une variable), nœud « variables et affectation » `151ff8c9` (Algorithmique).
- Sous-notions de « Généralités sur les fonctions » (images et antécédents, variations, signe…) : aucune ne convient.
  Le nœud « programmes de calcul » `bd13a6e2` (Algèbre › Premiers pas algébriques) range les modèles de CM1-CM2, pas
  les points de 4e.
- BO : ni démonstration ni approfondissement ; un point d'algorithmique (4-067) → une série Algorithmes. Journal
  d'année : reprendre `d43fda5a` (« Modifier un programme avec condition », 4-069) dans cette série.

## Inventaire (prod, publiés, 2026-12-19)

| Série visée                   | Publiés de 4e                                                    | Empruntables (5e)                                 | Manque                   |
| ----------------------------- | ---------------------------------------------------------------- | ------------------------------------------------- | ------------------------ |
| Appliquer un programme        | `edcc194a` (4 var., 4-060), `15dd2a0f` (4 var., 4-081)           | `091c2784` (traduire en expression) : Préparation | Cours, Méthodes          |
| Remonter un programme         | `bd2aa548` (4 var., 4-061 ; v2 = choix « que faire en premier ») | —                                                 | Cours, Méthodes (calcul) |
| Programmer avec une variable  | `20cb9b55` (5), `01109f75` (3), `25991652` (3), `d43fda5a` (3)   | `57bf8629`, `6bf5ca7e`, `4cf28652` (écartés)      | —                        |
| Écrire une formule            | `cb545bd7` (7 var., 4-062)                                       | `2cc9db57`, `eca43ba8`, `9815bed5` : Préparation  | Cours, Méthodes          |
| Formule, tableau et graphique | `46ca97e7` (4 var., 4-063), `e678f1d0` (5 var., 4-064)           | `5e4f9ecf` (tableau de valeurs) : Préparation     | Cours, Méthodes          |

Sans erreur prévue (`question:specs --template`, numéros depuis 0) : `edcc194a` v2 ; `bd2aa548` v3 ; `15dd2a0f` v0,
v1, v3 ; `cb545bd7` v2 ; `20cb9b55` v0, v1, v2 ; en 5e, `2cc9db57` v0–v3 et `5e4f9ecf` v0–v2 (toutes cases).
Toutes les specs vertes. Choix (v2 de `15dd2a0f`, v3 d'`edcc194a`, v4 de `cb545bd7`…) : pas d'erreur prévue possible.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-19)

Données : [`questions/series-4e-programmes-composition.py`](questions/series-4e-programmes-composition.py).
Page unique : https://claude.ai/artifact/QGokenfALQVmL6VT2Vog7S (découpage et composition en tête, puis les 14
modèles publiés retenus).

| Partie                | Groupe                           | Notion                        | Types                           |
| --------------------- | -------------------------------- | ----------------------------- | ------------------------------- |
| Programmes de calcul  | Appliquer un programme de calcul | Généralités sur les fonctions | Cours · Méthodes · Applications |
| Programmes de calcul  | Remonter un programme de calcul  | Généralités sur les fonctions | Cours · Méthodes · Applications |
| Programmes de calcul  | Programmer avec une variable     | variables et affectation      | Algorithmes                     |
| Programmes de calcul  | —                                | Généralités sur les fonctions | Bilan                           |
| Relier deux grandeurs | Écrire une formule               | Généralités sur les fonctions | Cours · Méthodes · Applications |
| Relier deux grandeurs | Formule, tableau et graphique    | Généralités sur les fonctions | Cours · Méthodes · Applications |
| Relier deux grandeurs | —                                | Généralités sur les fonctions | Bilan                           |

16 séries (15 du bloc, 1 de Préparation), 87 questions et 4 cartes (`--total`). **12 modèles à écrire**
(`grades: ['4']`) : 4 cartes (C1, C3, C5, C7), 4 Cours vrai/faux (C2, C4, C6, C8), 4 Méthodes (M1 à M4). Bilans :
10 et 9 questions, sans la série Algorithmes. Pas de Problèmes : les situations à modéliser sont les Applications
d'« Écrire une formule ».

### Questions posées à David

1. Préparation « Programmes de calcul et formules de 5e » (7 questions de 5e, sans Cours), `niveauxPreparation: ["5"]` ?
   Recommandation : oui.
2. Série Algorithmes : 8 questions, `d43fda5a` (conditions, 4-069) compris comme le prévoit le journal d'année ;
   écartés `20cb9b55` v2–v3 (compteur de 6) et `01109f75` v1 (table) ? Recommandation : oui.
3. Erreurs prévues des publiés de 4e repris qui n'en ont pas (5 modèles), dans le même lot ; et les deux de 5e de la
   Préparation (`2cc9db57`, `5e4f9ecf`) ? Recommandation : oui pour la 4e ; non pour la 5e (chantier des séries de 5e).
4. Tout le chapitre sous « Généralités sur les fonctions », avec des noms de groupe, faute de sous-notion ? Ou créer
   des sous-notions (« programmes de calcul », « formules ») sous ce nœud, par une migration de l'arbre ?
   Recommandation : garder le nœud tel quel.

### Réponse de David (2026-12-19)

« oui » : découpage et composition validés ; **1. oui** (`niveauxPreparation: ["5"]`) ; **2. oui** (série
Algorithmes de 8 questions) ; **3.** oui pour les 5 publiés de 4e ; la partie 5e (non recommandée) et **4.** (deux
options) sont reposées avec la phase 0, faute de réponse explicite.

## Lot des modèles : phase 0 (proposée le 2026-12-19)

12 modèles neufs, en brouillon, `grades: ['4']`, un point de 4e par modèle, rangés sur le nœud de leur point
(« Généralités sur les fonctions » `acb6a17e`, nœud de 4-060 à 4-064, lu en base). Titres libres en prod (vérifié).
Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

Formes : **Cours** = 4 cartes (`courseCard`, chacune un modèle à part, non évaluable) et 4 vrai/faux,
`intent: "course"` ; **Méthodes** = choix **simple**, sans calcul, `intent: "method"`. Aucun modèle neuf n'a de
case à écriture mathématique : pas d'erreur prévue (cases choix et vrai/faux) ; le piège de chaque option va dans
la correction. Énoncés : phrases à trou plutôt que questions ; aucune consigne commune ne convient (chaque énoncé
porte ses nombres). Nombres tirés ; `$$…$$` seulement en fin de phrase.

| Id  | Titre                                                           | Point | Variations                                                                                                                          |
| --- | --------------------------------------------------------------- | ----- | ----------------------------------------------------------------------------------------------------------------------------------- |
| C1  | Cours : appliquer un programme de calcul (carte)                | 4-060 | carte : étapes dans l'ordre, « le résultat » entre parenthèses, nombre négatif entre parenthèses, lettre → expression               |
| C2  | Cours : vrai ou faux sur l'application d'un programme de calcul | 4-081 | 4 : x + a × b (faux) ; (x + a)² (vrai) ; 2 × (−k) + 1 (vrai) ; « +5 puis ×2 » = « ×2 puis +5 » (faux)                               |
| C3  | Cours : remonter un programme de calcul (carte)                 | 4-061 | carte : ordre inverse, opération réciproque, vérification                                                                           |
| C4  | Cours : vrai ou faux pour remonter un programme de calcul       | 4-061 | 3 : défaire « × a » en soustrayant a (faux) ; défaire d'abord la première étape (faux) ; défaire « − a » en ajoutant a (vrai)       |
| C5  | Cours : une formule qui relie deux grandeurs (carte)            | 4-062 | carte : P(n) se lit « P de n », part fixe ajoutée, part par unité multipliée, diminution soustraite, passer par un exemple          |
| C6  | Cours : vrai ou faux sur une formule P(n)                       | 4-062 | 3 : P(3) = prix de 3 places (vrai) ; P(3) = P × 3 (faux) ; P(n) = (a + b)n avec frais payés une fois (faux)                         |
| C7  | Cours : formule, tableau et graphique (carte)                   | 4-064 | carte : trois façons de dire la dépendance, axes, sens du point (3 ; P(3)), calculer avant de placer                                |
| C8  | Cours : vrai ou faux sur formule, tableau et graphique          | 4-064 | 3 : nombre de places sur l'axe horizontal (vrai) ; (2 ; k) = k places pour 2 € (faux) ; tableau et formule d'accord en n = 2 (vrai) |
| M1  | Méthode : traduire un programme de calcul                       | 4-060 | 3 : (a x + b) × c ; (−k + a)² ; comparer deux programmes en appliquant chacun au même nombre                                        |
| M2  | Méthode : quel calcul pour remonter un programme ?              | 4-061 | 3 : (r − b) ÷ a ; (r + c) ÷ b − a ; (r + b) × a                                                                                     |
| M3  | Méthode : écrire une formule à partir d'une situation           | 4-062 | 3 : passer par 10 places ; frais ajoutés une fois ; a t soustrait du volume de départ                                               |
| M4  | Méthode : passer d'une formule à un tableau ou un graphique     | 4-063 | 3 : placer (k ; P(k)) ; lire l'ordonnée au-dessus de k ; remplacer h dans la formule (h = 1, 3, 6)                                  |

Pièges de chaque option : ceux de la composition (`questions/series-4e-programmes-composition.py`).

**Erreurs prévues des publiés de 4e** (`export-question-templates.ts`, puis `update-published-questions.ts` par
David), trois par case, chacune vérifiée sur tous les tirages (aucune égale à la bonne réponse ni à une autre) :

| Modèle               | Var. | Erreurs prévues                                                                                                  |
| -------------------- | ---- | ---------------------------------------------------------------------------------------------------------------- |
| `edcc194a` appliquer | v2   | × 3 sur le seul dernier terme : 3 × 4x − a ; × 3 oublié : 4x − a ; signe : 3(4x + a)                             |
| `bd2aa548` remonter  | v3   | étapes dans l'ordre : r × a + b ; − b défait en soustrayant : (r − b) × a ; ÷ a défait en divisant : (r + b) ÷ a |
| `15dd2a0f` lettre    | v0   | parenthèses oubliées : a x + b × c ; c sur a x seul : ac x + b ; ordre des étapes : c × a(x + b)                 |
| `15dd2a0f` lettre    | v1   | b non multiplié : ac x + b ; a x non multiplié : a x + bc ; × c pris pour + c : ac x + (b + c)                   |
| `15dd2a0f` lettre    | v3   | « − x » oublié : b x + ab ; a non multiplié : (b − 1)x + a ; « − 1 » au lieu de « − x » : b x + ab − 1           |
| `cb545bd7` formule   | v2   | demi-périmètre : 2x + a ; aire : x(x + a) ; a compté une fois : 4x + a                                           |
| `20cb9b55` variable  | v0   | s0 oublié : k a ; un tour de moins : s0 + (k − 1)a ; un tour de plus : s0 + (k + 1)a                             |
| `20cb9b55` variable  | v1   | un doublement de moins : a × 2ᵏ⁻¹ ; de plus : a × 2ᵏ⁺¹ ; + 2 au lieu de × 2 : a + 2k                             |

`20cb9b55` v2 (compteur au dé) reste sans erreur prévue : écartée de la série.

### Réponse de David (2026-12-19)

« oui » : phase 0 validée ; erreurs prévues des deux modèles de 5e **comprises** (réponse « oui » à « faut-il les
ajouter ? ») ; rangement : tout sous « Généralités sur les fonctions ».

### Reposées à David avec la phase 0 (tranchées ci-dessus)

- Erreurs prévues des deux modèles de 5e de la Préparation (`2cc9db57`, `5e4f9ecf`) dans ce lot ? Recommandation :
  non (chantier des séries de 5e).
- Rangement : tout sous « Généralités sur les fonctions » avec des noms de groupe (recommandé), ou des sous-notions
  neuves par une migration de l'arbre ?

## Journal

- 2026-12-19 : chapitre retrouvé (7 points, 0 classe liée), inventaire, découpage et composition proposés (page à
  cocher). Journal d'année : chapitre 5 coché (12 séries), chapitre 6 en cours.
- 2026-12-19 : composition validée (« oui ») ; phase 0 du lot proposée (12 neufs, 8 variations de publiés à
  compléter).
- 2026-12-19 : phase 0 validée (5e comprise). Worktree `series-4e-programmes` ; générateurs
  `questions/series-4e-programmes.py` et `-erreurs.py` (sur la branche) ; 12 neufs et 7 publiés complétés, specs
  vertes, aucune erreur prévue ne tombe sur la bonne réponse (tous les tirages) ; simulations prod : 12 à créer,
  7 à modifier ; essai local : 12 brouillons, aperçus sans erreur. PR #4335.
- 2026-12-19 : brouillons créés et 7 publiés complétés par David ; ids et migration de rangement (test
  d'intégration vert) ajoutés à la PR #4335, mergée. Seule migration en attente en prod : la nôtre.
- 2026-12-19 : `db:migrate` par David ; 12 modèles rangés sous « Généralités sur les fonctions » avec leur point
  (vérifié en prod) ; relecture demandée.
- 2026-12-19 : relecture validée (« je valide ») ; simulation de publication verte ; fichier des séries généré
  (`questions/series-4e-programmes-fichier.py`) et essayé en local.
