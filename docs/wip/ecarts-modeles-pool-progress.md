# Chantier `ecarts-modeles-pool` — mots à placer jamais montrés (V430)

## Reprendre ici

_Mis à jour le 2026-12-27._

- **État** : V430 vérifié en prod (lecture seule), rien de codé. Phase 0 posée à David.
- **Prochaine action** : après sa réponse, écrire `scripts/questions/ecarts-modeles-pool/0113c53d.json` et son lot dans
  `scripts/update-published-questions.ts` (simulation seulement), puis poser la question du champ `pool`.
- **En attente de David** : la forme du nouvel énoncé de `0113c53d` (question 1 ci-dessous).
- **Pièges** : `--publier` est lancé par David seul ; partir de la version **en base** du modèle, pas des anciens
  instantanés de `scripts/questions/` ; une case choix répond par des indices (« 0 », « 1 »), donc les `testSpecs`
  changent aussi.
- **Worktree** : `../ubumaths-wt-ecarts-modeles-pool`, branche `fix/ecarts-modeles-pool`.

## Constat (2026-12-27)

- `0113c53d` est le **seul** modèle de la base qui porte `pool` : 4 variations, 3 cases de texte chacune
  (sens avant, sens après, minimum ou maximum).
- Dans le code, `pool` est déclaré (`types.ts`, `template-schema.ts`) et recopié dans l'instance
  (`instance-generator.ts`) ; aucun composant ne le lit.
- Le chantier `objectifs-chapitre` a déjà remplacé `pool` par des blocs choix dans ses modèles neufs, et compte
  `0113c53d` dans « m'entraîner ».

## Questions à David

1. Forme du nouvel énoncé : deux choix (« décroissante puis croissante » / « croissante puis décroissante », puis
   minimum / maximum), ou trois choix, un par mot. Recommandé : deux. _Sans réponse._
2. Ensuite : retirer le champ `pool` du code, ou l'afficher. _Pas encore posée._
