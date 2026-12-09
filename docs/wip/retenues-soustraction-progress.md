# Retenues de la soustraction par compensation

## Reprendre ici

_Mis à jour le 2026-12-09, PR en cours._

- **État** : correctif écrit, testé, PR ouverte · **Prochaine action** : merge à la CI verte, puis archiver ce journal · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-retenues-soustraction` / `fix/retenues-soustraction`

## Historique

- 2026-12-09 — David : « dans les modèles de soustraction posée, les retenues ne sont pas au bon endroit ; elles sont à la même place que pour les additions ». Cause : en compensation à remplir, la case du petit 1 du haut était dessinée dans la rangée au-dessus de l'opération (celle des retenues de l'addition), lecture trop littérale de la décision (c) « une case par colonne, en haut ». Correctif : case dans le carreau du chiffre du haut, en haut à gauche, à cheval sur le trait (là où le 1 s'écrit au cahier et où la version résolue le montre) ; rangée du dessus non dessinée en compensation. PDF non touché (pas de cases). Test rouge sans le correctif, vert avec ; rendu vu par capture (Chromium).
