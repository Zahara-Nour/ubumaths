# Chantier `nuit-dependances`

## Reprendre ici

- **État** : code, tests et doc faits sur la branche ; revue faite (rien de bloquant, trois constats corrigés) ; PR #4660 ouverte, merge lancé.
- **Prochaine action** : après le merge, lire le bilan de la nuit suivante (`pnpm nuit`, bloc « Mises à jour »).
- **En attente de David** : rien.
- **Pièges** : `@dependabot rebase` peut mettre plusieurs minutes à agir, et se perd si plusieurs partent à la même seconde ; la PR des failles n'est pas à Dependabot, elle n'est que nommée au bilan.
- **Worktree** : `ubumaths-wt-nuit-dependances` / `fix/nuit-dependances`.

## But

David, 2026-12-26 : des PR de dépendances restaient ouvertes sans que rien ne le dise. Trois corrections validées :

1. fausse alerte de montée majeure (`semver` 5 → 7, #4376), qui privait la PR des failles de l'auto-merge et bloquait les lundis suivants ;
2. chaque nuit, relance des PR de Dependabot rouges, en conflit, ou vertes sur une CI de plus de 7 jours ;
3. bilan : PR de mise à jour ouvertes depuis plus de 7 jours.

Les montées majeures restent à relire par David.
