# Chantier classiques-1spe-probabilites — grands classiques des probabilités (1re spé)

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : PR #4587 mergée ; rien n'est encore écrit en prod.
- **Prochaine action** : après l'écriture par David, contrôle en base (9 exercices, sections, brouillon), PDF par
  `scripts/fiches/regen-depuis-base.ts`, puis clôture du lot (`classiques-lots.md`, journal archivé).
- **En attente de David** : `! pnpm classiques:creer data/fiches/classiques-1spe-probabilites --publier`, depuis le dépôt
  principal.
- **À regarder sur le PDF final** : pied de la dernière page du corrigé français « Grands classiques » (« 1 / 13 » au lieu
  de « 14 / 14 » dans la compilation de vérification ; l'anglais est juste).
- **Pièges** : ni coefficient binomial ni loi binomiale dans « Grands classiques » ; Monty Hall, les deux enfants, les
  anniversaires et le collectionneur sont réservés à d'autres niveaux.
- **Worktree** : retiré ; la suite se fait depuis le dépôt principal.

## Relevé en base (prod, 2026-12-25)

- Aucun des neuf sujets n'existe (recherche dans les énoncés). À marquer : « Monte-Carlo : aire sous la parabole et π »
  `521d5f07`, « Une marche aléatoire » `eb567e6b`.
- Notions des fiches : « Probabilités conditionnelles » et « Variables aléatoires », les deux du chapitre.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (6 exercices, 6 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (3 exercices, 2 variantes autonomes), pages relues
- [x] Simulation, essai local
- [x] PR mergée (#4587)
- [ ] `--publier` par David, contrôle en base et PDF
