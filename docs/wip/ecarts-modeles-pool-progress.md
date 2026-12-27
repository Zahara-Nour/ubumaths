# Chantier `ecarts-modeles-pool` — mots à placer jamais montrés (V430)

## Reprendre ici

_Mis à jour le 2026-12-27._

- **État** : retouche de `0113c53d` écrite (lot `ecarts-modeles-pool` de `update-published-questions.ts`), simulation
  verte (36 cas de test, 400 tirages), vue à l'écran sur petit iPhone. Pas encore de PR.
- **Prochaine action** : après la réponse sur `pool`, le faire dans la même branche, puis revue, PR, merge ; ensuite David
  lance la commande de publication.
- **En attente de David** : question 2 ci-dessous (champ `pool` du code).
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

1. Forme du nouvel énoncé. **Tranché le 2026-12-27** : deux choix, avec les intervalles. « f admet un extremum en
   α = ? », puis « décroissante sur ]−∞ ; α], puis croissante sur [α ; +∞[ » ou l'inverse, puis minimum / maximum, puis
   la valeur. Un message d'aide sur chaque choix faux ; corrigé et cases nombres inchangés.
2. Retirer le champ `pool` du code, ou l'afficher. Recommandé : le retirer. _Sans réponse._
