Un ruban est gradué de ~0~ à ~1~ et posé à plat. On froisse un ruban identique sans le déchirer, puis on le pose sur le premier, sans dépasser. Un point du ruban froissé est-il exactement au-dessus de sa propre graduation ?

Pour tout ~x~ de $[0\,;1]$, on note ~f(x)~ la graduation du ruban plat qui se trouve sous le point ~x~ du ruban froissé. Le ruban n'est pas déchiré et ne dépasse pas : on suppose donc que ~f~ est **continue sur $[0\,;1]$** et **à valeurs dans $[0\,;1]$**. On appelle **point fixe** de ~f~ un réel ~c~ tel que ~f(c)=c~.

1. Démontrer que ~f~ a au moins un point fixe. Interpréter ce résultat avec la courbe de ~f~ et la droite d'équation ~y=x~.
2. Montrer par des exemples que le résultat peut être faux si ~f~ n'est pas continue, puis si on remplace partout $[0\,;1]$ par $]0\,;1[$, puis si on remplace partout $[0\,;1]$ par $\mathbb{R}$.
3. Le cosinus. On rappelle que la fonction cosinus est continue sur $\mathbb{R}$ (admis).
   a. Démontrer que l'équation $\cos(x)=x$ a une unique solution ~c~ dans $[0\,;1]$, et l'encadrer par deux décimaux d'écart ~0.01~.
   b. On met une calculatrice en radians, on part de ~0~ et on appuie plusieurs fois sur la touche cos. On obtient la suite ~(u_n)~ définie par $u_0=0$ et, pour tout entier naturel ~n~, $u_{n+1}=\cos(u_n)$. Démontrer que, si cette suite converge, sa limite est ~c~.
   c. On donne $c\approx0.7390851332$. Écrire un programme Python qui affiche le premier entier ~n~ tel que $|u_n-c|\leqslant10^{-6}$. A-t-on démontré que la suite converge ?
4. Soit ~f~ une fonction continue sur $[0\,;1]$, à valeurs dans $\mathbb{R}$. On ne suppose plus que ses valeurs restent dans $[0\,;1]$, mais on suppose qu'elle prend la valeur ~0~ et la valeur ~1~. Démontrer que ~f~ a encore au moins un point fixe.
