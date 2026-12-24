On met en facteur ~x-r~, où ~r~ est une solution connue. Il reste un trinôme du second degré, que l'on sait étudier.

1.
   a. ~P(-2)=2*(-8)-3*4-11*(-2)+6~, soit ~-16-12+22+6=0~.
   b. On développe et on regroupe les termes de même degré :

      $$\begin{align*} (x+2)(ax^2+bx+c) &= ax^3+bx^2+cx \\ &\ \ \ +2ax^2+2bx+2c \\ &= ax^3+(b+2a)x^2 \\ &\ \ \ +(c+2b)x+2c \end{align*}$$

      Pour obtenir ~P(x)~, il suffit que les coefficients soient les mêmes. **On prend ~a=2~, ~b=-7~ et ~c=3~**, et ~P(x)=(x+2)(2x^2-7x+3)~. En effet :

      - terme en ~x^3~ : ~a=2~ ;
      - terme en ~x^2~ : ~b+2a=-3~, donc ~b=-7~ ;
      - terme en ~x~ : ~c+2b=-11~, donc ~c=3~ ;
      - terme constant : ~2c=6~, ce qui est vérifié.

   c. Un produit est nul si et seulement si l'un de ses facteurs est nul : ~x=-2~ ou ~2x^2-7x+3=0~. Le discriminant du trinôme est $\Delta=49-24=25=5^2$. Ses racines sont $\dfrac{7-5}{4}=\dfrac{1}{2}$ et $\dfrac{7+5}{4}=3$. **Les solutions sont** $-2$, $\dfrac{1}{2}$ et $3$.

2.
   a. On développe :

      $$\begin{align*} (x-r)(x^2+rx+r^2) &= x^3+rx^2+r^2x \\ &\ \ \ -rx^2-r^2x-r^3 \\ &= x^3-r^3 \end{align*}$$

   b. Comme ~P(r)=0~, on a ~P(x)=P(x)-P(r)~. Les constantes $\delta$ se simplifient :

      $$\begin{align*} P(x) &= \alpha x^3+\beta x^2+\gamma x+\delta \\ &\ \ \ -(\alpha r^3+\beta r^2+\gamma r+\delta) \\ &= \alpha(x^3-r^3)+\beta(x^2-r^2) \\ &\ \ \ +\gamma(x-r) \end{align*}$$

   c. On sait que ~x^3-r^3=(x-r)(x^2+rx+r^2)~ et que ~x^2-r^2=(x-r)(x+r)~. Les trois termes contiennent donc le facteur ~x-r~, et ~P(x)~ est égal à :

      $$(x-r)\left(\alpha(x^2+rx+r^2)+\beta(x+r)+\gamma\right)$$

      Dans la grande parenthèse, le coefficient de ~x^2~ est $\alpha$, qui n'est pas nul : c'est un trinôme du second degré. **Si ~r~ est une solution de ~P(x)=0~, on peut toujours mettre ~x-r~ en facteur dans ~P(x)~.**

3.
   a. Le volume est le produit des trois dimensions :

      $$\begin{align*} x(x+1)(x+2) &= x(x^2+3x+2) \\ &= x^3+3x^2+2x \end{align*}$$

      Il vaut ~60~, donc ~x^3+3x^2+2x-60=0~.

   b. Pour ~x=3~ : ~27+27+6-60=0~, donc ~3~ est une solution. On cherche ~a~, ~b~ et ~c~ tels que :

      $$x^3+3x^2+2x-60=(x-3)(ax^2+bx+c)$$

      Le développement donne ~a=1~, ~b-3a=3~ donc ~b=6~, et ~c-3b=2~ donc ~c=20~. On vérifie : ~-3c=-60~. Ainsi :

      $$x^3+3x^2+2x-60=(x-3)(x^2+6x+20)$$

   c. Le trinôme ~x^2+6x+20~ a pour discriminant ~36-80=-44<0~ : il n'a pas de racine réelle. La seule solution est ~x=3~. **Le pavé mesure ~3~ dm, ~4~ dm et ~5~ dm.**

4.
   a. Pour ~x=1~ : ~1-3+2=0~. On peut donc mettre ~x-1~ en facteur. On cherche ~a~, ~b~ et ~c~ tels que ~x^3-3x+2=(x-1)(ax^2+bx+c)~ : ~a=1~, ~b-a=0~ donc ~b=1~, ~c-b=-3~ donc ~c=-2~, et ~-c=2~ est vérifié.

      Le trinôme ~x^2+x-2~ a pour discriminant ~1+8=9~ et pour racines ~-2~ et ~1~, donc ~x^2+x-2=(x-1)(x+2)~. Finalement :

      $$x^3-3x+2=(x-1)^2(x+2)$$

   b. Les abscisses des points communs sont les solutions de ~x^3=3x-2~, c'est-à-dire de ~(x-1)^2(x+2)=0~ : ce sont ~1~ et ~-2~. Avec ~y=x^3~, **les points communs sont** $A(-2\,;-8)$ et $B(1\,;1)$.

   c. La position dépend du signe de ~x^3-(3x-2)=(x-1)^2(x+2)~. Le carré ~(x-1)^2~ est toujours positif ou nul, donc le signe est celui de ~x+2~, sauf en ~1~ où la différence est nulle :

      - si ~x< -2~, $\mathcal{C}$ est **au-dessous** de ~(d)~ ;
      - si ~x>-2~ et $x\neq1$, $\mathcal{C}$ est **au-dessus** de ~(d)~ ;
      - en ~A~, la courbe traverse donc la droite ;
      - en ~B~, elle est au-dessus de la droite avant et après : **elle la touche sans la traverser**.

      ```courbe
      x: -3 ; 3
      y: -12 ; 8
      grille: 1 ; 2
      f(x) = x^3   bleu   nom=\mathcal{C}
      g(x) = 3*x-2   orange pointillé   nom=d
      points: A(-2 ; -8), B(1 ; 1)
      taille: moyenne
      description: La courbe C d'équation y = x³ et la droite d d'équation y = 3x - 2, en pointillés. Elles se coupent en A(-2 ; -8) et se touchent en B(1 ; 1), où la courbe reste au-dessus de la droite.
      ```
