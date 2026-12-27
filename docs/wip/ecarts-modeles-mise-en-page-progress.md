# Chantier `ecarts-modeles-mise-en-page` — étiquette qui dépasse (V428)

## Reprendre ici

_Mis à jour le 2026-12-27, PR ouverte._

- **État** : V428 corrigé et vérifié à l'écran (390, 700, 1000, 1440 px) ; accord de David reçu.
- **Prochaine action** : merger la PR, barrer V428 au registre, clore le lot, archiver ce journal.
- **En attente de David** : rien.
- **Pièges** : aucun.
- **Worktree / branche** : `ubumaths-wt-ecarts-modeles-mise-en-page` / `fix/ecarts-modeles-mise-en-page`

## Journal

### 2026-12-27

- Mesuré à 700, 1000 et 1440 px : la fenêtre fait 512 px, pas les 768 px demandés. Le `max-w-3xl` de la page est battu par le `sm:max-w-lg` de `dialog-content.svelte`. L'étiquette dépasse de la carte sur « Minimaliste » (9 px) et « Scientifique » (8 px), et touche le nom sur 9 cartes sur 13. À 390 px, rien ne dépasse.
- Correctif simulé : aucune étiquette ne dépasse ni ne touche le nom à 390, 700, 1000 et 1440 px.
- David d'accord pour les deux réglages. Codé et remesuré : 25 px de marge à droite au moins et 16 px entre nom et étiquette, sinon l'étiquette passe dessous. Au téléphone, la fenêtre garde désormais une marge de 16 px de chaque côté (elle touchait les bords).
