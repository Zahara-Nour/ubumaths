On cherche le point où la pente de la tangente est la plus petite, puis on regarde la courbe à partir de ce point : la symétrie apparaît dans les calculs.

1. ~f'(x)=3x^2-6x=3x(x-2)~. C'est une expression du second degré, de racines ~0~ et ~2~, avec ~3>0~ : elle est négative entre les racines et positive à l'extérieur. De plus ~f(0)=1~ et ~f(2)=-3~.

   ```variation
   variable: x
   domain: -inf, 0, 2, +inf

   sign: f'(x)
     -inf,0: +
     0: z
     0,2: -
     2: z
     2,+inf: +

   variation: f(x)
     0: 1, top
     2: -3, bottom
   ```

   ~f~ admet un **maximum local ~1~ en ~0~** et un **minimum local ~-3~ en ~2~**.

2. La pente de la tangente au point d'abscisse ~x~ est ~f'(x)=3x^2-6x~. C'est une expression du second degré avec ~3>0~ : elle est minimale en $-\dfrac{-6}{2\times3}=1$. Comme ~f(1)=-1~, on a **$\Omega(1\,;-1)$**.

   Pour tout réel ~h~ :

   $$\begin{align*} f(1+h) &= (1+h)^3-3(1+h)^2+1 \\ &= 1+3h+3h^2+h^3 \\ &\ \ \ -3-6h-3h^2+1 \\ &= h^3-3h-1 \end{align*}$$

   En remplaçant ~h~ par ~-h~, ~f(1-h)=-h^3+3h-1~. Donc ~f(1+h)+f(1-h)=-2~.

   Soit ~M~ et ~N~ les points de la courbe d'abscisses ~1+h~ et ~1-h~. Le milieu de $[MN]$ a pour abscisse ~1~ et pour ordonnée $\dfrac{-2}{2}=-1$ : c'est $\Omega$. Le symétrique de ~M~ par rapport à $\Omega$ est donc ~N~, qui est sur la courbe. Tout point de la courbe a une abscisse de la forme ~1+h~ : **$\Omega$ est un centre de symétrie de la courbe**.

3. ~f'(1)=-3~, donc la tangente en $\Omega$ a pour équation ~y=-3(x-1)-1~, soit **~y=-3x+2~**. On développe :

   $$\begin{align*} (x-1)^3 &= (x-1)(x^2-2x+1) \\ &= x^3-3x^2+3x-1 \end{align*}$$

   Or ~f(x)-(-3x+2)=x^3-3x^2+3x-1~. La différence est donc égale à ~(x-1)^3~, qui a le même signe que ~x-1~. La courbe est **au-dessous de sa tangente sur $]-\infty\,;1[$ et au-dessus sur $]1\,;+\infty[$** : elle traverse sa tangente en $\Omega$.

4. On développe ~u(x_0+h)~ en rangeant les termes selon les puissances de ~h~ :

   $$\begin{align*} u(x_0+h) &= a(x_0^3+3x_0^2h+3x_0h^2+h^3) \\ &\ \ \ +b(x_0^2+2x_0h+h^2) \\ &\ \ \ +c(x_0+h)+d \\ &= ah^3+(3ax_0+b)h^2 \\ &\ \ \ +(3ax_0^2+2bx_0+c)h \\ &\ \ \ +ax_0^3+bx_0^2+cx_0+d \end{align*}$$

   Comme $x_0=-\dfrac{b}{3a}$, on a $3ax_0+b=0$ : le terme en ~h^2~ disparaît. De plus ~u'(x)=3ax^2+2bx+c~, donc le coefficient de ~h~ est ~u'(x_0)~. Ainsi ~u(x_0+h)=ah^3+u'(x_0)h+u(x_0)~.

   En remplaçant ~h~ par ~-h~ et en additionnant, ~u(x_0+h)+u(x_0-h)=2u(x_0)~. Le point de coordonnées $(x_0\,;u(x_0))$ est donc le milieu des points de la courbe d'abscisses ~x_0+h~ et ~x_0-h~, pour tout réel ~h~. **La courbe de toute fonction du troisième degré a un centre de symétrie : son point d'abscisse $-\dfrac{b}{3a}$.**
