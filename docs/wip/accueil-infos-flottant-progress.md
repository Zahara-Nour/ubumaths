# Accueil : bouton « Infos et confidentialité » flottant

## Reprendre ici

_Mis à jour le 2026-12-09, à l'ouverture de la PR._

- **État** : PR ouverte (icône « ? » flottante en bas à droite de l'accueil, plus de `<footer>`) · **Prochaine action** : merge à la CI verte · **En attente de David** : les autres retouches de l'accueil sur ordinateur (cadre sous la topbar, bouton Connexion rouge, barre latérale), proposées mais pas tranchées · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-accueil-infos-flottant` / `feat/accueil-infos-flottant`

## Historique

- 2026-12-09 — David veut alléger l'accueil sur ordinateur. Décision : le bouton « Infos et
  confidentialité » devient une icône « ? » flottante (pas dans la topbar : il reste sur l'accueil
  seulement). Le footer disparaît. Sur iPhone SE, la dépêche du Shtam touchait l'icône : marge
  `mx-11` de chaque côté. Vu par `pnpm voir` (ordi, iPhone, iPhone SE).
- Remarque : la barre latérale qui ne défilait pas sur une fenêtre basse est déjà corrigée (V228).
