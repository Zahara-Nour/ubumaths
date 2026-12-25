Au poker, un carré bat un full, qui bat une couleur. D'où vient cet ordre ? On va le retrouver en comptant les mains.

Un jeu de ~52~ cartes contient ~13~ **hauteurs** (2, 3, 4, 5, 6, 7, 8, 9, 10, valet, dame, roi, as), chacune dans ~4~ **couleurs** (pique, cœur, carreau, trèfle). Une **main** est formée de ~5~ cartes, sans tenir compte de l'ordre. On suppose que toutes les mains sont équiprobables. Chaque main reçoit un nom, et un seul :

| Nom de la main | Contenu |
| --- | --- |
| quinte flush | ~5~ cartes de la même couleur, dont les hauteurs se suivent |
| carré | ~4~ cartes de même hauteur et une autre carte |
| full | ~3~ cartes d'une hauteur et ~2~ cartes d'une autre hauteur |
| couleur | ~5~ cartes de la même couleur, sans quinte flush |
| quinte | ~5~ cartes dont les hauteurs se suivent, sans quinte flush |
| brelan | ~3~ cartes de même hauteur, les ~2~ autres de deux autres hauteurs différentes |
| double paire | ~2~ cartes d'une hauteur, ~2~ d'une autre hauteur, ~1~ d'une troisième hauteur |
| paire | ~2~ cartes de même hauteur, les ~3~ autres de trois autres hauteurs différentes |
| rien | tout le reste |

Dans les suites de hauteurs, l'as se place avant le 2 ou après le roi : la plus petite suite est as-2-3-4-5, la plus grande est 10-valet-dame-roi-as.

1. Premières mains.
   a. Une main est-elle un ~5~-uplet, une permutation ou une combinaison ? Montrer qu'il y a $2\,598\,960$ mains.
   b. Combien y a-t-il de carrés ? Calculer la probabilité d'avoir un carré et l'écrire sous la forme « ~1~ chance sur … ».
2. Trois cartes de même hauteur.
   a. Pour former un full, on choisit la hauteur des ~3~ cartes, puis ces cartes, puis la hauteur des ~2~ autres, puis ces cartes. Combien y a-t-il de fulls ?
   b. Combien y a-t-il de brelans ?
3. Une erreur à trouver. Pour compter les doubles paires, un élève écrit : « ~13~ hauteurs et ~6~ choix de cartes pour la première paire, ~12~ hauteurs et ~6~ choix de cartes pour la seconde paire, puis ~44~ choix pour la dernière carte. Il y a donc $13\times6\times12\times6\times44=247\,104$ doubles paires. »
   a. Combien de fois compte-t-il la main formée de deux rois, deux 7 et un as ? Quelle est son erreur ?
   b. Donner le nombre exact de doubles paires.
   c. À la question 2) a), le même genre de calcul est juste. Pourquoi ?
4. Suites et couleurs.
   a. Combien y a-t-il de quintes flush ?
   b. En déduire le nombre de couleurs, puis le nombre de quintes.
5. Le bilan.
   a. Combien y a-t-il de paires ?
   b. Pour ne « rien » avoir, il faut ~5~ hauteurs différentes qui ne se suivent pas, et des cartes qui ne sont pas toutes de la même couleur. Montrer qu'il y a $1\,302\,540$ mains de ce type, puis vérifier le total de toutes les mains.
   c. Dresser le tableau des neuf probabilités. Que remarque-t-on sur l'ordre des mains ?
6. On joue maintenant avec ~32~ cartes : on ne garde que les ~8~ hauteurs du 7 à l'as. La plus petite suite est 7-8-9-10-valet.
   a. Calculer le nombre de mains, puis les nombres de quintes flush, de carrés, de fulls et de couleurs.
   b. Faudrait-il changer l'ordre des mains ?
