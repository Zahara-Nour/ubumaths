# Lot d'écarts `libelles-prof-2`

## Reprendre ici

- **État** : lot fini. V337 corrigé par #4402 (mergée le 2026-12-21) ; la tâche de nuit barrera
  la ligne au registre (preuve verte).
- **Prochaine action** : aucune.
- **En attente de David** : rien.

## Journal

- 2026-12-21 : V337 vérifié, toujours vrai (`Creez`, `gerez`, `demineur` présents). Les fichiers
  cités sont écrits sans accents d'un bout à l'autre : tout leur texte affiché est corrigé, pas
  seulement les mots relevés (même défaut, mêmes fichiers ; pas de chasse dans d'autres fichiers).
- 2026-12-21 : accents rétablis dans les 11 fichiers (2 commits). Repérage par un dictionnaire
  des mots accentués de `src`, puis relecture de tous les mots des textes affichés (le
  dictionnaire ratait « comptabilisees », « Disponibilite », « Icone »…). Masculins : « Chapitre
  créé », « Tournoi créé », colonne « Créé le ». Vu à l'écran (`pnpm voir --ordi --chrome`) :
  nouveau tournoi, liste des tournois, liste des fiches. `check:incremental` 0 erreur,
  `lint:fast` propre. Aucune revue (libellés seuls, sans logique). Preuve V337 : le grep ne
  trouve plus rien ; la tâche de nuit barrera la ligne.
