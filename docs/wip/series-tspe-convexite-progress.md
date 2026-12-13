# Chantier `series-tspe-convexite` — séries « Je vérifie que j'ai compris », Convexité (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-13, découpage et composition proposés._

- **État** : découpage et composition proposés à David (page à cocher ci-dessous) · **Prochaine action** : sa
  réponse (validations 1 et 2), puis la phase 0 du lot (16 modèles neufs, 19 publiés à compléter d'erreurs prévues)
  · **En attente de David** : validation du découpage et de la composition, et les 3 questions ci-dessous ·
  **Pièges en cours** : modèle de chapitre en `draft`, 0 chapitre lié · **Worktree / branche** : aucun (journal sur
  `main`).

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Décrire la courbure d'une courbe : la convexité »**, `05e90f1f-0310-4b18-b275-d3c76b8078ed`,
  grades `T_SPE`, statut `draft`, 6 sections (Préparation comprise). Chapitres de classe liés : **0**. Aucune série
  rattachée.
- 25 points reliés au modèle (ADR 0055), rubrique « Compléments sur la dérivation » : TSPE-407, 408, 413 (composée),
  409 (dérivée seconde), 410, 411, 585, 586 (caractérisations), 412, 587, 589, 591 (point d'inflexion), 414, 415, 416
  (étude de fonctions), 417 (inégalités), 418, 419, 588, 590, 420 (lectures, problèmes) ; **421** démonstration (courbe
  au-dessus de ses tangentes si f″ ≥ 0) ; approfondissements **422** (Lorenz), **423** (dérivée n-ième), **424**
  (inégalité arithmético-géométrique). Aucun exemple d'algorithme → pas de série Algorithmes.
- Arbre : branche Fonctions → notion « Convexité » (`64989d55`) → sous-notions caractérisations (`bb6041aa`), dérivée
  seconde (`1b4cc141`), point d'inflexion (`d73c91a2`), inégalités de convexité (`cf78c8e3`) ; notion « Dérivation »
  (`ccfd8ed9`) → fonctions composées (`42dffc12`), opérations sur les dérivées (`a4c971ee`), variations et extremums
  (`2e77d4d9`) ; notion « Limites de fonctions » (`e6e7e3e3`).

## Inventaire (prod, publiés, 2026-12-13)

40 modèles publiés rangés sous ces nœuds ou tagués d'un point du chapitre, 0 brouillon. **35 retenus** dans le bloc
(+ 6 de 1re spé en Préparation). Écartés en entier : `723779c8`, `7f13ca89` (ln, ch. 7) ; `04ec9518` (limite en un
point, déjà au ch. 3) ; `76439243`, `cb67bd64`, `9b1aab7c`, `fda3dc0b`, `ae42147e`, `9eec2c3e` (Tle comp. seule, ln ou
doublons). Variations écartées : ln (ch. 7), cos et sin dérivés (ch. 11), intégrales (ch. 13) — détail dans la
composition.

**Sans erreur prévue** (`question:specs`), à compléter dans le lot : `05387201`, `08f9ad7b`, `50feeefd`, `5ffe398a`,
`74d77343`, `806c10f4`, `8997f7c6`, `8b599a53`, `8ce83078`, `9102bbb0`, `9a8bf09c`, `a3fa892a`, `aa8e1716`,
`bc1807a1`, `c4775a3a`, `f1440b52`, `f52b93c4`, `fdbc6cb0` (18 ; dont 4 de 1re spé pour la Préparation).

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-tspe-convexite-composition.py`](questions/series-tspe-convexite-composition.py).
Page à cocher, une fiche par série : https://claude.ai/artifact/ALNxZw4P99qQFa8RN5EXtv (capacité `db`).

| Partie               | Groupe                         | Notion                  | Types                                    |
| -------------------- | ------------------------------ | ----------------------- | ---------------------------------------- |
| Dériver une composée | Composée de deux fonctions     | fonctions composées     | Cours · Méthodes · Applications          |
| Dériver une composée | Étude de fonctions             | variations et extremums | Méthodes · Applications                  |
| Dériver une composée | —                              | Dérivation              | Bilan                                    |
| Convexité            | Dérivée seconde                | dérivée seconde         | Cours · Applications                     |
| Convexité            | Définition et caractérisations | caractérisations        | Cours · Méthodes                         |
| Convexité            | Point d'inflexion              | point d'inflexion       | Cours · Applications                     |
| Convexité            | Lectures graphiques            | Convexité               | Applications                             |
| Convexité            | Inégalités de convexité        | inégalités de convexité | Méthodes · Applications · Démonstrations |
| Convexité            | Convexité en situation         | Convexité               | Problèmes                                |
| Convexité            | —                              | Convexité               | Bilan                                    |
| Convexité            | Pour aller plus loin           | Convexité               | Problèmes (hors bilan)                   |

19 séries + 2 de Préparation (« Dériver avec les formules de 1re », « Tangente et sens de variation », modèles de
1re spé). **16 modèles à écrire** : 4 cartes (composée, dérivée seconde, caractérisations, point d'inflexion), 3 Cours
(choix composée, choix f″, vrai/faux inflexion), 7 Méthodes, 2 Problèmes (épidémie, coût). Bilans : partie 1 → 10
existants + 4 neufs (~14) ; partie 2 → 15 existants + 8 neufs (~23), sans `aa8e1716` (démonstration).

### Questions posées à David

1. Niveau **T_COMP** accepté pour `48a87e2f` (vrai ou faux : dériver une composée), comme aux ch. 1, 3, 6 ?
   Recommandation : oui.
2. Préparation : deux séries de 1re spé, `niveauxPreparation: ["1_SPE"]` ? Recommandation : oui.
3. « Pour aller plus loin » de la partie 2 réunit dérivée n-ième (rangée sous « Dérivation »), Lorenz et l'inégalité
   arithmético-géométrique : notion = « Convexité » ? Recommandation : oui.
