# Chantier `idees-6e-bissectrices`

## Reprendre ici

_Mis à jour le 2026-11-29, après #3406._

- **État** : #3406 mergée, `db:migrate` fait (seule migration en attente) ; en prod, e60b68f8 a 5 variations et
  18 specs, 03bf0d26 en a 2 et 10 specs, toujours publiés.
- **Prochaine action** : lire les verdicts de David (`question_template_reviews` des deux modèles, `reviewed_at`
  après le 2026-11-29 19 h), corriger les « À revoir », puis rubrique « publiée » et réservations levées.
- **En attente de David** : relecture dans `/dev/modeles?titre=bissectrice` (variations 4 et 5 de e60b68f8,
  variation 2 de 03bf0d26).
- **Pièges en cours** : copies « (essai local) » des deux modèles dans la base locale (brouillons, sans point).
- **Worktree / branche** : aucun (retirés par `pr:merger`).

Page à cocher : https://claude.ai/artifact/NafJRGzjpENcGUBtykygPR (Oui / Non / Autrement + note, collection `verdicts`).

## Phase 0 (2026-11-29)

Fiches (détail sur la page à cocher et dans le relevé) :

| Fiche | Idée                                                                    | Recommandation          | Point |
| ----- | ----------------------------------------------------------------------- | ----------------------- | ----- |
| F1    | Prendre la moitié (angle entier donné, 21 à 169°, moitié au demi-degré) | 1 variation de e60b68f8 | 6-171 |
| F2    | Tableau à 4 colonnes : la moitié ou le double selon la colonne          | 1 variation de e60b68f8 | 6-171 |
| F3    | Construire la bissectrice d'un angle tiré (aigu, obtus, très ouvert)    | 1 variation de 03bf0d26 | 6-172 |
| R     | Sens inverse (déjà v3), angles au-delà de 180°, problèmes inventés      | rien                    | —     |

Aucun outil ne manque. Question d'accès : personne ne gagne d'accès (variations de modèles publiés).

## Journal

- 2026-11-29 : rubrique réservée sur `main` (fdb3d92e9a). Les 3 exercices 6G5 lus dans la copie locale ; nos
  modèles relevés en prod (6-171, 6-172, et recherche « bissectrice » dans tous les modèles : seuls e60b68f8 et
  03bf0d26). Page à cocher publiée.
- 2026-11-29 : David valide toutes les fiches (« je valide », page à cocher vide). e60b68f8 et 03bf0d26 réservés,
  exportés de prod, variations ajoutées à la fin. Essai local : tableau de F2 tourné (une ligne par cas : à
  4 colonnes il débordait sur téléphone) ; figure de F1 descendue (O et A coupés pour un angle très ouvert).
- 2026-11-29 : #3406 mergée (f64e8fcee9). `migration list --linked` : seule 20261129180344 en attente ;
  `db:migrate` fait, vérifié en prod (5 et 2 variations, 18 et 10 specs, statuts publiés).
