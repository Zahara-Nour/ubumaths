# Chantier `idees-6e-probabilites`

## Reprendre ici

_Mis à jour le 2026-11-29, PR des fichiers du lot ouverte._

- **État** : lot écrit (branche `feat/idees-6e-probabilites`) : 78dcb478 +2 variations (F1), 101cd4bd +1
  (F2), modèle neuf « Tirer au hasard : une sorte, ne pas, ou » (F3). Specs vertes (20, 28, 17), joués en
  base locale. Aucune migration encore.
- **Prochaine action** : PR des fichiers mergée → worktree de rangement sur `origin/main`, David crée le
  brouillon F3 (`create-questions --dir <absolu>/scripts/questions/idees-6e-probabilites-neufs --publier`),
  puis migrations de rangement (F3 : nœud + 6-187) et de contenu (78dcb478, 101cd4bd), régénérées.
- **En attente de David** : rien avant le merge.
- **Pièges en cours** : spec d'un associer = position AFFICHÉE de l'étiquette (lue au tirage de la spec) ;
  `bad_form` d'un motif → `constraintViolations: ["form"]` dans la spec.
- **Worktree / branche** : `../ubumaths-wt-idees-6e-probabilites-lot`, `feat/idees-6e-probabilites` ;
  `../ubumaths-wt-idees-6e-probabilites` (`docs/…`, journal seul, déjà sur `main`) à retirer.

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
