We take out the factor ~x-r~, where ~r~ is a known solution. What is left is a quadratic, which we know how to study.

1. For ~x=-2~, we obtain ~-16-12+22+6=0~: ~-2~ is a solution. We look for ~a~, ~b~ and ~c~ such that:

   $$2x^3-3x^2-11x+6=(x+2)(ax^2+bx+c)$$

   The right-hand side expands to ~ax^3+(b+2a)x^2+(c+2b)x+2c~. It is enough to take ~a=2~, ~b=-3-4=-7~ and ~c=-11+14=3~; we do have ~2c=6~.

   The equation can be written ~(x+2)(2x^2-7x+3)=0~. The quadratic has discriminant ~49-24=25~ and roots $\dfrac{7-5}{4}=\dfrac{1}{2}$ and $\dfrac{7+5}{4}=3$. **The solutions are** $-2$, $\dfrac{1}{2}$ and $3$.

2. Since ~P(r)=0~, we have ~P(x)=P(x)-P(r)~, and the constants $\delta$ cancel out:

   $$\begin{align*} P(x) &= \alpha(x^3-r^3)+\beta(x^2-r^2) \\ &\ \ \ +\gamma(x-r) \end{align*}$$

   Now ~x^2-r^2=(x-r)(x+r)~, and we check by expanding that ~x^3-r^3=(x-r)(x^2+rx+r^2)~. So ~P(x)~ is equal to:

   $$(x-r)\left(\alpha(x^2+rx+r^2)+\beta(x+r)+\gamma\right)$$

   In the large bracket, the coefficient of ~x^2~ is $\alpha\neq0$: **it is indeed a quadratic.**

3. The volume gives ~x(x+1)(x+2)=60~, that is ~x^3+3x^2+2x-60=0~. We notice that ~3~ is a solution: ~27+27+6-60=0~. Factorising as in question 1):

   $$x^3+3x^2+2x-60=(x-3)(x^2+6x+20)$$

   The quadratic ~x^2+6x+20~ has discriminant ~36-80=-44<0~: it has no real root. The only solution is ~x=3~. **The cuboid measures ~3~ dm by ~4~ dm by ~5~ dm.**

4. We study the sign of the difference ~x^3-(3x-2)=x^3-3x+2~. It is zero for ~x=1~, and we find:

   $$\begin{align*} x^3-3x+2 &= (x-1)(x^2+x-2) \\ &= (x-1)(x-1)(x+2) \\ &= (x-1)^2(x+2) \end{align*}$$

   The square ~(x-1)^2~ is always positive or zero: the sign is that of ~x+2~, except at ~1~ where the difference is zero.

   - If ~x< -2~, $\mathcal{C}$ is **below** ~(d)~.
   - If ~x>-2~ and $x\neq1$, $\mathcal{C}$ is **above** ~(d)~.
   - The common points are $A(-2\,;-8)$, where the curve crosses the line, and $B(1\,;1)$, where it touches the line without crossing it.

   ```courbe
   x: -3 ; 3
   y: -12 ; 8
   grille: 1 ; 2
   f(x) = x^3   bleu   nom=\mathcal{C}
   g(x) = 3*x-2   orange pointillé   nom=d
   points: A(-2 ; -8), B(1 ; 1)
   taille: moyenne
   description: The curve C with equation y = x³ and the line d with equation y = 3x - 2, dotted. They cross at A(-2 ; -8) and touch at B(1 ; 1), where the curve stays above the line.
   ```
