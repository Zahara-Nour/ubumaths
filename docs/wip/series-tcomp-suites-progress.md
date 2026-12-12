# Chantier `series-tcomp-suites` — séries « Je vérifie que j'ai compris », Suites (Tle comp.)

## Reprendre ici

_Mis à jour le 2026-12-12, découpage et composition proposés._

- **État** : découpage et composition proposés sur une seule page (validations 1 et 2 réunies) · **Prochaine
  action** : après la réponse de David, phase 0 du lot des 17 modèles à écrire · **En attente de David** :
  validation de la page et des 3 questions · **Pièges en cours** : modèle de chapitre en `draft`, 0 chapitre de
  classe lié · **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-12)

- Modèle de chapitre **« Suivre une évolution jusqu'à l'équilibre : les suites »**,
  `86b908f8-211e-4975-a4ed-423f13411646`, grades `T_COMP`, statut `draft`. Chapitres de classe liés : **0**. Aucune
  série rattachée. Nom court du niveau : « Term Comp ».
- 18 points reliés (ADR 0055) : contenus TCOMP-203, 204, 332, 205, 206, 207, 208 ; capacités 377, 209, 210, 211,
  212, 213, 214 ; démonstration 215 ; algorithmes 216, 217, 218. Aucun approfondissement. BO : limites en
  **approche intuitive** (pas de définition formelle), géométriques de raison positive seulement.
- Arbre : branche « Suites » → Limites de suites (définition, opérations, comparaison et encadrement, suites
  géométriques), Suites arithmético-géométriques (solution constante, suite auxiliaire, limite), Suites
  récurrentes (escalier), Modèles d'évolution (seuil), Généralités (explicite ou par récurrence).

## Inventaire (prod, publiés, 2026-12-12)

Chaque point a au moins un modèle publié. 59 modèles exportés (`export-question-templates.ts`) et lus variation
par variation : 27 portent `T_COMP`, les autres viennent de Tle spé et de 1re spé. Manquent : toutes les
Méthodes, les Cours des arithmético-géométriques et de l'escalier, des cartes de cours au périmètre de
complémentaires (celles de Tle spé parlent de comparaison et de q négatif), des problèmes du thème d'étude
« Modèles d'évolution ».

## Découpage et composition (validations 1 et 2, proposés le 2026-12-12)

Données : [`questions/series-tcomp-suites-composition.py`](questions/series-tcomp-suites-composition.py)
(22 séries + 1 de Préparation, modèles × quantité, à écrire, notes). Page à cocher, une fiche par modèle rangée
par série : https://claude.ai/artifact/5BxRAEiaQmVmzappzh8ac9 (capacité `db`, page brute de `page-a-cocher.ts`
regroupée par un script jetable).

| #   | Série                                                                            | Notion                          | Modèles                                                                                                                                                    | Q   | À écrire |
| --- | -------------------------------------------------------------------------------- | ------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | --- | -------- |
| S1  | Limites de suites · Notion de limite · Cours                                     | définition                      | `ba77e306`, `43f277b2` ×3, `958f5f05` ×3                                                                                                                   | 7   | 0        |
| S2  | Limites de suites · Notion de limite · Applications                              | définition                      | `849aabbc` ×4, `494426b8` ×3                                                                                                                               | 7   | 0        |
| S3  | Limites de suites · Opérations sur les limites · Cours                           | opérations                      | `5359e896`, `07bce646` ×6                                                                                                                                  | 7   | 0        |
| S4  | Limites de suites · Opérations sur les limites · Applications                    | opérations                      | `94e4d691` ×5                                                                                                                                              | 5   | 0        |
| S5  | Limites de suites · Inégalités et gendarmes · Cours                              | comparaison et encadrement      | `f8b8ca36` ×3, `2b29942c` ×2                                                                                                                               | 5   | 1        |
| S6  | Limites de suites · Inégalités et gendarmes · Applications                       | comparaison et encadrement      | `98ba277c` ×4                                                                                                                                              | 4   | 0        |
| S7  | Limites de suites · Suites géométriques · Cours                                  | suites géométriques             | `22d00398` ×2, `9105f61f`                                                                                                                                  | 3   | 2        |
| S8  | Limites de suites · Suites géométriques · Applications                           | suites géométriques             | `1ebd1c86` ×4, `708f8a08` ×3                                                                                                                               | 7   | 0        |
| S9  | Limites de suites · Choisir une méthode · Méthodes                               | Limites de suites               | —                                                                                                                                                          | 0   | 2        |
| S10 | Limites de suites · Somme géométrique · Démonstrations                           | suites géométriques             | `bb6dedba` ×5                                                                                                                                              | 5   | 0        |
| S11 | Limites de suites · Bilan                                                        | Limites de suites               | `43f277b2`, `958f5f05`, `849aabbc`, `494426b8`, `07bce646`, `94e4d691`, `f8b8ca36`, `2b29942c`, `98ba277c`, `22d00398`, `9105f61f`, `1ebd1c86`, `708f8a08` | 16  | —        |
| S12 | Suites arithmético-géométriques · Suites arithmético-géométriques · Cours        | Suites arithmético-géométriques | —                                                                                                                                                          | 0   | 2        |
| S13 | Suites arithmético-géométriques · Suites arithmético-géométriques · Méthodes     | Suites arithmético-géométriques | —                                                                                                                                                          | 0   | 3        |
| S14 | Suites arithmético-géométriques · Suites arithmético-géométriques · Applications | Suites arithmético-géométriques | `ba3ddc52` ×3, `81ff485d` ×4, `9f14d672` ×3                                                                                                                | 10  | 0        |
| S15 | Suites arithmético-géométriques · Modéliser une évolution · Méthodes             | Suites                          | `37c78d5e` ×3, `54a012bf` ×2                                                                                                                               | 5   | 0        |
| S16 | Suites arithmético-géométriques · Modéliser une évolution · Problèmes            | Suites                          | `45da9678` ×4, `651907b3` ×3, `2be2fa38` ×2, `71cf9063`, `77a5b60b`                                                                                        | 11  | 3        |
| S17 | Suites arithmético-géométriques · Bilan                                          | Suites                          | `ba3ddc52`, `81ff485d`, `9f14d672`, `37c78d5e`, `54a012bf`, `45da9678`, `651907b3`, `2be2fa38`, `71cf9063`, `77a5b60b`                                     | 17  | —        |
| S18 | Suites récurrentes · Représenter et conjecturer · Cours                          | escalier                        | —                                                                                                                                                          | 0   | 2        |
| S19 | Suites récurrentes · Représenter et conjecturer · Méthodes                       | escalier                        | —                                                                                                                                                          | 0   | 2        |
| S20 | Suites récurrentes · Représenter et conjecturer · Applications                   | escalier                        | `37192c60` ×3, `667a3618` ×4, `146a7c79` ×2                                                                                                                | 9   | 0        |
| S21 | Suites récurrentes · Seuils, termes et constantes · Algorithmes                  | Suites                          | `19961e67` ×2, `92120570`, `aa3cb8e7` ×2, `44196bc2`, `4981126a`, `bd1cb5fb` ×2, `3fc4d098`, `4c1a5c19` ×2                                                 | 12  | 0        |
| S22 | Suites récurrentes · Bilan                                                       | Suites                          | `37192c60`, `667a3618`, `146a7c79`                                                                                                                         | 6   | —        |
| S23 | Préparation · Suites géométriques (rappels de 1re)                               | —                               | `5394f049`, `e67b1cbd` ×2, `aeb1389d` ×2, `53facec2`, `b72fae4a` ×2, `e7cfe442`, `0b686e01`                                                                | 10  | 0        |

23 séries, ~146 questions (bilans compris), **17 modèles à écrire** : 3 cartes, Cours (S7, S12, S18), toutes
les Méthodes (S9, S13, S19), 3 Problèmes du thème « Modèles d'évolution » (refroidissement de Newton, dette,
Verhulst).

### Questions posées à David

1. `niveauxAcceptes: ["1_SPE", "T_SPE"]` (5 modèles de 1re spé, 5 de Tle spé) ? Recommandation : oui.
2. Préparation « Suites géométriques (rappels de 1re) », 10 questions, `niveauxPreparation: ["1_SPE"]` ?
   Recommandation : oui.
3. S16 Problèmes (~14) : `45da9678` ×2 au lieu de ×4 ? Recommandation : oui.

### Écartés

Voir `ECARTES` dans le fichier de composition : 15 modèles (Tle spé hors périmètre : comparaison, convergence
monotone, q négatif, ℓ = f(ℓ), e par les factorielles ; 1re spé déjà vus ; `8222c89c` formulé « en 1re »).
`f1963ef2` (seuil par ln) va au ch. 4.

## Journal

- 2026-12-12 : chapitre retrouvé, 18 points, 59 modèles exportés et lus ; découpage et composition publiés sur
  une seule page.
