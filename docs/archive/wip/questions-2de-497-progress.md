# Chantier « questions-2de-497 » — le point 2-497 de la seconde, par un modèle de 6e

> Point ajouté le 2026-11-29 par `idees-2de-probabilites` (clos) sans modèle prévu ; relevé par la clôture de
> `questions-2de-programmes` (`docs/systeme/programmes/bornes/lycee/2de.md` § Couverture).

## Reprendre ici

_Mis à jour le 2026-11-29 : **chantier clos**, journal archivé._

- **État** : #3412 mergée, `db:migrate` lancé par David ; vérifié en prod : `78dcb478` a `grades` {6, 2}, points
  6-186 et 2-497, `updated_at` inchangé. Versement : `docs/systeme/programmes/bornes/lycee/2de.md` § Couverture.
- **Prochaine action** : aucune. **En attente de David** : rien. **Worktree / branche** : aucun.

## 1. Décision (2026-11-29)

David, « oui » à la reco : réemployer le modèle publié de 6e `78dcb478` « Une probabilité est comprise entre 0
et 1 » (6-186, rangé sur « probabilité simple ») plutôt qu'un modèle neuf, comme `idees-2de-probabilites` l'a
fait pour ses modèles de 4e (F2 à F4). Accès : le modèle est déjà publié ; il est en plus proposé en seconde et
compte pour 2-497. Personne ne lit rien de neuf.

Fichier exporté de prod : `scripts/questions/questions-2de-497-publies/78dcb478.json` (`rangement` :
`niveauxAjoutes ["2"]`, `pointsAjoutes ["2-497"]`) ; relevé : niveaux {6} → {6, 2}, tags {6-186} + 2-497.

`migrations-rangement-tags` vert en local (289 tests). `security-auditor` : aucun finding (SQL identique à `20261129152215` pour niveauxAjoutes/pointsAjoutes ; prod conforme au relevé, 2-497 sur le nœud du modèle).
