# Chantier `series-tcomp-equa-diff` — séries « Je vérifie que j'ai compris », Primitives et équations différentielles (Tle comp.)

## Reprendre ici

_Mis à jour le 2026-12-14, découpage et composition proposés._

- **État** : inventaire fait ; découpage et composition proposés (validations 1 et 2 réunies), page à cocher publiée ·
  **Prochaine action** : réponse de David à la composition et aux six questions, puis phase 0 du lot (W1 à W14 et
  erreurs prévues de 15 publiés) · **En attente de David** : la composition (« oui » ou corrections) ·
  **Pièges en cours** : modèle de chapitre sans chapitre de classe lié (séries publiées nulle part tant qu'aucune
  classe n'est liée) · **Worktree / branche** : aucun (journal sur `main`).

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

Données : [`questions/series-tcomp-equa-diff-composition.py`](questions/series-tcomp-equa-diff-composition.py).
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

## Journal

- 2026-12-14 : chapitre pris (premier non coché du journal d'année), inventaire, découpage, composition, page à cocher.
