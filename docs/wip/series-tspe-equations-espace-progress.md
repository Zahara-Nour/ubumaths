# Chantier `series-tspe-equations-espace` — séries « Je vérifie que j'ai compris », Équations de l'espace (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-14, découpage et composition proposés._

- **État** : découpage et composition proposés sur une seule page (validations 1 et 2), 4 questions posées ·
  **Prochaine action** : lire la réponse de David (et `db_list verdicts` de la page), puis phase 0 du lot (N1 à N13 +
  erreurs prévues des publiés) · **En attente de David** : « oui » sur la page à cocher et les 4 questions ·
  **Pièges en cours** : modèle de chapitre en `draft`, 0 chapitre lié · **Worktree / branche** : aucun (pas encore de
  fichier hors `docs/`).

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« De la figure aux calculs : représenter les objets de l'espace par des équations »**,
  `fa1c9ed9-0d46-4eea-858d-5b478e9a4296`, grades `T_SPE`, statut `draft`. Chapitres de classe liés : **0**. Aucune
  série rattachée.
- 19 points reliés (ADR 0055) :
  - représentation paramétrique (`635fd87a`, sous « Espace ») : TSPE-363, 365, 366 ;
  - vecteur normal et équation cartésienne (`f3a922c4`, sous « Orthogonalité et distances dans l'espace ») : 364,
    367, 368, 565, 373 (démonstration), 375 (approfondissement) ;
  - projeté orthogonal (`dacfeff0`) : 369, 370 ;
  - Espace (`8f7d9107`, la notion) : 371, 566, 567 ;
  - positions relatives et intersections (`2fa8e507`) : 372, 568 ; 374 (approfondissement) ;
  - sphère (`6a3afdaa`) : 376, 377 (approfondissements).
- « Espace » et « Orthogonalité et distances dans l'espace » sont deux notions sœurs sous **Géométrie** (`808d6f9c`) :
  le nœud commun des bilans est la branche.
- Une démonstration au BO (TSPE-373), aucun exemple d'algorithme → pas de série Algorithmes.

## Inventaire (prod, publiés, 2026-12-14)

44 modèles publiés rangés sous les sous-notions du chapitre ou tagués d'un de ses points, tous `T_SPE`, 0 brouillon.
Déjà pris par le ch. 4 (vecteurs) : `177e8d74`, `88d8eb70`, `f61cd451`, `d6d9d5f7`, `14a02a32`, `bca34573` ; par le
ch. 8 (produit scalaire) : `d25dadc4`, `cb0d7778`, `274804ba`, `2cd0196f`, `952dbc31`, `fa5d969f`, `b20e0d47`,
`01f39693`, `6630dddb`, `7d44b657`, `31d52b00` (et les variations sans équation de `4f056eb3`, `dcabc409`,
`8767110f`, `aaa16821`, `d6eebe08`). Le ch. 8 a laissé au ch. 10 tout ce qui demande une équation de plan, une
représentation paramétrique ou une équation de sphère.

- **Retenus** : 30 de Tle spé, plus 7 de 2de et 1re spé en Préparation (détail : `S` du fichier de composition). Écartés : `0003deae` (doublon de
  `6c2e48c3` v2), `bca34573` (ch. 4), `fa5d969f` (ch. 8).
- **Points sans Cours ni Méthode** : aucune carte, aucun Cours, aucune Méthode sur les représentations paramétriques,
  les équations de plan, l'interprétation des solutions d'un système, le projeté en coordonnées.
- **Sans erreur prévue** sur une case d'écriture (variations retenues, relevé par script sur l'export de prod) :
  `0027cea7` v1 · `0808e518` v1–v3 · `0dacdcc5` v2 · `15f1bdd0` v1, v2 · `2b240d8c` v1, v2 · `31b49cdf` v1 ·
  `33be404b` v1–v4 · `34b03dee` v1, v2 · `35697e01` v1, v2 · `646b4cd3` v1–v4 · `86efd357` v3 · `8767110f` v2, v3 ·
  `91c7b083` v1–v3 · `95f04c3e` v1, v2 · `b9696ffd` v1, v3 · `bf13ac32` v1 · `c22cea08` v1 · `d192da3e` v1–v4, v6 ·
  `d6eebe08` v1, v2 · `eae25eba` v1, v2 (20 modèles). Les 7 modèles de Préparation (2de, 1re spé) en ont tous.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-14)

Données : [`questions/series-tspe-equations-espace-composition.py`](questions/series-tspe-equations-espace-composition.py)
(22 séries dont 2 de Préparation, 137 questions comptées par script). Page à cocher, une fiche par série :
https://claude.ai/artifact/QLz5Ag5f6aytpraBMVBuBL (capacité `db`).

| Partie                                   | Groupe                                   | Notion                                   | Types                                  |
| ---------------------------------------- | ---------------------------------------- | ---------------------------------------- | -------------------------------------- |
| Représenter droites et plans             | Représentation paramétrique d'une droite | représentation paramétrique              | Cours · Méthodes · Applications        |
| Représenter droites et plans             | Équation cartésienne d'un plan           | vecteur normal et équation cartésienne   | Cours · Méthodes · Applications · Démo |
| Représenter droites et plans             | —                                        | Géométrie                                | Bilan (10)                             |
| Représenter droites et plans             | Pour aller plus loin                     | Orthogonalité et distances dans l'espace | Problèmes (hors bilan)                 |
| Systèmes et configurations dans l'espace | Bases et coordonnées                     | Espace                                   | Méthodes · Applications                |
| Systèmes et configurations dans l'espace | Positions relatives et intersections     | positions relatives et intersections     | Cours · Méthodes · Applications        |
| Systèmes et configurations dans l'espace | Orthogonalité en repère                  | orthogonalité de droites et plans        | Applications                           |
| Systèmes et configurations dans l'espace | Projeté orthogonal en coordonnées        | projeté orthogonal                       | Méthodes · Applications                |
| Systèmes et configurations dans l'espace | Configurations dans un solide            | Géométrie                                | Problèmes                              |
| Systèmes et configurations dans l'espace | —                                        | Géométrie                                | Bilan (22)                             |
| Systèmes et configurations dans l'espace | Pour aller plus loin                     | Géométrie                                | Problèmes (hors bilan)                 |

**13 modèles à écrire** (N1 à N13 du fichier de composition), tous `T_SPE` : 3 cartes, 3 vrai/faux de Cours,
5 Méthodes (4 choix, 1 à ranger), 2 Problèmes (cube, tétraèdre). Préparation : « Équations de droites dans le plan »
(9 questions, 2de et 1re spé) et « Systèmes de deux équations » (3 questions, 2de).

### Questions posées à David

1. Bilans et « Configurations dans un solide » rangés sous **Géométrie** (pas de notion commune plus petite) ?
2. « Positions relatives et intersections · Applications » à 11 questions : la garder entière ? Recommandation : oui.
3. Préparation : `niveauxPreparation: ["1_SPE", "2"]` ? Recommandation : oui.
4. Erreurs prévues : compléter les 20 modèles publiés repris qui n'en ont pas, approfondissements compris ?
   Recommandation : oui.
