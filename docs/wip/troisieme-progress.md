# Chantier `troisieme` — modèles de chapitre de 3e

## Reprendre ici

_Mis à jour le 2026-12-12, relevé fait._

- **État** : relevé fait, découpage proposé · **Prochaine action** : création en prod (skill
  `chapitres-niveau` § 3) une fois le découpage validé · **En attente de David** : validation 1 (ordre, puis
  titres) · **Pièges en cours** : aucun modèle `3` existant, `created_by` à prendre sur les modèles de Seconde ·
  **Worktree / branche** : aucun.

---

Skill `chapitres-niveau`, niveau `3` (clé de `src/lib/types/grades.ts`).

## Existant (prod, lecture seule, 2026-12-12)

Aucun modèle de chapitre `3`. Aucun fichier `scripts/series/chapitres/3-*.json`.

70 points `3` non archivés :

| Rubrique                                              | Points | Premier code |
| ----------------------------------------------------- | ------ | ------------ |
| Nombres et calculs › Nombres rationnels               | 2      | 3-001        |
| Nombres et calculs › Puissances                       | 5      | 3-004        |
| Nombres et calculs › Racine carrée                    | 3      | 3-008        |
| Nombres et calculs › Multiples et diviseurs (aut.)    | 1      | 3-010        |
| Nombres et calculs › Calcul littéral (aut.)           | 1      | 3-011        |
| Nombres et calculs › Calcul littéral et algébrique    | 9      | 3-012        |
| Espace et géométrie › Représentation de l'espace      | 4      | 3-018        |
| Espace et géométrie › Triangles                       | 6      | 3-022        |
| Espace et géométrie › Translations et vecteurs        | 4      | 3-024        |
| Données et probabilités › Statistiques                | 6      | 3-028        |
| Données et probabilités › Probabilités                | 3      | 3-033        |
| Proportionnalité, fonctions › Proportionnalité (aut.) | 2      | 3-068        |
| Proportionnalité, fonctions › Proportionnalité        | 3      | 3-036        |
| Proportionnalité, fonctions › Fonctions               | 12     | 3-039        |
| La pensée informatique (transversale)                 | 5      | 3-047        |

Le BO (`src/lib/server/programmes/transcriptions/cycle-4/3-*.md`) ne donne ni durées ni ordre. Il range les
fonctions linéaires sous « Proportionnalité » (« Connaitre et utiliser les fonctions linéaires ») et relie la
proportionnalité au théorème de Thalès.

## Découpage proposé (validation 1, en attente)

| #   | Chapitre (titre recommandé)                                | Contenu du BO                                           | Sem. |
| --- | ---------------------------------------------------------- | ------------------------------------------------------- | ---- |
| 1   | Simplifier pour mieux calculer : les fractions             | Nombres rationnels (+ décomposition en facteurs)        | 2    |
| 2   | Écrire l'infiniment grand et petit : les puissances        | Puissances, notation scientifique                       | 2,5  |
| 3   | Calculer une longueur inaccessible : le théorème de Thalès | Triangles (Thalès, réciproque, contraposée)             | 3    |
| 4   | Choisir la bonne écriture : développer et factoriser       | Calcul littéral (calcul, identités remarquables)        | 3    |
| 5   | Décrire une dépendance : la notion de fonction             | Fonctions (représentations, image, antécédent)          | 2    |
| 6   | Résumer une série : médiane et quartiles                   | Statistiques                                            | 2    |
| 7   | Modéliser la proportionnalité : les fonctions linéaires    | Proportionnalité + Fonctions (linéaires)                | 3    |
| 8   | Trouver toutes les solutions : équations et inéquations    | Calcul littéral (produit nul, ax ⩾ b, analyse-synthèse) | 2,5  |
| 9   | Décrire un glissement : translations et vecteurs           | Translations et vecteurs                                | 2,5  |
| 10  | Lire une droite : les fonctions affines                    | Fonctions (affines)                                     | 2    |
| 11  | Relier angles et longueurs : la trigonométrie              | Triangles (trigonométrie)                               | 2,5  |
| 12  | Résoudre x² = a : racine carrée et fonction carré          | Racine carrée + Fonctions (fonction carré)              | 2    |
| 13  | Simuler pour prévoir : les probabilités                    | Probabilités                                            | 2    |
| 14  | Couper un solide : la sphère et les sections               | Représentation de l'espace                              | 2    |

Total 33 semaines ; juin : révisions et brevet. Tous neufs.
