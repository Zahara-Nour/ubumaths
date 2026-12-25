# Chantier classiques-1spe-second-degre — grands classiques du second degré, 1re spé

## Reprendre ici

_Mis à jour le 2026-12-24._

- **État** : les deux fiches sont écrites, relues page par page (FR, EN) et vérifiées ; simulation sur la prod et essai local
  réussis (10 exercices). PR #4570 mergée le 2026-12-24 ; rien d'écrit en prod.
- **Prochaine action** : après l'écriture en prod, contrôler la base, refaire les PDF (`regen-depuis-base.ts`), passer le
  lot à « fait » et archiver ce journal.
- **En attente de David** : `! pnpm classiques:creer data/fiches/classiques-1spe-second-degre --publier`, depuis le dépôt
  principal (déjà à jour).
- **Pièges** : `\varphi` et `\phantom` cassent le PDF (V374, V373). Le venv de `scripts/fiches/` est propre au worktree.
- **Worktree** : aucun (retiré au merge) ; la suite se fait depuis `main`.

## Décisions

- Contenu : [liste de 1re spé](classiques-liste-1spe.md), en entier, sans ajout. Sources et plan :
  `data/fiches/classiques-1spe-second-degre/`.
- « La formule de Cardan » et « Coefficients et racines au degré 3 » restent dans « Au-delà du programme » (liste validée), mais
  portent leur point de maths expertes (TEXP-255, TEXP-254, approfondissements) et non la case « Hors programme » : un
  exercice qui a un point au programme n'est pas hors programme (règle du 2026-12-24). À confirmer par David à la relecture.
