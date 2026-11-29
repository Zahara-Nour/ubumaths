# Chantier « questions-2de-497 » — le point 2-497 de la seconde, par un modèle de 6e

> Point ajouté le 2026-11-29 par `idees-2de-probabilites` (clos) sans modèle prévu ; relevé par la clôture de
> `questions-2de-programmes` (`docs/systeme/programmes/bornes/lycee/2de.md` § Couverture).

## Reprendre ici

_Mis à jour le 2026-11-29, PR ouverte._

- **État** : migration `20261129181251_questions_2de_497_rangement_tags` (niveau `2` + tag 2-497 sur
  `78dcb478`) dans la PR.
- **Prochaine action** : merge, puis `db:migrate` par David, vérification en prod, versement dans `2de.md`
  (déjà écrit dans la PR), journal archivé.
- **En attente de David** : `db:migrate` après le merge.
- **Pièges en cours** : aucun. **Worktree / branche** : `ubumaths-wt-questions-2de-497` · `feat/questions-2de-497`.

## 1. Décision (2026-11-29)

David, « oui » à la reco : réemployer le modèle publié de 6e `78dcb478` « Une probabilité est comprise entre 0
et 1 » (6-186, rangé sur « probabilité simple ») plutôt qu'un modèle neuf, comme `idees-2de-probabilites` l'a
fait pour ses modèles de 4e (F2 à F4). Accès : le modèle est déjà publié ; il est en plus proposé en seconde et
compte pour 2-497. Personne ne lit rien de neuf.

Fichier exporté de prod : `scripts/questions/questions-2de-497-publies/78dcb478.json` (`rangement` :
`niveauxAjoutes ["2"]`, `pointsAjoutes ["2-497"]`) ; relevé : niveaux {6} → {6, 2}, tags {6-186} + 2-497.

`migrations-rangement-tags` vert en local (289 tests). `security-auditor` : aucun finding (SQL identique à `20261129152215` pour niveauxAjoutes/pointsAjoutes ; prod conforme au relevé, 2-497 sur le nœud du modèle).
