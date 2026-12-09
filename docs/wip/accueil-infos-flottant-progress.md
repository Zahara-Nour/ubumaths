# Accueil : bouton « Infos et confidentialité » flottant

## Reprendre ici

_Mis à jour le 2026-12-09, après #3800._

- **État** : #3800 mergée (icône « ? » flottante sur l'accueil, plus de pied de page) ; pas en prod avant le prochain `deploy:prod` · **Prochaine action** : tri et groupes de la barre latérale, en discussion avec David (Upsilon, Chiffrement, Zygomatics à trancher) · **En attente de David** : ces trois choix, puis la ligne sous la topbar et le bouton Connexion rouge · **Pièges en cours** : aucun · **Worktree / branche** : aucun (retiré au merge)

## Historique

- 2026-12-09 — David veut alléger l'accueil sur ordinateur. Décision : le bouton « Infos et
  confidentialité » devient une icône « ? » flottante (pas dans la topbar : il reste sur l'accueil
  seulement). Le footer disparaît. Sur iPhone SE, la dépêche du Shtam touchait l'icône : marge
  `mx-11` de chaque côté. Vu par `pnpm voir` (ordi, iPhone, iPhone SE).
- Remarque : la barre latérale qui ne défilait pas sur une fenêtre basse est déjà corrigée (V228).
