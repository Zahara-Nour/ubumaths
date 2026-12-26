Quelle droite passe « au plus près » d'un nuage de points ? Legendre publie la méthode des moindres carrés en 1805. Gauss, qui l'applique à la position d'un astéroïde, en publie sa version en 1809.

On étudie les points $A_1(1\,;2)$, $A_2(2\,;5)$, $A_3(3\,;6)$ et $A_4(4\,;11)$. L'**écart** d'un point $(x_i\,;y_i)$ à la droite d'équation ~y=ax+b~ est le nombre $y_i-(ax_i+b)$, mesuré verticalement. On note $S(a\,;b)$ la somme des carrés des quatre écarts.

```nuage
titre: Les quatre points
nom x: x
nom y: y
x: 1 ; 2 ; 3 ; 4
y: 2 ; 5 ; 6 ; 11
origine: oui
description: Quatre points : (1 ; 2), (2 ; 5), (3 ; 6) et (4 ; 11).
```

1. Comparer deux droites.
   a. Soit $D_1$ la droite d'équation ~y=3x-1~. Par quels points passe-t-elle ? Calculer les quatre écarts, puis $S(3\,;-1)$.
   b. Soit $D_2$ la droite d'équation $y=2.8x-1$. Calculer les quatre écarts, puis $S(2.8\,;-1)$. Laquelle des deux droites a la plus petite somme de carrés ?
2. Pourquoi des carrés ?
   a. On essaie d'additionner les écarts eux-mêmes. Calculer cette somme pour $D_2$, puis pour la droite d'équation ~y=6~. Ce critère est-il bon ?
   b. On essaie d'additionner les distances, c'est-à-dire les écarts sans leur signe. Calculer cette somme pour $D_1$ et pour $D_2$. Que remarque-t-on ?
3. Trouver la hauteur. On fixe la pente ~a~ et on cherche le meilleur ~b~. On pose $u_i=y_i-ax_i$ : l'écart du point $A_i$ est donc $u_i-b$. On note ~m~ la moyenne de $u_1$, $u_2$, $u_3$ et $u_4$.
   a. Montrer que $m=6-2.5a$.
   b. La somme des carrés des écarts est :

      $$(u_1-b)^2+(u_2-b)^2+(u_3-b)^2+(u_4-b)^2$$

      La développer. Montrer que ce trinôme en ~b~ est minimal pour ~b=m~.

   c. En déduire que la meilleure droite de pente ~a~ passe par le point moyen $G(2.5\,;6)$.
4. Trouver la pente. On pose $X_i=x_i-2.5$ et $Y_i=y_i-6$. Pour une droite de pente ~a~ passant par ~G~, on admet que l'écart du point $A_i$ est $Y_i-aX_i$. On note $T(a)$ la somme des carrés de ces écarts.
   a. Calculer les $X_i$ et les $Y_i$. Montrer que $T(a)=5a^2-28a+42$.
   b. Déterminer la valeur de ~a~ qui rend $T(a)$ minimal, ce minimum, puis ~b~. Conclure.
5. Le cas général. On considère ~n~ points, d'abscisses non toutes égales et d'ordonnées non toutes égales. Comme ci-dessus, la meilleure droite passe par le point moyen. $X_i$ et $Y_i$ sont les différences entre les coordonnées d'un point et celles du point moyen. On pose :

   $$\begin{align*} P &= X_1^2+\ldots+X_n^2 \\ Q &= X_1\times Y_1+\ldots+X_n\times Y_n \\ R &= Y_1^2+\ldots+Y_n^2 \end{align*}$$

   a. Montrer que $T(a)=Pa^2-2Qa+R$. En déduire qu'il y a une seule droite des moindres carrés, de pente $\dfrac{Q}{P}$.
   b. On rappelle que $r=\dfrac{Q}{\sqrt{P\times R}}$. Montrer que le minimum de $T(a)$ est égal à $R(1-r^2)$.
   c. En déduire que $r^2\leqslant1$. Dans quel cas a-t-on ~r=1~ ou ~r=-1~ ?
6. Un programme.
   a. Compléter cette fonction : elle reçoit les listes `x` et `y` des coordonnées et renvoie ~a~ et ~b~.

      ```python
      def moindres_carres(x, y):
          n = len(x)
          mx = sum(x) / n
          my = sum(y) / n
          P = 0
          Q = 0
          for i in range(n):
              P = P + (x[i] - mx)**2
              Q = Q + .........
          a = .........
          b = .........
          return a, b
      ```

   b. Tester la fonction sur les quatre points. Une erreur de saisie remplace $A_4$ par le point $(4\,;31)$ : que devient la droite ? Commenter.
