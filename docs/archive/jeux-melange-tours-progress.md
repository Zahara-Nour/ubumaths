# Chantier `jeux-melange-tours` — chaque tour d'une partie mélangé

## Reprendre ici

- **État** : **clos**, PR #4254 mergée le 2026-12-18. En prod au prochain `pnpm deploy:prod`.
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Pièges** : `drawGameQuestions` est commun au Grand Prix et à la Bataille contre le Czar.

## Constat (2026-12-18)

David relance la même série au Grand Prix : les élèves retrouvent les mêmes questions dans le même
ordre. En prod, trois courses de la même série : graines neuves (~135 questions distinctes sur 144),
mais enchaînement des modèles identique (ordre de la série, tour après tour). Le premier modèle
n'a que 4 questions fixes : chaque course s'ouvre sur les mêmes.

## Décision (David, 2026-12-18)

Option 2 parmi trois : **mélanger chaque tour** (chaque tour contient toutes les lignes de la série,
dans un ordre tiré au hasard), plutôt que tout mélanger (un modèle pourrait manquer longtemps) ou
garder l'ordre des modèles (le début resterait reconnaissable).

## Fait

- `drawGameQuestions` (`src/lib/server/class-game/questions.ts`) mélange chaque tour (Fisher-Yates,
  hasard crypto) avant le plafond ; tests dans `class-game/__tests__/questions.test.ts` (rouges
  avant : un seul ordre sur 120 tours).
- Docs : `docs/systeme/grand-prix.md`, `docs/systeme/bataille-czar.md`.
