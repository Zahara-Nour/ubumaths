Un ruban est gradué de ~0~ à ~1~ et posé à plat. On froisse un ruban identique sans le déchirer, puis on le pose sur le premier, sans dépasser. Un point du ruban froissé est-il exactement au-dessus de sa propre graduation ?

Pour tout ~x~ de $[0\,;1]$, on note ~f(x)~ la graduation du ruban plat qui se trouve sous le point ~x~ du ruban froissé. Le ruban n'est pas déchiré et ne dépasse pas : on suppose donc que ~f~ est **continue sur $[0\,;1]$** et **à valeurs dans $[0\,;1]$**. On appelle **point fixe** de ~f~ un réel ~c~ tel que ~f(c)=c~.

1. Un point fixe existe toujours. Pour tout ~x~ de $[0\,;1]$, on pose ~g(x)=f(x)-x~.
   a. Que signifie l'égalité ~f(c)=c~ pour le ruban froissé ? Que vaut alors ~g(c)~ ?
   b. Déterminer le signe de ~g(0)~ et celui de ~g(1)~.
   c. Démontrer que ~f~ a au moins un point fixe.
   d. Interpréter ce résultat avec la courbe de ~f~ et la droite d'équation ~y=x~.
2. Le rôle des hypothèses. Pour chacune des fonctions suivantes, montrer qu'il n'y a pas de point fixe et dire quelle hypothèse manque.
   a. ~f~ est définie sur $[0\,;1]$ par $f(x)=x+\dfrac{1}{2}$ si $0\leqslant x<\dfrac{1}{2}$, et par $f(x)=x-\dfrac{1}{2}$ si $\dfrac{1}{2}\leqslant x\leqslant1$. Vérifier d'abord que ses valeurs sont dans $[0\,;1]$.
   b. ~f~ est définie sur $]0\,;1[$ par ~f(x)=x^2~.
   c. ~f~ est définie sur $\mathbb{R}$ par ~f(x)=x+1~.
3. Un cas où le point fixe est unique. Soit ~f~ une fonction continue sur $[0\,;1]$, à valeurs dans $[0\,;1]$ et décroissante. Montrer que la fonction ~g~ de la question 1) est strictement décroissante, puis que ~f~ a un unique point fixe.
4. Le cosinus. On rappelle que la fonction cosinus est continue sur $\mathbb{R}$ (admis).
   a. À l'aide du cercle trigonométrique, justifier que, sur $[0\,;1]$, la fonction cosinus est décroissante et à valeurs dans $[0\,;1]$. On rappelle que $1<\dfrac{\pi}{2}$.
   b. En déduire que l'équation $\cos(x)=x$ a une unique solution ~c~ dans $[0\,;1]$. Encadrer ~c~ par deux décimaux d'écart ~0.01~.
5. La touche cos. On met une calculatrice en radians, on part de ~0~ et on appuie plusieurs fois sur la touche cos. On obtient la suite ~(u_n)~ définie par $u_0=0$ et, pour tout entier naturel ~n~, $u_{n+1}=\cos(u_n)$.
   a. Donner des valeurs approchées de ~u_1~, ~u_2~, ~u_3~, ~u_4~ et ~u_5~ à $10^{-4}$ près.
   b. Démontrer par récurrence que, pour tout entier naturel ~n~, $0\leqslant u_n\leqslant1$.
   c. On suppose que la suite ~(u_n)~ converge. Démontrer que sa limite est le réel ~c~ de la question 4) b).
   d. On donne $c\approx0.7390851332$. Écrire un programme Python qui affiche le premier entier ~n~ tel que $|u_n-c|\leqslant10^{-6}$. A-t-on démontré que la suite converge ?
6. Une autre hypothèse. Soit ~f~ une fonction continue sur $[0\,;1]$, à valeurs dans $\mathbb{R}$. On ne suppose plus que ses valeurs restent dans $[0\,;1]$, mais on suppose qu'elle prend la valeur ~0~ et la valeur ~1~. Démontrer que ~f~ a encore au moins un point fixe.
