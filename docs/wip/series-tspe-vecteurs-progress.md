# Chantier `series-tspe-vecteurs` — séries « Je vérifie que j'ai compris », Vecteurs de l'espace (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-13, découpage et composition proposés._

- **État** : découpage et composition proposés sur une page à cocher (validations 1 et 2 réunies) · **Prochaine
  action** : réponse de David aux deux questions, puis phase 0 du lot (19 modèles) · **En attente de David** :
  validation de la composition et des questions 1 et 2 · **Pièges en cours** : modèle de chapitre en `draft`, 0
  chapitre de classe lié · **Worktree / branche** : aucun (journal sur `main`) ; worktree `../ubumaths-wt-series-tspe-vecteurs`
  au premier fichier hors `docs/`.

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Se repérer et se déplacer dans l'espace : les vecteurs »**,
  `504c0704-b722-4b20-a5e0-fe361f9a8fc1`, grades `T_SPE`, statut `draft`, 6 sections (Préparation comprise).
  Chapitres de classe liés : **0**. Aucune série rattachée.
- 22 points reliés au modèle (ADR 0055) : TSPE-326, 549, 327, 334 (vecteurs, translations, combinaisons linéaires) ;
  328, 550, 329 (droites, colinéarité) ; 330, 331, 333, 335, 337, 553, 338 (plans, coplanarité, bases,
  décomposition) ; 332 (bases et repères) ; 336, 551, 552 (positions relatives) ; 339 (configurations) ; 340, 554,
  341 (approfondissements : barycentres, fonction de Leibniz). Ni démonstration ni exemple d'algorithme au BO → pas de
  série Démonstrations ni Algorithmes.
- Arbre : branche géométrie → notion « Espace » (`8f7d9107`) → sous-notions vecteurs de l'espace, colinéarité et
  alignement, coplanarité et décomposition, coordonnées, positions relatives et intersections, représentation
  paramétrique (ch. 10). Les points 340, 554, 341 sont sur la notion « Vecteurs » (`c3205350`, vecteurs du plan).

## Inventaire (prod, publiés, 2026-12-13)

30 modèles publiés rangés sous « Espace » ou tagués d'un point du chapitre, 0 brouillon. **20 retenus** (tous
`T_SPE`) : `7ce9936b`, `158e5e1a` (vecteurs) ; `d3ae0ac1`, `40ddef82`, `affceacd` (colinéarité) ; `63669e60`,
`ac94a453`, `4c19f2cb`, `d7a361ca`, `f9df1cd9`, `66685cd0` (coplanarité, bases) ; `d2ad4df0`, `d6938108`
(coordonnées) ; `a45a315b` (configurations) ; `d6d9d5f7`, `f61cd451`, `14a02a32` (positions relatives) ; `77581bce`,
`27203b17`, `e50f68d0` (barycentres, sous « Vecteurs > combinaison linéaire »).
**10 écartés, tous du ch. 10** (points TSPE-365, 366, 371, 372, 374, 566, 567, 568 : systèmes, représentations
paramétriques, positions relatives en repère) : `68b13d33`, `0027cea7`, `b9696ffd`, `833cf1f1`, `0808e518`,
`35c6fad0`, `3bace561`, `6c2e48c3`, `33be404b`, `0003deae`.
Points sans modèle publié : TSPE-326, 327 (vecteurs, combinaisons linéaires), 328 (vecteurs directeurs), 330 (direction
d'un plan). Aucun modèle de Cours (hors `d3ae0ac1`, `66685cd0`), aucune Méthode.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-tspe-vecteurs-composition.py`](questions/series-tspe-vecteurs-composition.py)
(18 séries + 2 de Préparation, modèles × quantité, à écrire, notes). Page à cocher, une fiche par série :
https://claude.ai/artifact/PjFx4y6pbJpieYuzEbdZys (capacité `db`, export de 29 modèles, page brute de
`page-a-cocher.ts` regroupée par série, script jetable dans le scratchpad).

| Partie                                | Groupe                     | Notion                               | Types                           |
| ------------------------------------- | -------------------------- | ------------------------------------ | ------------------------------- |
| Vecteurs, droites et plans            | Combinaisons linéaires     | vecteurs de l'espace                 | Cours · Applications            |
| Vecteurs, droites et plans            | Droites et colinéarité     | colinéarité et alignement            | Cours · Applications            |
| Vecteurs, droites et plans            | Plans et coplanarité       | coplanarité et décomposition         | Cours · Applications            |
| Vecteurs, droites et plans            | Alignement et coplanarité  | Espace                               | Méthodes                        |
| Vecteurs, droites et plans            | —                          | Espace                               | Bilan                           |
| Vecteurs, droites et plans            | Pour aller plus loin       | combinaison linéaire (Vecteurs)      | Problèmes (hors bilan)          |
| Bases, repères et positions relatives | Bases et décomposition     | coplanarité et décomposition         | Cours · Applications            |
| Bases, repères et positions relatives | Repères et coordonnées     | coordonnées                          | Cours · Applications            |
| Bases, repères et positions relatives | Positions relatives        | positions relatives et intersections | Cours · Méthodes · Applications |
| Bases, repères et positions relatives | Configurations de l'espace | Espace                               | Problèmes                       |
| Bases, repères et positions relatives | —                          | Espace                               | Bilan                           |

18 séries, **19 modèles à écrire** : 6 cartes (une par groupe de Cours), 6 Cours (vrai/faux, choix), 2 Applications
(vecteur directeur sur le cube, TSPE-328 ; vecteurs coplanaires sur le cube, TSPE-330), 3 Méthodes (choisir la
démarche : alignement, coplanarité, parallélisme ; ranger les étapes de « D ∈ (ABC) »), 2 Problèmes (configurations,
TSPE-339). `a45a315b` est partagé par variation : la 0 (coplanarité) en partie 1, la 1 (droite parallèle à un plan)
en partie 2. Bilans : partie 1 → 8 existants + 7 neufs (~15) ; partie 2 → 10 existants + 6 neufs (~16).
Préparation : « Calculer avec les vecteurs du plan » (4 modèles de 2de), « Coordonnées et colinéarité dans le plan »
(5 modèles de 2de).

### Questions posées à David

1. Préparation : deux séries de modèles de 2de, `niveauxPreparation: ["2"]` ? Recommandation : oui.
2. « Pour aller plus loin » : les trois modèles de barycentres sont rangés sous « Vecteurs > combinaison linéaire »
   (vecteurs du plan), pas sous « Espace ». Notion de la série = ce nœud ? Recommandation : oui.
