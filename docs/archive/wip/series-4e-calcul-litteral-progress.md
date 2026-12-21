# Chantier `series-4e-calcul-litteral` — séries « Je vérifie que j'ai compris », développer et factoriser (4e)

## Reprendre ici

_Mis à jour le 2026-12-21 : chantier clos, 16 séries en prod._

- **État** : clos. 14 modèles publiés ; 16 séries enregistrées et rattachées au modèle de chapitre `80ac6ea5`
  (0 chapitre de classe lié) ; fichier `scripts/series/chapitres/4-calcul-litteral.json` avec ses ids · **Prochaine
  action** : aucune · **En attente de David** : rien · **Pièges** : Préparation de 5e sans Cours (journal d'année,
  « Préparations à revoir ») · **Worktree / branche** : retirés au merge.

---

Skill `series-chapitre`, niveau `4`, chapitre 8 du journal d'année ([quatrieme-progress.md](../../wip/quatrieme-progress.md)).

## Chapitre (prod, lecture seule, 2026-12-20)

- Modèle de chapitre **« Transformer une expression : développer et factoriser »**,
  `80ac6ea5-c3cd-4dc5-8b40-c43dee7be090`, grades `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 5 points reliés : **4-021** (formules : pairs et impairs) et **4-075** (formules : aires), nœud « Calcul
  littéral » `ce9818ba` ; **4-022** (développer, distributivité simple), nœud « développement » `f5dfa3d0` ;
  **4-070** (factoriser), nœud « factorisation » `2c0359a2` ; **4-023** (démontrer avec le calcul algébrique,
  point de type démonstration), nœud « Calcul littéral ». Les deux sous-nœuds sont sous « Calcul littéral ».
- BO : ni démonstration listée ni approfondissement ; automatismes de 4e (3x = 3 × x, x × x = x², 3x + 2x = 5x)
  → Préparation (modèles de 5e). Aucun point de pensée informatique : pas d'Algorithmes.

## Inventaire (prod, publiés, 2026-12-20)

| Série visée             | Publiés                                                                                 | Manque                       |
| ----------------------- | --------------------------------------------------------------------------------------- | ---------------------------- |
| Développer              | `54107079` (18 var., relatifs), `32a81f6f` (16 var., positifs), 4-022                   | Cours, Méthodes              |
| Factoriser              | `3abfcd7b`, `39c5bcfa` (facteur commun), `d7f2568a`, `dac2e771`, `11607586`, `2120ce5f` | Cours, Méthodes              |
| Calculer astucieusement | —                                                                                       | tout (calcul mental, aires)  |
| Pairs, impairs et aires | `9a06de2e` (5, 4-021), `050c8807` (5, 4-075)                                            | Cours, Méthodes              |
| Démontrer               | `43c4f21f` (5, 4-023) ; `c18da717` (5e, contre-exemple)                                 | Cours, Méthodes, à ranger    |
| Préparation (5e)        | `ee9256c0`, `378f7535`, `08a3f943`, `d4679e2d`, `9231b54b`                              | Cours de 5e (ch. 11 à faire) |

Les Cours et Méthodes publiés du développement et de la factorisation sont de 3e (double distributivité, facteur
(x + 3)) : rien pour la 4e. **Aucun publié de 4e retenu n'a d'erreur prévue** (`question:specs`) : 9 à compléter
dans le lot. Toutes leurs specs vertes.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-20)

Données : [`questions/series-4e-calcul-litteral-composition.py`](../../wip/questions/series-4e-calcul-litteral-composition.py).
Page unique : https://claude.ai/artifact/3rYdqDwV4YzRx32o26yYuU

| Partie                   | Groupe                     | Notion          | Types                             |
| ------------------------ | -------------------------- | --------------- | --------------------------------- |
| Développer et factoriser | Développer                 | développement   | Cours · Méthodes · Applications   |
| Développer et factoriser | Factoriser                 | factorisation   | Cours · Méthodes · Applications   |
| Développer et factoriser | Calculer astucieusement    | Calcul littéral | Problèmes                         |
| Développer et factoriser | —                          | Calcul littéral | Bilan                             |
| Formules et preuves      | Pairs, impairs et aires    | Calcul littéral | Cours · Méthodes · Applications   |
| Formules et preuves      | Démontrer avec des lettres | Calcul littéral | Cours · Méthodes · Démonstrations |
| Formules et preuves      | —                          | Calcul littéral | Bilan                             |

16 séries (15 du bloc, 1 de Préparation), 89 questions et 4 cartes (`--total`). **14 modèles à écrire**
(`grades: ['4']`) : 4 cartes (C1, C3, C5, C6), 3 Cours vrai/faux (C2, C4, C7), 4 Méthodes (M1 à M4), 2 Problèmes
(P1, P2), 1 Démonstrations à ranger (D1). Bilans : 12 et 8 questions, sans la série Démonstrations.

### Questions posées à David

1. Préparation « Réduire, développer et factoriser en 5e » (7 questions de 5e, sans Cours : le chapitre 11 de 5e
   n'est pas fait), `niveauxPreparation: ["5"]`, et `c18da717` (5e, contre-exemple) dans « Démontrer · Méthodes »,
   `niveauxAcceptes: ["5"]` ? Recommandation : oui.
2. Écarter `32a81f6f` et `39c5bcfa` (redisent `54107079` et `3abfcd7b`), `2120ce5f` v4–v7 et `c18da717` v0, v1 ?
   Recommandation : oui.
3. Erreurs prévues des 9 publiés de 4e repris (liste sur la page), dans le même lot ? Recommandation : oui.
4. Deux parties (transformer, puis formules et preuves), malgré le nœud commun ? Recommandation : oui (on apprend à
   transformer, puis on s'en sert pour prouver ; deux bilans courts plutôt qu'un de 20 questions sur deux sujets).

### Réponse de David (2026-12-20)

« oui » : découpage et composition validés tels que proposés sur la page, recommandations comprises
(**1.** Préparation de 5e et `c18da717`, **2.** doublons écartés, **3.** erreurs prévues des 9 publiés de 4e dans le
lot, **4.** deux parties).

## Lot des modèles : phase 0 (proposée le 2026-12-20)

14 modèles neufs, en brouillon, `grades: ['4']`, un point de 4e par modèle, rangés sur le nœud de leur point (lu
en base : `f5dfa3d0` « développement » pour 4-022, `2c0359a2` « factorisation » pour 4-070, `ce9818ba` « Calcul
littéral » pour 4-021, 4-075, 4-023 ; les deux premiers sont sous le troisième). Titres libres en prod (vérifié ;
« Cours : vrai ou faux sur la factorisation » existe en 3e, d'où le titre de C4). Question d'accès : personne ne
lit rien de neuf (brouillons, visibles des seuls admin et prof).

Formes : **Cours** = 3 cartes (`courseCard`, chacune un modèle à part, non évaluable) et 3 vrai/faux,
`intent: "course"` ; **Méthodes** = choix **simple**, sans calcul, `intent: "method"` ; **D1** = étapes à ranger
(bloc `ranger`), `intent: "proof"`. Énoncés : phrases à trou ; consigne commune (`Développe et réduis.`,
`Factorise.`) en `exerciseInstruction` seulement quand l'énoncé n'est qu'une expression (aucun cas parmi les
neufs) ; `$$…$$` seulement en fin de phrase. Les cases choix, vrai/faux et à ranger n'ont pas d'erreur prévue (le
piège de chaque option va dans la correction) ; chaque case à écrire en a trois, vérifiées sur tous les tirages
(aucune égale à la bonne réponse ni à une autre erreur de la case).

| Id  | Titre                                               | Point | Variations                                                                                                                         |
| --- | --------------------------------------------------- | ----- | ---------------------------------------------------------------------------------------------------------------------------------- |
| C1  | Cours : développer avec la distributivité (carte)   | 4-022 | carte : produit → somme ; k(a + b) = ka + kb, k(a − b) = ka − kb ; chaque terme ; facteur négatif ; x × x = x² ; réduire ensuite   |
| C2  | Cours : vrai ou faux sur le développement           | 4-022 | 4 : 3(x + 4) = 3x + 4 (faux) ; développer = produit → somme (vrai) ; −2(x − 5) = −2x − 10 (faux) ; x(x + 3) = x² + 3x (vrai)       |
| M1  | Méthode : développer une expression                 | 4-022 | 3 : multiplier k par chaque terme ; signe du second produit de −4(x − 3) ; développer avant de réduire 5(x + 2) + 3x               |
| C3  | Cours : factoriser avec un facteur commun (carte)   | 4-070 | carte : somme → produit ; ka + kb = k(a + b) ; repérer k ; le plus grand facteur commun ; le 1 qui reste ; vérifier en développant |
| C4  | Cours : vrai ou faux sur le facteur commun          | 4-070 | 3 : factoriser = somme → produit (vrai) ; 7x + 7 = 7x (faux) ; 2(6x + 9) factorisation la plus poussée de 12x + 18 (faux)          |
| M2  | Méthode : factoriser une expression                 | 4-070 | 3 : chercher le facteur commun ; vérifier en développant ; le plus grand diviseur commun pour 6x + 15                              |
| P1  | Problème : calculer vite en développant             | 4-022 | 2 : calcul mental n × 101 = 100n + n ; aire d'un rectangle k sur (x + b), développée                                               |
| P2  | Problème : calculer vite en factorisant             | 4-070 | 2 : calcul mental n × a + n × b, a + b = 10 ; prix de k objets à a € et k à b €                                                    |
| C5  | Cours : écrire une formule avec des lettres (carte) | 4-021 | carte : 2n pair, 2n + 1 impair ; n et n + 1 consécutifs ; 3n multiple de 3 ; aire du triangle ; tester une formule, unité d'aire   |
| M3  | Méthode : écrire et tester une formule              | 4-075 | 3 : tester une formule d'aire sur des valeurs connues ; a + b n'est pas une aire ; écrire un impair quelconque : 2n + 1            |
| C6  | Cours : démontrer avec des lettres (carte)          | 4-023 | carte : exemples ≠ preuve ; un contre-exemple suffit ; nommer n, écrire, transformer, conclure (2 × (…) pair, 3 × (…) multiple)    |
| C7  | Cours : vrai ou faux sur exemple et démonstration   | 4-023 | 3 : trois exemples suffisent (faux) ; un contre-exemple suffit (vrai) ; 2(n + k) est pair pour tout n (vrai)                       |
| M4  | Méthode : écrire ce qu'on veut démontrer            | 4-023 | 3 : multiple de k → k × (entier) ; deux impairs → 2n + 1 et 2m + 1 ; deux programmes → expressions réduites comparées              |
| D1  | Démontrer avec des lettres : étapes à ranger        | 4-023 | 3 : deux consécutifs, somme impaire ; deux impairs, somme paire ; k(x + a) − ka = kx, deux programmes égaux                        |

Pièges des options : ceux de la composition (`questions/series-4e-calcul-litteral-composition.py`).

**Erreurs prévues des modèles neufs** (cases à écrire) :

| Modèle | Case                     | Erreurs prévues                                                     |
| ------ | ------------------------ | ------------------------------------------------------------------- |
| P1     | n × 101                  | 100n (second produit oublié) ; 100n + 1 ; 11n (101 lu comme 11)     |
| P1     | aire développée k(x + b) | kx + b (second terme oublié) ; k + x + b (somme des côtés) ; x + kb |
| P2     | n × a + n × b            | n × a + b (second produit oublié) ; n × a × b ; n + 10              |
| P2     | prix total k(a + b)      | k × a + b ; k + a + b ; a + b (le nombre d'objets oublié)           |

**Erreurs prévues des publiés de 4e** (`export-question-templates.ts`, puis `update-published-questions.ts` par
David). Relues sur les variations en prod : deux listes de la composition étaient fausses et sont corrigées ici
(`3abfcd7b` : le coefficient de la lettre **est** la bonne réponse ; `dac2e771` : « 0 au lieu de 1 » redit « le 1
oublié »).

| Modèle                               | Var.           | Erreurs prévues                                                                                    |
| ------------------------------------ | -------------- | -------------------------------------------------------------------------------------------------- |
| `54107079` k(a + b), relatifs        | v0, v2, v4, v6 | second terme non multiplié (ka + b) ; signe du second produit changé ; premier terme oublié        |
| `54107079` facteur x                 | v8, v12        | x × x pris pour 2x ; second terme non multiplié ; signe du second produit changé                   |
| `54107079` kx(ax + b)                | v16            | kx × ax pris pour 2kax ; second terme non multiplié (kax² + b) ; ka x² + kb (x oublié)             |
| `54107079` k(ax + b) ± c             | v17            | second terme non multiplié ; c oublié ; signe de la parenthèse oublié après « − »                  |
| `3abfcd7b` facteur commun de ax + ab | v0–v3          | ab (le terme constant) ; b (le quotient) ; ax (le premier terme entier)                            |
| `d7f2568a` a(x + b)                  | v0–v3          | a(ax + ab) (facteur gardé dans la parenthèse) ; a(x + ab) (second terme non divisé) ; signe changé |
| `dac2e771` a(1 + bx)                 | v0–v3          | a × bx (le 1 oublié) ; a(a + bx) (a gardé au lieu de 1) ; a(1 + abx) (terme non divisé)            |
| `11607586` a(bx + c)                 | v0, v1         | a(bx + ac) (second terme non divisé) ; a(abx + c) (premier non divisé) ; signe changé              |
| `2120ce5f` fx(gx + h)                | v0–v3          | fx(gx² + h) (x² non divisé par x) ; fx(gx + hx) (x gardé) ; f(gx + h) (x perdu en facteur)         |
| `9a06de2e` pair suivant              | v2             | 2n + 1 (l'impair suivant) ; n + 2 ; 2n + 4                                                         |
| `9a06de2e` impair suivant            | v3             | 2n + 2 (le pair suivant) ; n + 3 ; 2n + 4                                                          |
| `050c8807` aire du triangle          | v0, v1         | b × h (÷ 2 oublié) ; b + h ; (b + h) ÷ 2                                                           |
| `050c8807` maison                    | v2             | ab + ah (toit compté en entier) ; ab + h ; ab + bh ÷ 2 (base du toit prise pour b)                 |
| `050c8807` aire calculée             | v4             | b × h ; b + h ; (b + h) ÷ 2 (sur les nombres tirés)                                                |
| `43c4f21f` trois consécutifs         | v0             | 3n (constantes oubliées) ; 3n + 2 ; n + 3                                                          |
| `43c4f21f` programme A               | v2             | kx + ka (soustraction oubliée) ; kx + a − ka (k appliqué à x seul) ; x                             |

`9a06de2e` v0, v1, v4, `050c8807` v3 et `43c4f21f` v1, v3, v4 sont des choix : pas d'erreur prévue. Une erreur qui
tomberait sur la bonne réponse pour certains tirages (b = a dans `3abfcd7b`) est gardée par un `{{if}}` qui la
remplace par une autre vraie erreur ; les tirages sont parcourus par script.

## Journal

- 2026-12-20 : chapitre retrouvé (5 points, 0 classe liée), inventaire, découpage et composition proposés (page à
  cocher). Journal d'année : chapitre 7 coché (16 séries, oublié à la clôture), chapitre 8 en cours.
- 2026-12-20 : composition validée (« oui »). Prochaine étape : phase 0 du lot.
- 2026-12-20 : phase 0 du lot proposée (14 neufs, 9 publiés à compléter ; listes d'erreurs de `3abfcd7b` et
  `dac2e771` corrigées d'après les variations en prod ; titre de C4 changé, l'autre existe en 3e).
- 2026-12-20 : phase 0 validée (« oui »). Worktree `series-4e-calcul-litteral` ; instantané des 9 publiés exporté.
- 2026-12-20 : générateurs `questions/series-4e-calcul-litteral.py` (14 neufs, 113 specs, erreurs de P1 et P2
  vérifiées sur tous les tirages) et `-erreurs.py` (9 publiés, 98 specs ajoutées, seuls `expectedErrors` et specs
  changent, vérifié par script ; écrit par un agent `pedagogy-expert`, relu). Simulations prod : 14 à créer, 9 à
  modifier (specs ajoutées rouges sur le contenu actuel, vertes sur le nouveau). Essai local : 14 brouillons,
  aperçus de P1, D1, C5 sans erreur de console. Écarts à la phase 0 : `54107079` v16 et v17 avaient déjà trois
  erreurs prévues ; gardées, et on n'ajoute que les manquantes (v16 « kx × ax pris pour 2kax », v17 « c oublié » ;
  « signe après − » de v17 existait déjà). Défaut relevé dans `54107079` v17 (repli qui rend la bonne réponse) :
  registre, L233. Registre : état « à faire » de L214 et L215 rétabli (sa perte bloquait `ecarts ajouter`).
- 2026-12-20 : #4367 mergée. Worktree `series-4e-calcul-litteral-rangement` ; les deux écritures en prod demandées à David.
- 2026-12-20 : David crée les 14 brouillons en prod et lance `update-published-questions --lot
calcul-litteral-erreurs-4 --publier` (9 modifiés, vérifiés en prod). Ids et migration de rangement : #4368 mergée.
  `migration list --linked` : seule la nôtre en attente. `db:migrate` demandé à David.
- 2026-12-20 : `db:migrate` de David ; vérifié en prod : 14 brouillons rangés sur leur nœud, un point chacun. Relecture demandée.
- 2026-12-21 : aucun verdict en base ; David : « je valide ». Simulation `publier-lot` : 14 brouillons passent. Publication demandée.
- 2026-12-21 : `publier-lot --publier` par David : 14/14 publiés (vérifié en prod). Fichier des séries
  ([`questions/series-4e-calcul-litteral-fichier.py`](../../wip/questions/series-4e-calcul-litteral-fichier.py)) : 16 séries,
  93 items (89 questions + 4 cartes) ; simulation prod : 16 prêtes, 0 chapitre lié ; essai local (modèle
  « Développer et factoriser 4e (essai) », chapitre dans « 6B West Bay ») : 16 enregistrées, rattachées, publiées,
  relance vide, page du prof vue (Préparation, 2 parties, bilans en fin de partie), 0 erreur de console.
- 2026-12-21 : `creer-series-chapitre --publier` par David : 16 enregistrées, 16 rattachées, 0 publication (aucun
  chapitre lié). Vérifié en prod : 16 séries, 16 rattachements, 48 entrées de modèles (= le fichier), aucune série
  sans notion ni partie, Préparation dans sa section. Ids commités. Journal d'année : chapitre 8 coché, Préparation
  inscrite à revoir. Chantier clos, journal archivé.
- 2026-12-21 : cartes C1 et C3 ajoutées en tête de la Préparation de 3e « Simple distributivité »
  (`3-calcul-litteral.json`, complétée en prod par David, vérifiée), #4381 mergée.
