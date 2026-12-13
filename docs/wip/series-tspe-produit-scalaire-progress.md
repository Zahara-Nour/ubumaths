# Chantier `series-tspe-produit-scalaire` — séries « Je vérifie que j'ai compris », Produit scalaire (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-13, découpage et composition proposés._

- **État** : découpage et composition proposés sur une page à cocher (validations 1 et 2 réunies) · **Prochaine
  action** : lire la réponse de David (page à cocher, `ArtifactData list verdicts`, et son message), puis phase 0 du lot
  (23 neufs + erreurs prévues de 20 publiés) · **En attente de David** : validation du découpage et de la composition,
  3 questions ci-dessous · **Pièges en cours** : modèle de chapitre en `draft`, 0 chapitre lié · **Worktree / branche** :
  aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Mesurer l'espace : le produit scalaire »**, `88ac2990-d8e7-4651-b875-940a5a558737`, grades
  `T_SPE`, statut `draft`. Chapitres de classe liés : **0**. Aucune série rattachée.
- 32 points reliés (ADR 0055), tous sous la notion « Orthogonalité et distances dans l'espace » (`77bce7c1`) :
  - produit scalaire dans l'espace (`5d0029cf`) : TSPE-342, 555, 556, 343, 344, 345, 557, 346, 347, 558 ; 362
    (Leibniz, approfondissement) ;
  - orthogonalité de droites et plans (`693da656`) : 348, 559, 351, 352, 353, 357, 563 ;
  - vecteur normal et équation cartésienne (`f3a922c4`) : 349, 560, 358 ;
  - projeté orthogonal (`dacfeff0`) : 350, 561, 356, 562, 359 (démonstration) ;
  - angles (`f9f20b89`) : 354, 355 ; la notion elle-même : 625 (grandeurs et mesures) ;
  - sphère (`6a3afdaa`) : 360, 564, 361 (approfondissements).
- Une démonstration au BO (TSPE-359), aucun exemple d'algorithme → pas de série Algorithmes.

## Inventaire (prod, publiés, 2026-12-13)

37 modèles publiés rangés sous la notion ou tagués d'un point du chapitre, tous `T_SPE`, 0 brouillon.

- **Retenus** (21) : `f727b567`, `f42d3f90`, `49b2182f`, `1277a5b6`, `119b9148`, `62e446cb`, `49fc94d2`, `2af3814b`,
  `7c8bd127` (partie 1) ; `294206b9`, `dcabc409` (v1), `f81bbacb`, `8767110f` (v1) (partie 2) ; `4f056eb3` (v1),
  `274804ba` (démonstration), `ca36b9c4`, `2edf8213`, `aaa16821` (v1, v2), `b6392aeb`, `31d52b00`, `d6eebe08` (v3)
  (partie 3).
- **Écartés** : tout ce qui demande une équation cartésienne de plan, une représentation paramétrique ou une équation
  de sphère (ch. 10) — `23644a9c`, `31b49cdf`, `536db399`, `c22cea08` (points du ch. 8, mais en équations), `34b03dee`
  (sphère et plan) ; les modèles des points du ch. 10 (`eae25eba`, `95f04c3e`, `646b4cd3`, `15f1bdd0`, `bf13ac32`,
  `0dacdcc5`, `d192da3e`, `35697e01`, `86efd357`, `2b240d8c`, `91c7b083`). Détail : `ECARTES` du fichier de composition.
- **Points sans modèle** : TSPE-342 (définition), 348 (droites orthogonales), 349 et 560 (vecteur normal), 350 et 561
  (projeté orthogonal). Aucune carte, aucune Méthode.
- **Sans erreur prévue** sur une case d'écriture (variations retenues) : 15 modèles de Tle spé et 5 de 1re spé repris
  en Préparation (`SANS_ERREUR` du fichier de composition) : à compléter dans le lot.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-tspe-produit-scalaire-composition.py`](questions/series-tspe-produit-scalaire-composition.py)
(25 séries dont 2 de Préparation, 135 questions comptées par script). Page à cocher, une fiche par série :
https://claude.ai/artifact/3qQpT5ynxQmH2btwwUgaF8 (capacité `db`).

| Partie                                  | Groupe                          | Notion                                   | Types                                  |
| --------------------------------------- | ------------------------------- | ---------------------------------------- | -------------------------------------- |
| Le produit scalaire dans l'espace       | Définition et propriétés        | produit scalaire dans l'espace           | Cours · Applications                   |
| Le produit scalaire dans l'espace       | Coordonnées en base orthonormée | produit scalaire dans l'espace           | Cours · Applications                   |
| Le produit scalaire dans l'espace       | Normes et polarisation          | produit scalaire dans l'espace           | Cours · Applications                   |
| Le produit scalaire dans l'espace       | Calculer un produit scalaire    | produit scalaire dans l'espace           | Méthodes                               |
| Le produit scalaire dans l'espace       | —                               | produit scalaire dans l'espace           | Bilan (13)                             |
| Orthogonalité dans l'espace             | Droites et plans orthogonaux    | orthogonalité de droites et plans        | Cours · Méthodes · Applications        |
| Orthogonalité dans l'espace             | Vecteur normal à un plan        | vecteur normal et équation cartésienne   | Cours · Applications                   |
| Orthogonalité dans l'espace             | —                               | Orthogonalité et distances dans l'espace | Bilan (10)                             |
| Projeté orthogonal, distances et angles | Projeté orthogonal et distances | projeté orthogonal                       | Cours · Méthodes · Applications · Démo |
| Projeté orthogonal, distances et angles | Angles et longueurs             | angles                                   | Méthodes · Applications                |
| Projeté orthogonal, distances et angles | Grandeurs et configurations     | Orthogonalité et distances dans l'espace | Problèmes                              |
| Projeté orthogonal, distances et angles | —                               | Orthogonalité et distances dans l'espace | Bilan (11)                             |
| Projeté orthogonal, distances et angles | Pour aller plus loin            | Orthogonalité et distances dans l'espace | Problèmes (hors bilan)                 |

**23 modèles à écrire** (N1 à N23 du fichier de composition), tous `T_SPE` : 6 cartes, 6 Cours (vrai/faux, choix),
4 Méthodes, 5 Applications, 2 Problèmes (cube). Préparation : « Le produit scalaire dans le plan » et « Orthogonalité
et projeté dans le plan » (9 questions chacune, modèles de 1re spé).

### Questions posées à David

1. Écarter les modèles et variations qui demandent une équation de plan, une représentation paramétrique ou une
   équation de sphère, et les laisser au ch. 10 ? Recommandation : oui.
2. Préparation : deux séries de modèles de 1re spé, `niveauxPreparation: ["1_SPE"]` ? Recommandation : oui.
3. Erreurs prévues : compléter aussi les 5 modèles de 1re spé de la Préparation ? Recommandation : oui.
