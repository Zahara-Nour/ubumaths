# Chantier `premiere-spe` — modèles de chapitre de 1re spécialité

## Reprendre ici

_Mis à jour le 2026-12-12, découpage et titres validés._

- **État** : découpage de l'année validé (8 chapitres, dont 4 existants déjà faits) ; SQL de création écrit
  (scratchpad, collé dans la conversation) · **Prochaine action** : David passe le SQL dans Supabase, puis
  relecture en lecture seule, puis répartition des points (validation 2, skill `chapitres-niveau` § 4) ·
  **En attente de David** : le SQL de création · **Pièges en cours** : Probabilités et Suites sont publiés et
  liés à 2 chapitres de classe chacun ; leur renommage ne touche pas les chapitres de classe · **Worktree /
  branche** : aucun (journal sur `main`).

---

Premier essai du skill `chapitres-niveau` (écrit le 2026-12-12 d'après le chantier `terminale-spe`).

## Existant (prod, lecture seule, 2026-12-12)

| Modèle de chapitre                                          | id         | Statut    | Classes liées | Séries |
| ----------------------------------------------------------- | ---------- | --------- | ------------- | ------ |
| Quantifier le hasard - les probabilités                     | `c7546180` | published | 2             | 22     |
| Modéliser un phénomène discret : les suites                 | `8a9cb8f3` | published | 2             | 36     |
| La dérivation                                               | `ce84363c` | draft     | 0             | 34     |
| Modéliser un phénomène explosif : la fonction exponentielle | `e1405a47` | draft     | 0             | 23     |

Aucun point du programme relié. 230 points `1_SPE` ; rubriques sans chapitre : Second degré (22), Trigonométrie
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
