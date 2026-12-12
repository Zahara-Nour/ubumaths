# Chantier `series-tspe-suites` — séries « Je vérifie que j'ai compris », Récurrence et limites de suites (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-12, découpage et composition validés._

- **État** : découpage + composition **validés** par David (« je valide », validations 1 et 2 réunies) ·
  **Prochaine action** : phase 0 du lot des 24 modèles (une ligne par modèle : ce qu'il demande, forme, un point),
  à faire valider ; puis worktree `series-tspe-suites` · **En attente de David** : rien · **Pièges en cours** : modèle
  de chapitre en `draft`, 0 chapitre lié ; Préparation : outil manquant n° 121 ; `niveauxAcceptes: ["T_COMP"]` ·
  **Worktree / branche** : aucun (journal sur `main`). Page : https://claude.ai/artifact/DoTBfV6UCWu3NEY3zQdQm4

---

## Chapitre (prod, lecture seule, 2026-12-12)

- Modèle de chapitre **« Prouver pas à pas, prédire à l'infini : récurrence et limites de suites »**,
  `fa176f0d-28a1-41d5-afbb-7d201e75b371`, grades `T_SPE`, statut `draft`. Chapitres de classe liés : **0**. Aucune
  série rattachée.
- Nom court du niveau : « Term Spé ».
- Points (répartition du journal d'année) : rubrique Suites du BO sauf TSPE-391 (ch. 3), plus TSPE-304 et TSPE-302.
  Contenus 378, 569, 379, 380, 381, 570, 382, 383, 384 ; capacités 385, 386, 387 ; démonstrations 388, 389, 390 ;
  algorithmes 392, 393 ; approfondissements 394, 395, 396, 571. Aucun point « listes Python » en T_SPE.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-12)

Données : [`questions/series-tspe-suites-composition.py`](questions/series-tspe-suites-composition.py) (21 séries,
modèles × quantité, à écrire, notes). Page à cocher (fiches de la prod rangées par série, capacité `db`) :
https://claude.ai/artifact/DoTBfV6UCWu3NEY3zQdQm4. Script d'assemblage jetable dans le scratchpad (page brute de
`page-a-cocher.ts` sur l'export de 47 modèles, fiches réordonnées et retitrées « S*n* groupe · type ×*q* »).

| Partie                      | Groupe                       | Notion                     | Types                  |
| --------------------------- | ---------------------------- | -------------------------- | ---------------------- |
| Raisonnement par récurrence | Principe de récurrence       | structure d'une récurrence | Cours · Méthodes       |
| Raisonnement par récurrence | Récurrence et suites         | structure d'une récurrence | Applications           |
| Raisonnement par récurrence | —                            | structure d'une récurrence | Bilan                  |
| Limites de suites           | Définition d'une limite      | définition                 | Cours · Applications   |
| Limites de suites           | Opérations                   | opérations                 | Cours · Applications   |
| Limites de suites           | Suites géométriques          | suites géométriques        | Cours · Applications   |
| Limites de suites           | Comparaison et encadrement   | comparaison et encadrement | Cours · Applications   |
| Limites de suites           | Convergence monotone         | convergence monotone       | Cours · Applications   |
| Limites de suites           | Choisir une méthode          | Limites de suites          | Méthodes               |
| Limites de suites           | Limites de suites            | Limites de suites          | Démonstrations         |
| Limites de suites           | Seuils et valeurs approchées | aucune                     | Algorithmes            |
| Limites de suites           | Phénomènes d'évolution       | aucune                     | Problèmes              |
| Limites de suites           | —                            | aucune                     | Bilan 1 · Bilan 2      |
| Limites de suites           | Pour aller plus loin         | aucune                     | Problèmes (hors bilan) |

21 séries, 125 questions tirées de l'existant (bilans compris), **24 modèles à écrire** (Cours : cartes et
choix ; toutes les Méthodes ; 2 Applications de récurrence ; 1 de convergence monotone ; 2 Problèmes).

### Préparation (proposée)

Séries de 1re spé : Sens de variation · Applications ; Notion de limite · Cours ; Géométriques · Terme général ·
Applications ; Géométriques · Somme des termes · Applications ; Seuil · Algorithmes. Outil manquant n° 121.

### Questions posées à David

1. Modèles tagués d'un point du ch. 3 (TSPE-402, 577, 578, 579 : opérations, gendarmes, forme indéterminée) pris
   **aussi** dans les Applications du ch. 1 (S8, S12), répartition des points inchangée ? Recommandation : oui.
2. `niveauxAcceptes: T_COMP` pour `22d00398`, `9105f61f`, `f8b8ca36` ? Recommandation : oui.
3. La liste de Préparation convient-elle ?

### Réponse de David (2026-12-12)

« Je valide », en réponse à la question qui reprenait les trois recommandations : **1. oui** (modèles tagués ch. 3
pris aussi en S8, S12, répartition inchangée) ; **2. oui** (`niveauxAcceptes: ["T_COMP"]`) ; **3. Préparation
telle que proposée** (en attente de l'outil n° 121).

### Écartés

`f1963ef2` (ln, ch. 7), `0fb97bb9` (croissances comparées, ch. 3), `2e10cd76` (moyenne d'une suite
arithmético-géométrique), `d3cf8005` (négation, logique générale ; la négation est vérifiée sur la définition de la
limite), modèles de 1re spé (Préparation), `ba3ddc52` (redondant), suites uₙ₊₁ = f(uₙ) et ℓ = f(ℓ) (ch. 6).

## Journal

- 2026-12-12 : chapitre retrouvé, points relevés, inventaire (47 modèles exportés et lus variation par variation),
  découpage et composition publiés sur une seule page.
- 2026-12-12 : découpage et composition validés par David en une fois.
