# Chantier `nuit-dependances`

## Reprendre ici

- **État** (2026-12-26) : #4660 mergée (relance de nuit, bilan, fausse majeure). Mergées aussi : #3534 `chalk`, #4376 failles, #4466 `es-toolkit`, #3531 `@eslint/compat`, #3533 `dotenv`.
- **Prochaine action** : lire le bilan de la nuit du 27 (`pnpm nuit`, bloc « Mises à jour »), pas avant le 27 au matin : celui du 26 a tourné avant #4660 et n'a pas ce bloc ; s'il est bon, archiver ce journal.
- **Hors de ce chantier** : #4670 a repris 25 paquets de #4201, que Dependabot a fermée ensuite (2026-12-26, 14 h 40). Restent `prettier` et `prettier-plugin-svelte`, sans PR ouverte ; si Dependabot en rouvre une, elle sera rouge au lint jusqu'au reformatage (`futurs-chantiers.md`), et la relève de nuit la nommera.
- **En attente de David** : rien.
- **Pièges** : `@dependabot rebase` se perd si plusieurs partent à la même seconde ; la PR des failles n'est pas à Dependabot, elle n'est que nommée au bilan ; intégration rouge sur « port 54322 déjà pris » = panne de GitHub, relancer le contrôle.
- **Worktree** : retiré.

## But

David, 2026-12-26 : des PR de dépendances restaient ouvertes sans que rien ne le dise. Trois corrections validées :

1. fausse alerte de montée majeure (`semver` 5 → 7, #4376), qui privait la PR des failles de l'auto-merge et bloquait les lundis suivants ;
2. chaque nuit, relance des PR de Dependabot rouges, en conflit, ou vertes sur une CI de plus de 7 jours ;
3. bilan : PR de mise à jour ouvertes depuis plus de 7 jours.

Les montées majeures restent à relire par David.
