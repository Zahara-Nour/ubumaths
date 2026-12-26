# Chantier `series-tcomp-equa-diff` — séries « Je vérifie que j'ai compris », Primitives et équations différentielles (Tle comp.)

## Reprendre ici

_Mis à jour le 2026-12-14, après #4079 — chantier clos._

- **État** : 22 séries écrites en prod et rattachées au modèle de chapitre (21 du bloc avec type, notion et partie,
  1 Préparation), fichier `scripts/series/chapitres/T_COMP-equa-diff.json` sur `main` (#4079) ; 14 modèles neufs
  publiés, erreurs prévues ajoutées à 15 publiés ; ch. 8 coché dans `terminale-comp-progress.md` · **Prochaine
  action** : aucune · **En attente de David** : rien · **Pièges en cours** : modèle de chapitre sans chapitre de
  classe lié (0 publication) · **Worktree / branche** : aucun.

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Trouver une fonction à partir de sa vitesse de variation : primitives et équations
  différentielles »**, `2032997d-e3e6-412d-a564-581999ba2dca`, grades `T_COMP`, `draft`. Chapitres de classe liés :
  **0**. Aucune série.
- 16 points reliés : TCOMP-245 (notion de solution), 246, 247 (primitive, deux primitives diffèrent d'une
  constante), 248 (y′ = ay + b), 249 (allure des courbes), 250 (vérifier une solution), 251 (primitives des
  fonctions de référence), 252, 350, 351 (formes 2uu′, eᵘu′, u′/u), 253 (résoudre y′ = ay), 254, 255 (solution
  constante, solution générale), 256 (démonstration : deux primitives), 257 (démonstration : y′ = ay), 258 (Euler).
- BO : démonstrations possibles = deux primitives diffèrent d'une constante, résolution de y′ = ay ; exemple
  d'algorithme = méthode d'Euler ; aucun approfondissement. Équation logistique : thèmes d'étude seulement, « aucune
  connaissance spécifique exigible » (laissée de côté).
- Arbre (sous « Équations différentielles » `aa4502ec`) : Généralités (`b8f0930d`) › notion de solution
  (`77e6b717`), allure des courbes (`65b240f6`), méthode d'Euler (`82f5536e`) ; y′ = f (`d6f7ed4d`) › primitives :
  notion (`b6a784a9`), primitives des fonctions de référence (`dbc9c8bb`), forme (v′∘u)×u′ (`0482ff25`) ; y′ = ay
  (`58838eda`) ; y′ = ay + b (`1756e07f`).

## Inventaire (prod, publiés, 2026-12-14)

29 modèles exportés et lus variation par variation (sous-arbre « Équations différentielles », plus les Euler de
1re spé). **24 retenus** pour le bloc, tous `T_COMP` (la plupart `T_SPE` aussi) : aucun niveau à accepter.

Écartés : `T_SPE` seul (cosinus et sinus : `e332140f`, `264b9c11`, `e002fdd3`, `31789847`, `23402520` ; `90ddb100`
logistique ; `31defbfe` existence ; `e6f2aed3` lien graphique f et F ; `b822359e` résoudre y′ = f, couvert par
`fe25be0a` et `3dbc5a7b` ; `e02fb162` y′ = ay + f) ; Euler pour l'exponentielle de 1re spé (`a6d5ec1e`, `3907ac69`),
couverts par `848e62ff`, `5dfda1d8`. Intégrales (`cbf68747`, `b52c53d8`, `0b85dc50`) : chapitre 9.

Aucun problème en contexte (refroidissement, condensateur, médicament, Malthus) avec une équation différentielle en
prod : à écrire (W14).

**Sans erreur prévue** (`question:specs`) : `0cbbbe91`, `11eac96b`, `194a7c10`, `2a1413ff`, `2d480f3d`, `32bb4b83`,
`3dbc5a7b`, `5439aae4`, `848e62ff`, `968f4295`, `d0930e8c`, `f01270c2`, `fe25be0a`, `3885e298`, `eaf0f7f5` (15) →
à compléter dans le lot. Ces erreurs serviront aussi au chapitre 12 de Tle spé (mêmes modèles).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-14)

Données : [`questions/series-tcomp-equa-diff-composition.py`](../../wip/questions/series-tcomp-equa-diff-composition.py).
Page à cocher, une fiche par modèle publié retenu, dans l'ordre des séries :
https://claude.ai/artifact/4XiyYzUfb7R7EFKERykiho (capacité `db`).

| Partie                    | Groupe (rangement)                                          | Types · questions                     | À écrire           |
| ------------------------- | ----------------------------------------------------------- | ------------------------------------- | ------------------ |
| Primitives                | Notion de primitive (primitives : notion)                   | Cours 5 · Applications 7 · Démo. 4    | W1, W2 · — · —     |
| Primitives                | Primitives des fonctions de référence (idem)                | Cours 8 · Applications 8              | W3 · —             |
| Primitives                | Formes 2uu′, u′eᵘ, u′/u (forme (v′∘u)×u′)                   | Cours 1 · Méthodes 5 · Applications 9 | W4 · W5 · —        |
| Primitives                | Bilan (y′ = f)                                              | 15                                    | —                  |
| Équations différentielles | Notion de solution (notion de solution)                     | Cours 6 · Applications 6              | W6 · W7            |
| Équations différentielles | y′ = ay (y′ = ay)                                           | Cours 4 · Applications 4 · Démo. 4    | W8, W9 · — · —     |
| Équations différentielles | y′ = ay + b (y′ = ay + b)                                   | Cours 4 · Méthodes 6 · Applications 7 | W10 · W11, W12 · — |
| Équations différentielles | Allure des courbes (allure des courbes)                     | Applications 4                        | —                  |
| Équations différentielles | Méthode d'Euler (méthode d'Euler)                           | Algorithmes 8                         | W13                |
| Équations différentielles | Modéliser une évolution (Équations différentielles)         | Problèmes 4                           | W14                |
| Équations différentielles | Bilan (Équations différentielles)                           | 14                                    | —                  |
| Préparation               | « Dériver pour reconnaître une primitive (rappels de 1re) » | 10                                    | —                  |

**22 séries (21 + Préparation), 143 questions** (compte du script), **14 modèles à écrire** (W1 à W14, décrits
dans le fichier de composition) et **15 publiés à compléter d'erreurs prévues**.

Bilans relus modèle par modèle : ni carte, ni démonstration (`eaf0f7f5`, `3885e298`), ni programme (`848e62ff`,
`5dfda1d8`).

### Questions posées à David

1. Préparation de 1re spé (`niveauxPreparation: ["1_SPE"]`) : dérivées usuelles, de exp et de e^(at), d'un
   polynôme, de e^(ax+b), fonction de dérivée nulle (10 questions). Recommandation : oui.
2. W13 « Euler à la main » (deux pas, sans programme) en tête de la série Algorithmes, et dans le bilan (il ne
   demande pas de programme). Recommandation : oui.
3. Cours « Formes 2uu′, u′eᵘ, u′/u » d'une seule carte (les « à savoir » de ce groupe sont des choix de démarche, donc
   en Méthodes). Recommandation : la garder.
4. Erreurs prévues des 15 publiés sans erreur, écrites dans ce lot (un agent par partie). Recommandation : oui.
5. Problèmes « Modéliser une évolution » rangés sous « Équations différentielles » (y′ = ay et y′ = ay + b), sans
   l'équation logistique (non exigible). Recommandation : oui.
6. Modèles `T_SPE` seuls laissés de côté (dont `b822359e` « Résoudre y′ = f » et `e6f2aed3` « Lien entre une
   fonction et ses primitives »), pour ne pas élargir les niveaux. Recommandation : oui.

### Réponse de David (2026-12-14)

« oui » au message qui reprenait la composition et les six recommandations : composition validée ; **1. oui**
(Préparation de 1re spé, `niveauxPreparation: ["1_SPE"]`) ; **2. oui** (W13 en Algorithmes et au bilan) ; **3. oui**
(Cours des formes d'une seule carte) ; **4. oui** (erreurs des 15 publiés dans ce lot) ; **5. oui** (Problèmes sous
« Équations différentielles », sans logistique) ; **6. oui** (modèles `T_SPE` seuls écartés).

## Lot des modèles : phase 0 (validation 3, proposée le 2026-12-14)

Tous `T_COMP` seul, un point chacun. Titres vérifiés absents de la prod. Cartes, choix et étapes à ranger : pas
d'erreur prévue (le piège de chaque option va dans la correction). Cases à écriture : trois erreurs prévues,
vérifiées sur les tirages (aucune qui égale la bonne réponse).

| N   | Titre                                                              | Ce qu'il demande                                                                                                                                                                           | Forme            | Point     | Erreurs prévues                                                                                                                               |
| --- | ------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------- | --------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| W1  | Carte : primitive d'une fonction                                   | F′ = f sur I ; solution de y′ = f ; F + C aussi ; deux primitives diffèrent d'une constante ; une seule avec F(x₀) = y₀                                                                    | carte            | TCOMP-246 | —                                                                                                                                             |
| W2  | Cours : primitives, vrai ou faux                                   | Définition ; F + 5 primitive ; G − F constante ; combien de primitives telles que F(1) = 2 (4 var.)                                                                                        | choix simple     | TCOMP-247 | —                                                                                                                                             |
| W3  | Carte : primitives des fonctions de référence                      | a, xⁿ (n ≠ −1), 1/x², 1/√x, 1/x, eˣ, linéarité                                                                                                                                             | carte            | TCOMP-251 | —                                                                                                                                             |
| W4  | Carte : primitives des formes 2uu′, u′eᵘ, u′/u                     | u², eᵘ, ln u (u > 0), ajuster un facteur constant                                                                                                                                          | carte            | TCOMP-252 | —                                                                                                                                             |
| W5  | Méthode : quelle forme reconnaître pour une primitive ?            | 3x²e^(x³), 2x(x² + 1), 2x/(x² + 1), (x + 1)², x e^(x²) : quelle forme, sans calculer (5 var.)                                                                                              | choix simple     | TCOMP-350 | —                                                                                                                                             |
| W6  | Carte : équation différentielle et solution                        | Inconnue fonction ; solution = fonction dérivable qui vérifie l'égalité pour tout x ; infinité de solutions, une seule avec une condition initiale                                         | carte            | TCOMP-245 | —                                                                                                                                             |
| W7  | Vérifier qu'une fonction est solution : trouver le paramètre       | 3e^(2x) + k solution de y′ = 2y − 6 ; C e^(ax) avec f(0) = y₀ ; x² + kx solution de y′ = 2x + 3 (3 var.)                                                                                   | saisie           | TCOMP-250 | constante oubliée ; signe de b/a ; dérivée de C e^(ax) prise égale à C e^(ax)                                                                 |
| W8  | Carte : solutions de y′ = ay                                       | x ↦ C e^(ax), C réel ; une seule avec y(x₀) = y₀                                                                                                                                           | carte            | TCOMP-253 | —                                                                                                                                             |
| W9  | Cours : les solutions de y′ = ay                                   | Forme générale ; y′ = −2y ; 2y′ = y (a = ½) (3 var.)                                                                                                                                       | choix simple     | TCOMP-253 | —                                                                                                                                             |
| W10 | Carte : solutions de y′ = ay + b                                   | Solution constante −b/a ; C e^(ax) − b/a ; une seule avec condition initiale ; limite selon le signe de a                                                                                  | carte            | TCOMP-248 | —                                                                                                                                             |
| W11 | Méthode : résoudre y′ = ay + b avec une condition initiale, étapes | Solution constante, solution générale, condition initiale, conclusion (2 var. : y′ = ay + b ; y′ + ay = b à réécrire d'abord)                                                              | étapes à ranger  | TCOMP-255 | —                                                                                                                                             |
| W12 | Méthode : quel type d'équation différentielle, quelle démarche ?   | y′ = 3x² + 1 → primitive ; y′ = −0,5y → C e^(−0,5x) ; y′ = 2y − 4 → solution constante puis générale ; y′ + 3y = 6 → réécrire d'abord (4 var.)                                             | choix simple     | TCOMP-248 | —                                                                                                                                             |
| W13 | Méthode d'Euler à la main : deux pas                               | Deux pas de h = 0,1 : y′ = 2y − 1, y(0) = 1 ; y′ = x + 1, y(0) = 0 (2 var.)                                                                                                                | saisie (décimal) | TCOMP-258 | h oublié (y + f) ; un seul pas ; x et y échangés dans f                                                                                       |
| W14 | Problème : modéliser une évolution par une équation différentielle | Refroidissement de Newton, charge d'un condensateur, médicament en perfusion, population de Malthus : solution avec la condition initiale, une valeur, la limite (4 var., plusieurs cases) | saisie           | TCOMP-255 | signe de k ; −b/a pris pour b/a ; condition initiale mise dans C sans retirer la solution constante ; limite prise égale à la valeur initiale |

**Erreurs prévues des 15 publiés** (écrites dans ce lot, `export-question-templates.ts` puis
`update-published-questions.ts` lancé par David ; un agent `pedagogy-expert` par partie, puis contrôle par script
que seuls `expectedErrors` et les specs ajoutées changent). Familles visées, trois par case :

| Modèles                                          | Erreurs                                                                                                                                             |
| ------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| `fe25be0a`, `d0930e8c` (référence)               | dériver au lieu de primitiver ; exposant augmenté sans diviser ; constante de la condition oubliée ou mal calculée ; 1/x² → 1/x (signe) ; 1/√x → √x |
| `5439aae4`, `11eac96b`, `f01270c2` (k)           | facteur ½ (ou 1/a) oublié ; inverse du bon facteur ; facteur multiplié au lieu de divisé                                                            |
| `0cbbbe91`, `2d480f3d`, `194a7c10` (formes)      | coefficient oublié ; dérivée de f donnée à la place ; condition initiale oubliée ; ln sans le facteur                                               |
| `3dbc5a7b` (deux primitives)                     | différence dans le mauvais sens ; F(t) − G(t) calculé en t au lieu de la constante ; constante prise égale à F(1)                                   |
| `32bb4b83`, `2a1413ff`, `968f4295` (y′ = ay…)    | b/a au lieu de −b/a ; e^(−ax) au lieu de e^(ax) ; C = y₀ sans retirer la solution constante ; f(1) traité comme f(0)                                |
| `848e62ff` (v1, Euler lu)                        | h oublié ; un pas de moins ; pente prise avec la nouvelle valeur                                                                                    |
| `3885e298`, `eaf0f7f5` (case des démonstrations) | dérivée d'un produit mal faite (z′) ; H′ = f au lieu de 0 ; signe                                                                                   |

Une case où aucune erreur d'élève ne coïncide jamais avec la bonne réponse sur les tirages garde ses trois erreurs ;
sinon il en reste moins, et le journal dit pourquoi.

**Réponse de David (2026-12-14)** : « oui » à la phase 0 du lot.

## Lot écrit (2026-12-14)

- Worktree `../ubumaths-wt-series-tcomp-equa-diff`, branche `feat/series-tcomp-equa-diff` (commit `23101ec1dd`).
- **14 neufs** : `docs/wip/questions/series-tcomp-equa-diff.py` → `scripts/questions/tcomp-series-equa-diff/`.
  `question:specs --file` 14/14 (code 0, specs vertes, aucun avertissement) ; `create-questions` en simulation contre
  la prod : 14 à créer, 0 refus. Essai local (copie) : 14 créés ; aperçus admin (`pnpm voir --compte admin --chrome`) :
  0 erreur de console.
- **Écarts avec la phase 0** (agent, à connaître) : W13 v1, « x et y échangés » égale la bonne réponse → remplacée par
  « pente prise au point d'arrivée » ; W7 v2 (x² + kx) a ses propres erreurs (f à la place de f′, signe, f(1)) ; W14
  Malthus (b = 0) : « C ajoutée » et « modèle affine » au lieu de b/a, limite à deux erreurs (2000 et 0) ; W14
  perfusion notée q(t) (pas C(t)) ; W5 v1 : 2x(x² + 1) est u′u, l'option dit « 2u′u à un facteur près ».
- **Erreurs des 15 publiés** : `…-erreurs-p1.py` (10) et `…-erreurs-p2.py` (5) → `scripts/questions/tcomp-series-equa-diff-erreurs/`,
  instantané `…-publies/`. Seuls `expectedErrors` et les specs ajoutées changent (contrôle par script), sauf
  `3dbc5a7b` v4 : l'erreur « Signe » déjà en prod égalait la bonne réponse quand d×a = 2c, corrigée par un `{{if}}`.
  Simulation `update-published-questions --lot equa-diff-erreurs-tcomp` : 15 cibles, specs vertes.
  Cases à moins de trois erreurs (une erreur de plus coïnciderait avec la bonne réponse sur certains tirages) :
  `d0930e8c` v1, `11eac96b`, `f01270c2` v1 et v2, `3dbc5a7b` v1 et v3 (deux chacune).
  `848e62ff` : « pente avec la nouvelle valeur » divisait par zéro (a = 2, h = 0,5) → « pente non recalculée au second
  tour ».
- Générateur du fichier des séries prêt : `docs/wip/questions/series-tcomp-equa-diff-fichier.py`.

## Journal

- 2026-12-14 : chapitre pris (premier non coché du journal d'année), inventaire, découpage, composition, page à cocher.
- 2026-12-14 : composition et questions 1 à 6 validées (« oui ») ; phase 0 du lot proposée (W1 à W14, erreurs de 15 publiés).
- 2026-12-14 : phase 0 du lot validée ; worktree, lot confié à trois agents (neufs, erreurs p1, erreurs p2).
- 2026-12-14 : lot écrit, specs vertes, essai local ; brouillons en prod demandés à David.
- 2026-12-14 : #4076 mergée ; `db:migrate` lancé par David, 14 brouillons rangés (vérifié en prod).
- 2026-12-14 : erreurs des 15 publiés écrites (David) ; relecture validée, 14 publiés (David) ; fichier des séries :
  W13 retiré du bilan (refusé : série Algorithmes), partie dans le titre du problème (titre pris par les suites) ;
  simulation et essai local verts, page du prof vue ; `--publier` (David), 22 séries vérifiées en prod ; #4079
  mergée (CI : shard client 2/2 relancé deux fois, `wrapDynamicImport`) ; chapitre coché, deux pièges au skill.
