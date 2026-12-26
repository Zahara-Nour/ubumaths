Quelle droite passe « au plus près » d'un nuage de points ? Legendre publie la méthode des moindres carrés en 1805. Gauss, qui l'applique à la position d'un astéroïde, en publie sa version en 1809.

On étudie les points $A_1(1\,;2)$, $A_2(2\,;5)$, $A_3(3\,;6)$ et $A_4(4\,;11)$. L'**écart** d'un point $(x_i\,;y_i)$ à la droite d'équation ~y=ax+b~ est le nombre $y_i-(ax_i+b)$, mesuré verticalement.

```nuage
titre: Les quatre points
nom x: x
nom y: y
x: 1 ; 2 ; 3 ; 4
y: 2 ; 5 ; 6 ; 11
origine: oui
description: Quatre points : (1 ; 2), (2 ; 5), (3 ; 6) et (4 ; 11).
```

1. On compare la droite $D_1$ d'équation ~y=3x-1~ et la droite $D_2$ d'équation $y=2.8x-1$.
   a. Laquelle a la plus petite somme des carrés des écarts ?
   b. Que se passe-t-il si l'on additionne les écarts eux-mêmes ? On pourra essayer aussi la droite d'équation ~y=6~. Et si l'on additionne les distances, c'est-à-dire les écarts sans leur signe ?
2. On considère maintenant ~n~ points $(x_1\,;y_1)$, …, $(x_n\,;y_n)$, d'abscisses non toutes égales et d'ordonnées non toutes égales. Leur point moyen est $G(\overline{x}\,;\overline{y})$. On fixe la pente ~a~ et on pose $u_i=y_i-ax_i$. Montrer que la somme $(u_1-b)^2+\ldots+(u_n-b)^2$ est minimale quand ~b~ est la moyenne des nombres $u_i$. En déduire que la meilleure droite de pente ~a~ passe par ~G~.
3. On pose $X_i=x_i-\overline{x}$ et $Y_i=y_i-\overline{y}$, puis :

   $$\begin{align*} P &= X_1^2+\ldots+X_n^2 \\ Q &= X_1\times Y_1+\ldots+X_n\times Y_n \\ R &= Y_1^2+\ldots+Y_n^2 \end{align*}$$

   a. Pour une droite de pente ~a~ passant par ~G~, exprimer la somme $T(a)$ des carrés des écarts en fonction de ~a~, ~P~, ~Q~ et ~R~. En déduire qu'il y a une seule droite des moindres carrés, et donner sa pente.
   b. Déterminer cette droite pour les quatre points $A_1$, $A_2$, $A_3$ et $A_4$.
4. On rappelle que $r=\dfrac{Q}{\sqrt{P\times R}}$. Exprimer le minimum de $T(a)$ en fonction de ~R~ et de ~r~. En déduire que $r^2\leqslant1$, et préciser dans quel cas ~r=1~ ou ~r=-1~.
5. Une erreur de saisie remplace $A_4$ par le point $(4\,;31)$. Que devient la droite des moindres carrés ? Quel défaut de la méthode voit-on ?
