# Chantier `idees-6e-probabilites`

## Reprendre ici

_Mis à jour le 2026-11-29, chantier clos._

- **État** : rubrique 6P2 publiée. F1 (78dcb478 +2 variations), F2 (101cd4bd +1), F3 (cc4bd4ba, publié).
- **Reste** : branche `docs/idees-6e-probabilites` à supprimer (`-D`, contenu déjà sur `main`) ; durée de
  101cd4bd (20 s), courte pour la variation à trois cases, laissée telle quelle.

Page à cocher : https://claude.ai/artifact/VQFwvsd6EkYSftosx7iXRm (Oui / Non / Autrement + note, collection
`verdicts`).

## Phase 0 (2026-11-29)

| Fiche | Idée                                                                       | Recommandation           | Point |
| ----- | -------------------------------------------------------------------------- | ------------------------ | ----- |
| F1    | Placer des évènements sur l'échelle de 0 à 1 (zones ; valeur exacte)       | 2 variations de 78dcb478 | 6-186 |
| F2    | Une probabilité en fraction, en décimal et en pourcentage (trois cases)    | 1 variation de 101cd4bd  | 6-187 |
| F3    | Tirer parmi plusieurs sortes : une sorte, « ne pas », « ou »               | modèle neuf, 3 var.      | 6-187 |
| R     | Vocabulaire (CM, non attendu en 6e), évènements dont la zone est d'opinion | rien                     | —     |

Aucun outil ne manque. Question d'accès : personne ne gagne d'accès (variations de modèles publiés, modèle neuf
rangé).

## Journal

- 2026-11-29 : rubrique 6P2 réservée sur `main` (ba9ecde3a9). Les 3 exercices lus dans la copie locale ; nos
  modèles de probabilités de tous les niveaux relevés en prod ; BO et bornes de 6-186 à 6-188 lus. Page à cocher
  publiée.
- 2026-11-29 : David : « je valide » (page à cocher sans verdict) : F1, F2 (une variation à trois cases),
  F3, R tels que recommandés. 78dcb478 et 101cd4bd réservés (a443560c28). Lot écrit
  (`docs/wip/questions/idees-6e-probabilites-{publies,neufs}.py`). Piège levé : le motif `a:number` refuse
  une fraction (`bad_form`, spec). Accords au singulier par `{{if:r==1|…}}` ; sorte demandée de F3 à 2 au
  moins. Essai en base locale : copies d'essai d'une variation chacune, rendues par `pnpm voir` (0 erreur de
  console), puis supprimées. Migration de contenu générée et `migrations-contenu-publie` vert, puis retirée :
  elle partira avec le rangement, régénérée sur la prod.
- 2026-11-29 : #3423 mergée (fichiers du lot seuls, CI verte). David crée le brouillon F3 en prod (cc4bd4ba,
  id écrit dans le worktree de rangement). Migrations de rangement et de contenu générées ; tests
  `migrations-rangement-tags` et `migrations-contenu-publie` verts, 8 échecs avec les deux migrations vidées.
  `security-auditor` : aucun finding bloquant (non bloquant : un modèle absent passerait en silence →
  vérifier en prod après `db:migrate`).
- 2026-11-29 : #3425 mergée ; `db:migrate` (dry-run : seules nos 2 migrations) ; vérifié en prod (MCP).
- 2026-11-29 : David valide la relecture (« je valide », sans verdict en base) et publie cc4bd4ba (relu :
  `published`). Garde des niveaux verte. Rubrique « publiée », réservations levées, journal versé ici.
  Chantier clos.
