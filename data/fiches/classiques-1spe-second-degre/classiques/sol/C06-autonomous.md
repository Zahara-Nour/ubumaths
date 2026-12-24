On met en facteur ~x-r~, où ~r~ est une solution connue. Il reste un trinôme du second degré, que l'on sait étudier.

1. Pour ~x=-2~, on obtient ~-16-12+22+6=0~ : ~-2~ est une solution. On cherche ~a~, ~b~ et ~c~ tels que :

   $$2x^3-3x^2-11x+6=(x+2)(ax^2+bx+c)$$

   Le membre de droite se développe en ~ax^3+(b+2a)x^2+(c+2b)x+2c~. Il suffit de prendre ~a=2~, ~b=-3-4=-7~ et ~c=-11+14=3~ ; on a bien ~2c=6~.

   L'équation s'écrit ~(x+2)(2x^2-7x+3)=0~. Le trinôme a pour discriminant ~49-24=25~ et pour racines $\dfrac{7-5}{4}=\dfrac{1}{2}$ et $\dfrac{7+5}{4}=3$. **Les solutions sont** $-2$, $\dfrac{1}{2}$ et $3$.

2. Comme ~P(r)=0~, on a ~P(x)=P(x)-P(r)~, et les constantes $\delta$ se simplifient :

   $$\begin{align*} P(x) &= \alpha(x^3-r^3)+\beta(x^2-r^2) \\ &\ \ \ +\gamma(x-r) \end{align*}$$

   Or ~x^2-r^2=(x-r)(x+r)~, et l'on vérifie en développant que ~x^3-r^3=(x-r)(x^2+rx+r^2)~. Donc ~P(x)~ est égal à :

   $$(x-r)\left(\alpha(x^2+rx+r^2)+\beta(x+r)+\gamma\right)$$

   Dans la grande parenthèse, le coefficient de ~x^2~ est $\alpha\neq0$ : **c'est bien un trinôme du second degré.**

3. Le volume donne ~x(x+1)(x+2)=60~, soit ~x^3+3x^2+2x-60=0~. On remarque que ~3~ est une solution : ~27+27+6-60=0~. En factorisant comme à la question 1) :

   $$x^3+3x^2+2x-60=(x-3)(x^2+6x+20)$$

   Le trinôme ~x^2+6x+20~ a pour discriminant ~36-80=-44<0~ : il n'a pas de racine réelle. La seule solution est ~x=3~. **Le pavé mesure ~3~ dm, ~4~ dm et ~5~ dm.**

4. On étudie le signe de la différence ~x^3-(3x-2)=x^3-3x+2~. Elle est nulle pour ~x=1~, et l'on trouve :

   $$\begin{align*} x^3-3x+2 &= (x-1)(x^2+x-2) \\ &= (x-1)(x-1)(x+2) \\ &= (x-1)^2(x+2) \end{align*}$$

   Le carré ~(x-1)^2~ est toujours positif ou nul : le signe est celui de ~x+2~, sauf en ~1~ où la différence est nulle.

   - Si ~x< -2~, $\mathcal{C}$ est **au-dessous** de ~(d)~.
   - Si ~x>-2~ et $x\neq1$, $\mathcal{C}$ est **au-dessus** de ~(d)~.
   - Les points communs sont $A(-2\,;-8)$, où la courbe traverse la droite, et $B(1\,;1)$, où elle la touche sans la traverser.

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
