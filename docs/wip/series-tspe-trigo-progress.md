# Chantier `series-tspe-trigo` — séries « Je vérifie que j'ai compris », Sinus et cosinus (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-14, découpage et composition proposés._

- **État** : découpage et composition proposés sur une seule page (validations 1 et 2) · **Prochaine action** : la
  réponse de David, puis la phase 0 du lot (14 neufs + erreurs prévues de 20 publiés) · **En attente de David** :
  la page https://claude.ai/artifact/PNKASoD3cbT34N6njwck4A et les 4 questions ci-dessous · **Pièges en cours** :
  aucun · **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Modéliser un phénomène périodique : sinus et cosinus »**,
  `f5d83082-df19-423c-a660-ccfc4e3c8c0a`, grades `T_SPE`, statut `draft`, section « Préparation » présente.
  Chapitres de classe liés : **0**. Aucune série rattachée.
- 13 points reliés (ADR 0055), tous sous **Fonctions trigonométriques** (`26ca7245`, notion de la branche Fonctions) :
  - la notion elle-même : TSPE-453 (fonctions sin et cos), 599 (courbes), 460 (fonction tangente, approfondissement) ;
  - parité et périodicité (`731d1b43`) : 597, 598, 456, 601 ;
  - dérivées et variations (`e11a0649`) : 454, 600, 459 (étudier une fonction, optimum) ;
  - cosinus et sinus d'un réel (`f7e20059`, sous-notion de 1re spé) : 455 (lier courbe et cercle) ;
  - équations (`17ebe7a5`) : 457 ; inéquations (`66bba873`) : 458.
- Ni démonstration ni exemple d'algorithme au BO de la rubrique → pas de série Démonstrations ni Algorithmes.
  Le nœud commun des deux bilans est la notion « Fonctions trigonométriques ».

## Inventaire (prod, publiés, 2026-12-14)

27 modèles publiés `T_SPE` sous la notion ou tagués d'un point du chapitre, 0 brouillon `T_SPE`. Aucune carte, aucun
Cours, aucune Méthode de Tle spé. Hors de la notion : `f52b93c4` (dérivée de cos u, sin u : la Convexité n'a pris que
v1, v2, v5, v6, ses v3, v4 restent à ce chapitre), `ab0f98c4` (encadrement avec cos n, déjà au ch. 1). En 1re spé,
une trentaine de modèles publiés sur le cercle, les valeurs remarquables et les angles associés (Préparation).

- **Retenus** : 25 de Tle spé, 10 de 1re spé en Préparation (détail : `S` du fichier de composition). Écartés : voir
  `ECARTES`.
- **Sans erreur prévue** sur une case d'écriture (variations retenues, relevé par script sur l'export de prod) :
  `0a2d3681` v1–v4 · `42f091c1` v1–v3 · `463f483e` v1–v4 · `5072030d` v1–v4 · `68db64b0` v1, v2 · `7026a36a` v1–v3 ·
  `77b5e06d` v1–v4 · `7df468d6` v1–v4 · `99c772c0` v1, v2 · `9c7fb7cf` v1–v4 · `afd9b3ff` v1–v5 · `cac2d6ed` v1–v3 ·
  `f96d3e43` v1, v2 · `fccd570b` v1–v3 · `fe0dd759` v2–v4 · `fece187e` v1–v4 (16 de Tle spé) ; en Préparation
  (1re spé) : `5a89b292` v1–v5 · `679a2e3e` v1–v3 · `aad6c700` v1–v6 · `f7194c9d` v1–v6.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-14)

Données : [`questions/series-tspe-trigo-composition.py`](questions/series-tspe-trigo-composition.py)
(19 séries dont 2 de Préparation, 134 questions comptées par script). Page à cocher, une fiche par série :
https://claude.ai/artifact/PNKASoD3cbT34N6njwck4A (capacité `db`).

| Partie                              | Groupe                               | Notion                     | Types                            |
| ----------------------------------- | ------------------------------------ | -------------------------- | -------------------------------- |
| Les fonctions sinus et cosinus      | Courbes et cercle trigonométrique    | Fonctions trigonométriques | Cours · Applications             |
| Les fonctions sinus et cosinus      | Parité et périodicité                | parité et périodicité      | Cours · Méthodes · Applications  |
| Les fonctions sinus et cosinus      | Dérivées et variations               | dérivées et variations     | Cours · Méthodes · Applications  |
| Les fonctions sinus et cosinus      | —                                    | Fonctions trigonométriques | Bilan (19)                       |
| Les fonctions sinus et cosinus      | Pour aller plus loin                 | Fonctions trigonométriques | Problèmes (tangente, hors bilan) |
| Équations, inéquations et problèmes | Équations                            | équations                  | Cours · Méthodes · Applications  |
| Équations, inéquations et problèmes | Inéquations                          | inéquations                | Méthodes · Applications          |
| Équations, inéquations et problèmes | Étudier une fonction trigonométrique | dérivées et variations     | Problèmes                        |
| Équations, inéquations et problèmes | —                                    | Fonctions trigonométriques | Bilan (16)                       |

**14 modèles à écrire** (N1 à N14, tous `T_SPE`) : 4 cartes, 4 vrai ou faux de Cours, 2 Méthodes à choix, 2 Méthodes à
étapes, 2 Problèmes (trapèze inscrit dans un demi-cercle ; phénomène périodique). Préparation (`niveauxPreparation:
["1_SPE"]`) : « Le cercle trigonométrique » (6 questions) et « Cosinus et sinus d'un réel » (9 questions).

### Questions posées à David

1. `42f091c1` (cos(2x) = a) : une question dans « Équations · Applications », au-delà du « type cos x = a » du BO ?
   Recommandation : oui.
2. « Parité et périodicité · Applications » à 11 questions : la garder entière ? Recommandation : oui (lecture
   graphique et calcul, deux capacités du BO).
3. Préparation : `niveauxPreparation: ["1_SPE"]`, deux séries ? Recommandation : oui.
4. Erreurs prévues : compléter les 20 modèles publiés repris qui n'en ont pas (16 de Tle spé, 4 de 1re spé de la
   Préparation), tangente comprise ? Recommandation : oui.
