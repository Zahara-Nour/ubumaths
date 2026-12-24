# Chantier classiques-1spe-second-degre — grands classiques du second degré, 1re spé

## Reprendre ici

_Mis à jour le 2026-12-24._

- **État** : plan fixé et vérifié par le calcul (7 classiques, 3 « Pour aller plus loin ») ; rédaction en cours.
- **Prochaine action** : relire les deux fiches rédigées (`pnpm fiche:verifier`), puis simulation `pnpm classiques:creer`.
- **En attente de David** : rien.
- **Pièges** : `\varphi` et `\phantom` cassent le PDF (V374, V373). Le venv de `scripts/fiches/` est propre au worktree.
- **Worktree** : `../ubumaths-wt-classiques-1spe-second-degre`, branche `feat/classiques-1spe-second-degre`.

## Décisions

- Contenu : [liste de 1re spé](classiques-liste-1spe.md), en entier, sans ajout. Sources et plan :
  `data/fiches/classiques-1spe-second-degre/`.
- « La formule de Cardan » et « Coefficients et racines au degré 3 » restent dans « Au-delà du programme » (liste validée), mais
  portent leur point de maths expertes (TEXP-255, TEXP-254, approfondissements) et non la case « Hors programme » : un
  exercice qui a un point au programme n'est pas hors programme (règle du 2026-12-24). À confirmer par David à la relecture.
