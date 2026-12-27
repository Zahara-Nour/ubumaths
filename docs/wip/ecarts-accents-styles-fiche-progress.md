# Chantier `ecarts-accents-styles-fiche` — accents des styles de fiche (V424)

## Reprendre ici

_Mis à jour le 2026-12-27, avant la PR._

- **État** : V424 corrigé sur la branche (code + migration de données), PR à ouvrir.
- **Prochaine action** : PR, CI, merge, `pnpm db:migrate`, puis clore le lot.
- **En attente de David** : rien.
- **Pièges** : code et base doivent dire le même texte (`tests/integration/styles-de-fiche.test.ts`).
- **Worktree** : `../ubumaths-wt-ecarts-accents-styles-fiche`, branche `fix/ecarts-accents-styles-fiche`.

## Journal

### 2026-12-27

- Vérifié : les cinq descriptions sont sans accents dans `default-templates.ts` et dans `worksheet_styles` en prod.
- Les gabarits de Chiphre dans `worksheet_templates` portent les mêmes textes ; la page des modèles ne liste que les gabarits du prof et prend ceux de Chiphre dans le code : laissés tels quels, comme le seed.
