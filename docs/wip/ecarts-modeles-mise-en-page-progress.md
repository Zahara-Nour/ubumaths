# Chantier `ecarts-modeles-mise-en-page` — étiquette qui dépasse (V428)

## Reprendre ici

_Mis à jour le 2026-12-27, phase 0._

- **État** : V428 reproduit et cause mesurée ; correctif simulé dans le navigateur, rien de codé.
- **Prochaine action** : après l'accord de David, dans `contenu/worksheets/templates/+page.svelte` : `sm:max-w-3xl` sur la fenêtre, `flex-wrap gap-2` sur la ligne nom + étiquette ; revoir à l'écran, PR.
- **En attente de David** : accord sur la fenêtre plus large (512 → 768 px).
- **Pièges** : aucun.
- **Worktree / branche** : `ubumaths-wt-ecarts-modeles-mise-en-page` / `fix/ecarts-modeles-mise-en-page`

## Journal

### 2026-12-27

- Mesuré à 700, 1000 et 1440 px : la fenêtre fait 512 px, pas les 768 px demandés. Le `max-w-3xl` de la page est battu par le `sm:max-w-lg` de `dialog-content.svelte`. L'étiquette dépasse de la carte sur « Minimaliste » (9 px) et « Scientifique » (8 px), et touche le nom sur 9 cartes sur 13. À 390 px, rien ne dépasse.
- Correctif simulé : aucune étiquette ne dépasse ni ne touche le nom à 390, 700, 1000 et 1440 px.
