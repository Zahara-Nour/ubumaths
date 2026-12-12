# Chantier `troisieme` — modèles de chapitre de 3e

## Reprendre ici

_Mis à jour le 2026-12-12, découpage validé._

- **État** : découpage validé (ordre et structure) ; script de création prêt (titres recommandés) · **Prochaine
  action** : David passe le script, puis relecture en lecture seule et ids notés ici · **En attente de David** :
  confirmer que « je valide » vaut aussi pour les titres recommandés, puis passer le script · **Pièges en cours** :
  `created_by` pris sur les modèles de Seconde (aucun modèle `3` avant) · **Worktree / branche** : aucun.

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

## Découpage validé (2026-12-12)

Ordre et structure validés par David (« je valide »). Titres : les recommandations ci-dessous, à confirmer.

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

Raisons de l'ordre : fractions d'abord (quotients du calcul littéral, probabilités) ; puissances avant le calcul
littéral (expressions avec puissances) ; factoriser (ch. 4) avant le produit nul (ch. 8) ; notion de fonction tôt
(ch. 5) avant linéaires puis affines ; Thalès (ch. 3) avant le lien proportionnalité ↔ Thalès (ch. 7) ;
linéaires (ch. 7) avant la résolution graphique de ax ⩾ b (ch. 8) ; statistiques avant probabilités (fréquence ↔
probabilité) ; x² = a (ch. 12) après le produit nul et les fonctions ; géométrie et données intercalées.

## Choix de structure (validés)

- Triangles coupé en deux : Thalès (ch. 3), trigonométrie (ch. 11), notions distinctes, espacées.
- Calcul littéral coupé en deux : calculer (ch. 4), résoudre (ch. 8), comme en Seconde.
- Fonctions coupé en quatre : notion (ch. 5), linéaires (ch. 7), affines (ch. 10), fonction carré (ch. 12).
- Réunions : Proportionnalité + fonctions linéaires (ch. 7 ; le BO range les linéaires sous Proportionnalité) ;
  Racine carrée + fonction carré (ch. 12 ; résolution graphique de x² = a).
- La pensée informatique : pas de chapitre, points répartis (§ 4). Automatismes isolés : 3-010 → ch. 1,
  3-011 → ch. 4.
