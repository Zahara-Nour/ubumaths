# Chantier `premiere-spe` — modèles de chapitre de 1re spécialité

## Reprendre ici

_Mis à jour le 2026-12-12, 8 modèles en prod._

- **État** : 8 modèles de chapitre `1_SPE` en prod, dans l'ordre, six sections chacun (4 neufs, 2 renommés) ·
  **Prochaine action** : répartition des points (validation 2), puis migration de données (skill
  `chapitres-niveau` § 4) · **En attente de David** : répartition proposée + question d'accès · **Pièges en
  cours** : Probabilités et Suites publiés, liés à 2 chapitres de classe chacun · **Worktree / branche** : aucun.

---

Premier essai du skill `chapitres-niveau` (écrit le 2026-12-12 d'après le chantier `terminale-spe`).

## Existant (prod, lecture seule, 2026-12-12)

| Modèle de chapitre                                          | id         | Statut    | Classes liées | Séries |
| ----------------------------------------------------------- | ---------- | --------- | ------------- | ------ |
| Quantifier le hasard - les probabilités                     | `c7546180` | published | 2             | 22     |
| Modéliser un phénomène discret : les suites                 | `8a9cb8f3` | published | 2             | 36     |
| La dérivation                                               | `ce84363c` | draft     | 0             | 34     |
| Modéliser un phénomène explosif : la fonction exponentielle | `e1405a47` | draft     | 0             | 23     |

Aucun point du programme relié. 238 points `1_SPE` ; rubriques sans chapitre : Second degré (22), Trigonométrie
(11), Calcul vectoriel et produit scalaire (23), Géométrie repérée (14). Transversales : vocabulaire et logique
(6), listes (6), automatismes (4), expérimentations (4).

## Choix de structure

- La Dérivation porte aussi la rubrique « Variations et courbes représentatives » (déjà dans ses séries).
- Probabilités : un seul chapitre (conditionnelles + variables aléatoires), comme le modèle existant.
- Parties transversales réparties dans les chapitres, pas de chapitre propre.

## Découpage validé (2026-12-12)

| #   | Chapitre                                                              | État            |
| --- | --------------------------------------------------------------------- | --------------- |
| 1   | Sortir du modèle linéaire : le second degré                           | neuf            |
| 2   | Modéliser un phénomène discret : les suites                           | existe          |
| 3   | Mesurer une vitesse de variation : la dérivation                      | existe, renommé |
| 4   | Quantifier le hasard : les probabilités                               | existe, renommé |
| 5   | Prolonger la notion d'angle : la trigonométrie                        | neuf            |
| 6   | Modéliser un phénomène explosif : la fonction exponentielle           | existe          |
| 7   | Calculer angles et longueurs dans tout triangle : le produit scalaire | neuf            |
| 8   | Calculer pour démontrer : la géométrie repérée                        | neuf            |

Raisons de l'ordre : le second degré sert à la dérivation ; la trigonométrie avant le produit scalaire (cosinus) ;
l'exponentielle après la dérivation et les suites géométriques ; géométrie et probabilités intercalées.

Raisons des titres : David a refusé la première série de titres ; ch. 1 et 8 sont les siens. Ch. 5 : « prolonger
la notion d'angle » (idée de David) — de l'angle du triangle rectangle à tout nombre réel, par l'enroulement ;
les fonctions sinus et cosinus sont en Terminale. Ch. 7 : ce que l'élève en fait (angles, longueurs, Al-Kashi
dans tout triangle), plus large que « l'orthogonalité ».

## Création en prod

SQL (une transaction) : 4 modèles `draft`, `grades = {1_SPE}`, auteur = celui des modèles existants, six sections
chacun ; renommages des ch. 3 et 4 ; `created_at` = 2026-12-12 18:00:00 UTC + rang en secondes, pour les 8.
Passé par David le 2026-12-12. Relu en lecture seule : 8 modèles dans l'ordre, six sections chacun, titres exacts.

| #   | id                                     |
| --- | -------------------------------------- |
| 1   | `0be4f7e7-9e33-48b8-857c-417dcc974dae` |
| 2   | `8a9cb8f3-8f01-467f-ae02-67f90f3bc9e1` |
| 3   | `ce84363c-18c1-43ac-a4da-fca91a9326c8` |
| 4   | `c7546180-0422-4526-a2ec-bf0470f3acfe` |
| 5   | `fe5096cf-8370-41c8-bb80-0e95e7dbdb06` |
| 6   | `e1405a47-2aeb-46a5-891f-9cdf6a6a209c` |
| 7   | `62cbc583-86ab-46a9-8d85-83194574a28c` |
| 8   | `aa4c302c-bfd1-4ba3-b970-f155074f486f` |
