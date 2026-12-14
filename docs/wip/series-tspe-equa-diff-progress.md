# Chantier `series-tspe-equa-diff` — séries « Je vérifie que j'ai compris », Équations différentielles (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-14, découpage et composition proposés._

- **État** : inventaire fait, découpage et composition proposés sur une page à cocher · **Prochaine action** : après
  le « oui » de David, phase 0 du lot (N1 à N7, erreurs prévues de 5 publiés) · **En attente de David** : validations 1
  et 2 (composition + 7 questions) · **Pièges en cours** : modèle de chapitre sans chapitre de classe lié (0
  publication) · **Worktree / branche** : aucun (journal sur `main`).

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Trouver une fonction à partir de sa vitesse de variation : les équations différentielles »**,
  `31099b4b-89cc-4bb6-af7d-657a3c614333`, grades `T_SPE`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 20 points reliés : TSPE-461, 462, 602 (y′ = f, primitive, deux primitives) ; 463, 603, 604, 605, 606 (primitives de
  référence : xⁿ n ∈ ℤ, 1/√x, exp, sin, cos) ; 464, 465, 466 (y′ = ay, allure, y′ = ay + b) ; 467, 468 (calculer une
  primitive, (v′∘u)×u′) ; 469, 607 (solution constante, toutes les solutions) ; 470 (y′ = ay + f avec solution
  particulière) ; 471, 472 (démonstrations) ; 473 (approfondissement : autres équations, logistique) ; 474 (Euler).
- Le même chapitre est fait en Tle comp. (`T_COMP-equa-diff.json`, journal archivé `series-tcomp-equa-diff-progress.md`)
  : point de départ. La Tle spé ajoute sinus et cosinus, les formes (v′∘u)×u′ générales, l'existence des primitives
  (admise), y′ = ay + f et l'approfondissement.
- Arbre : sous « Équations différentielles » `aa4502ec`, comme en Tle comp., plus le nœud « y′ = ay + f » (`ae53fc6c`).

## Inventaire (prod, publiés, 2026-12-14)

49 modèles publiés sous `aa4502ec`, exportés et lus. Retenus pour le bloc : **49** (tous ceux de l'arbre), plus 6 de
1re spé pour la Préparation.

- **15 `T_COMP` seul** (écrits au ch. 8 de Tle comp.) : `ef817d24`, `2a4f9a7d`, `1ba6d957`, `28a3d016`, `9a165e2a`,
  `7acb2bab`, `399689df`, `233f68c0`, `d8e0a5e0`, `25638771`, `08c6f887`, `91ec014d`, `325e984a`, `a422a3b9`,
  `2595443d` → `niveauxAcceptes: ["T_COMP"]` (question 1).
- **10 `T_SPE` seul**, laissés de côté en Tle comp. : `e332140f`, `264b9c11` (formes), `e002fdd3`, `31789847`,
  `23402520` (sinus, cosinus), `31defbfe` (existence), `e6f2aed3` (lien graphique f et F), `b822359e` (résoudre
  y′ = f), `e02fb162` (y′ = ay + f), `90ddb100` (autres équations, logistique).
- `9a165e2a` v3 écartée : « (x + 1)², aucune forme, on développe » est juste en Tle comp., mais c'est u′u² en Tle spé.
- Manque : cartes de sinus/cosinus et de la forme générale (v′∘u)×u′, Méthode des formes de Tle spé, tout le groupe
  y′ = ay + f sauf `e02fb162` (Cours, Méthodes, solution particulière de forme donnée).

**Sans erreur prévue** (`question:specs --template`) : `e332140f` (v1–v4), `264b9c11` (v1, v2), `23402520` (v1, v2),
`90ddb100` (v2, v3 ×2, v4 ×2), `e02fb162` (v1, v2) → à compléter dans le lot. Les 15 publiés de Tle comp. ont eu leurs
erreurs au ch. 8 de Tle comp.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-14)

Données : [`questions/series-tspe-equa-diff-composition.py`](questions/series-tspe-equa-diff-composition.py) (le total
en vient). Page à cocher, une fiche par modèle publié retenu, dans l'ordre des séries :
https://claude.ai/artifact/3wPKUALHDo3YJ5wDqHynbF (capacité `db`).

| Partie                    | Groupe (rangement)                                           | Types · questions                      | À écrire         |
| ------------------------- | ------------------------------------------------------------ | -------------------------------------- | ---------------- |
| Primitives                | Notion de primitive (primitives : notion)                    | Cours 7 · Applications 11 · Démo. 4    | —                |
| Primitives                | Primitives des fonctions de référence (idem)                 | Cours 11 · Applications 10             | N1 · —           |
| Primitives                | Forme (v′∘u)×u′ (forme (v′∘u)×u′)                            | Cours 2 · Méthodes 8 · Applications 12 | N2 · N3 · —      |
| Primitives                | Bilan (y′ = f)                                               | 24                                     | —                |
| Équations différentielles | Notion de solution (notion de solution)                      | Cours 6 · Applications 6               | —                |
| Équations différentielles | y′ = ay (y′ = ay)                                            | Cours 4 · Applications 4 · Démo. 4     | —                |
| Équations différentielles | y′ = ay + b (y′ = ay + b)                                    | Cours 4 · Méthodes 6 · Applications 7  | —                |
| Équations différentielles | y′ = ay + f (y′ = ay + f)                                    | Cours 4 · Méthodes 3 · Applications 5  | N4, N5 · N6 · N7 |
| Équations différentielles | Allure des courbes (allure des courbes)                      | Applications 4                         | —                |
| Équations différentielles | Méthode d'Euler (méthode d'Euler)                            | Algorithmes 8                          | —                |
| Équations différentielles | Modéliser une évolution (Équations différentielles)          | Problèmes 4                            | —                |
| Équations différentielles | Pour aller plus loin (Équations différentielles), hors bilan | Problèmes 4                            | —                |
| Équations différentielles | Bilan (Équations différentielles)                            | 17                                     | —                |
| Préparation               | « Dériver pour reconnaître une primitive (rappels de 1re) »  | 10                                     | —                |

**25 séries du bloc, 179 questions, plus une Préparation de 10 questions** (compte du script) ; **7 modèles à écrire**
(N1 à N7, tous `T_SPE`, décrits dans le fichier de composition) ; **5 publiés à compléter d'erreurs prévues**.

Bilans relus modèle par modèle : ni carte, ni démonstration (`eaf0f7f5`, `3885e298`), ni programme ni modèle de la
série Algorithmes (`a422a3b9`, `848e62ff`, `5dfda1d8`), ni « Pour aller plus loin » (`90ddb100`).

### Questions posées à David

1. Emprunter 15 modèles `T_COMP` seul (`niveauxAcceptes: ["T_COMP"]`, comme au Logarithme). Recommandation : oui.
2. `9a165e2a` sans sa v3. Recommandation : oui.
3. Applications « Forme (v′∘u)×u′ » à 12 questions : d'un bloc (recommandé) ou coupée en « Coefficient » et
   « Primitive ».
4. Groupe neuf « y′ = ay + f », 4 modèles à écrire (N4 à N7). Recommandation : oui.
5. « Pour aller plus loin » avec `90ddb100`, hors bilan. Recommandation : oui.
6. Erreurs prévues des 5 publiés écrites dans ce lot. Recommandation : oui.
7. Préparation : la même qu'en Tle comp. (dérivées de 1re spé). Recommandation : oui.

## Journal

- 2026-12-14 : chapitre pris (premier non coché du journal d'année), inventaire, découpage, composition, page à cocher.
