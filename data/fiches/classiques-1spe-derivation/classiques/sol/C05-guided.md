On cherche le point où la pente de la tangente est la plus petite, puis on regarde la courbe à partir de ce point : la symétrie apparaît dans les calculs.

1.
   a. ~f'(x)=3x^2-6x=3x(x-2)~. C'est une expression du second degré, de racines ~0~ et ~2~, dont le coefficient de ~x^2~ est ~3>0~ : elle est négative entre les racines et positive à l'extérieur.
   b. ~f(0)=1~ et ~f(2)=8-12+1=-3~.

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

2.
   a. ~f'(x)=3x^2-6x~ est une expression du second degré avec ~3>0~ : elle est minimale en $-\dfrac{-6}{2\times3}=1$. **La pente est la plus petite pour ~x=1~**, et elle vaut ~f'(1)=-3~.
   b. ~f(1)=1-3+1=-1~, donc **$\Omega(1\,;-1)$**. La tangente a pour équation ~y=-3(x-1)-1~, soit **~y=-3x+2~**.

3.
   a. On sait que ~(1+h)^3=1+3h+3h^2+h^3~, donc :

      $$\begin{align*} f(1+h) &= (1+h)^3-3(1+h)^2+1 \\ &= 1+3h+3h^2+h^3 \\ &\ \ \ -3-6h-3h^2+1 \\ &= h^3-3h-1 \end{align*}$$

   b. On remplace ~h~ par ~-h~ : ~f(1-h)=-h^3+3h-1~. En additionnant, ~h^3~ et ~-3h~ se simplifient avec leurs opposés : **~f(1+h)+f(1-h)=-2~**.
   c. Le milieu de $[MN]$ a pour abscisse $\dfrac{(1+h)+(1-h)}{2}=1$ et pour ordonnée $\dfrac{f(1+h)+f(1-h)}{2}=\dfrac{-2}{2}=-1$ : c'est $\Omega$. Le symétrique de ~M~ par rapport à $\Omega$ est donc ~N~, qui est sur la courbe. Tout point de la courbe a une abscisse de la forme ~1+h~, donc ceci est vrai pour chacun de ses points : **$\Omega$ est un centre de symétrie de la courbe**.
   d. ~g(h)=h^3-3h-1-(-1)=h^3-3h~. La fonction ~g~ est définie sur $\mathbb{R}$ et, pour tout réel ~h~, ~g(-h)=-h^3+3h=-g(h)~ : **~g~ est impaire**. Sa courbe est donc symétrique par rapport à l'origine. Or le nombre ~g(h)~ mesure la différence d'ordonnée entre ~M~ et $\Omega$, et ~h~ leur différence d'abscisse : la courbe de ~g~ est celle de ~f~ vue depuis $\Omega$. On retrouve la symétrie de la question 3) c).

4.
   a. On calcule séparément les deux membres :

      $$\begin{align*} f(x)-(-3x+2) &= x^3-3x^2+1+3x-2 \\ &= x^3-3x^2+3x-1 \end{align*}$$

      $$\begin{align*} (x-1)^3 &= (x-1)(x^2-2x+1) \\ &= x^3-3x^2+3x-1 \end{align*}$$

      Ils sont égaux.

   b. ~(x-1)^3~ a le même signe que ~x-1~. Donc la courbe est **au-dessous de sa tangente sur $]-\infty\,;1[$ et au-dessus sur $]1\,;+\infty[$**. D'habitude, près du point de contact, une courbe reste d'un même côté de sa tangente ; ici, **elle la traverse** en $\Omega$.

5.
   a. ~u'(x)=3ax^2+2bx+c~. C'est une expression du second degré, car ~a~ n'est pas nul. Elle admet un extremum en $-\dfrac{2b}{2\times3a}=-\dfrac{b}{3a}$, c'est-à-dire en ~x_0~.
   b. On développe ~u(x_0+h)~ en rangeant les termes selon les puissances de ~h~ :

      $$\begin{align*} u(x_0+h) &= a(x_0^3+3x_0^2h+3x_0h^2+h^3) \\ &\ \ \ +b(x_0^2+2x_0h+h^2) \\ &\ \ \ +c(x_0+h)+d \\ &= ah^3+(3ax_0+b)h^2 \\ &\ \ \ +(3ax_0^2+2bx_0+c)h \\ &\ \ \ +ax_0^3+bx_0^2+cx_0+d \end{align*}$$

      Or $3ax_0=-b$, donc le coefficient de ~h^2~ est nul. Celui de ~h~ est ~u'(x_0)~ et le terme constant est ~u(x_0)~. D'où ~u(x_0+h)=ah^3+u'(x_0)h+u(x_0)~.

   c. En remplaçant ~h~ par ~-h~, on obtient ~u(x_0-h)=-ah^3-u'(x_0)h+u(x_0)~. En additionnant, ~u(x_0+h)+u(x_0-h)=2u(x_0)~. Le point de coordonnées $(x_0\,;u(x_0))$ est donc le milieu des points de la courbe d'abscisses ~x_0+h~ et ~x_0-h~, pour tout réel ~h~. **La courbe de toute fonction du troisième degré a un centre de symétrie : son point d'abscisse $-\dfrac{b}{3a}$.**
