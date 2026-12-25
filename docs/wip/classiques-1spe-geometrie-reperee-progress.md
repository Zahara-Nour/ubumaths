# Chantier classiques-1spe-geometrie-reperee — grands classiques de la géométrie repérée (1re spé)

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : deux fiches rédigées, pages relues dans les deux langues ; simulation sur la prod et essai local réussis.
- **Prochaine action** : une fois la PR mergée, `--publier` (David), puis contrôle en base et PDF par
  `scripts/fiches/regen-depuis-base.ts`.
- **En attente de David** : après le merge, `! pnpm classiques:creer data/fiches/classiques-1spe-geometrie-reperee --publier`
  depuis le dépôt principal à jour.
- **Défaut de rendu relevé** : flèche des vecteurs trop courte dans les corrigés PDF (V383).
- **Pièges** : ne pas toucher à la droite d'Euler, au centre de gravité ni à la puissance d'un point (lot produit
  scalaire) ; P03 redéfinit la puissance dans son énoncé.
- **Worktree** : `../ubumaths-wt-classiques-1spe-geometrie-reperee`, branche `feat/classiques-1spe-geometrie-reperee`.

## Relevé en base (prod, 2026-12-25)

- Aucun des huit titres ni sujets n'existe. À marquer : « À égale distance d'un point et d'une droite » `7a85b5de`, « Le
  symétrique d'un point et le plus court chemin » `c49ed26f`.
- Notion unique des fiches : « Géométrie repérée ».

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (5 exercices, 5 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (3 exercices, 2 variantes autonomes), pages relues
- [x] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF
