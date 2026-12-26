We take out the factor ~x-r~, where ~r~ is a known solution. What is left is a quadratic, which we know how to study.

1.
   a. ~P(-2)=2*(-8)-3*4-11*(-2)+6~, that is ~-16-12+22+6=0~.
   b. We expand and collect like terms:

      $$\begin{align*} (x+2)(ax^2+bx+c) &= ax^3+bx^2+cx \\ &\ \ \ +2ax^2+2bx+2c \\ &= ax^3+(b+2a)x^2 \\ &\ \ \ +(c+2b)x+2c \end{align*}$$

      To obtain ~P(x)~, it is enough for the coefficients to be the same. **We take ~a=2~, ~b=-7~ and ~c=3~**, and ~P(x)=(x+2)(2x^2-7x+3)~. Indeed:

      - ~x^3~ term: ~a=2~;
      - ~x^2~ term: ~b+2a=-3~, so ~b=-7~;
      - ~x~ term: ~c+2b=-11~, so ~c=3~;
      - constant term: ~2c=6~, which holds.

   c. A product is zero if and only if one of its factors is zero: ~x=-2~ or ~2x^2-7x+3=0~. The discriminant of the quadratic is $\Delta=49-24=25=5^2$. Its roots are $\dfrac{7-5}{4}=\dfrac{1}{2}$ and $\dfrac{7+5}{4}=3$. **The solutions are** $-2$, $\dfrac{1}{2}$ and $3$.

2.
   a. We expand:

      $$\begin{align*} (x-r)(x^2+rx+r^2) &= x^3+rx^2+r^2x \\ &\ \ \ -rx^2-r^2x-r^3 \\ &= x^3-r^3 \end{align*}$$

   b. Since ~P(r)=0~, we have ~P(x)=P(x)-P(r)~. The constants $\delta$ cancel out:

      $$\begin{align*} P(x) &= \alpha x^3+\beta x^2+\gamma x+\delta \\ &\ \ \ -(\alpha r^3+\beta r^2+\gamma r+\delta) \\ &= \alpha(x^3-r^3)+\beta(x^2-r^2) \\ &\ \ \ +\gamma(x-r) \end{align*}$$

   c. We know that ~x^3-r^3=(x-r)(x^2+rx+r^2)~ and that ~x^2-r^2=(x-r)(x+r)~. So all three terms contain the factor ~x-r~, and ~P(x)~ is equal to:

      $$(x-r)\left(\alpha(x^2+rx+r^2)+\beta(x+r)+\gamma\right)$$

      In the large bracket, the coefficient of ~x^2~ is $\alpha$, which is not zero: it is a quadratic. **If ~r~ is a solution of ~P(x)=0~, then ~x-r~ is always a factor of ~P(x)~.**

3.
   a. The volume is the product of the three dimensions:

      $$\begin{align*} x(x+1)(x+2) &= x(x^2+3x+2) \\ &= x^3+3x^2+2x \end{align*}$$

      It is equal to ~60~, so ~x^3+3x^2+2x-60=0~.

   b. For ~x=3~: ~27+27+6-60=0~, so ~3~ is a solution. We look for ~a~, ~b~ and ~c~ such that:

      $$x^3+3x^2+2x-60=(x-3)(ax^2+bx+c)$$

      Expanding gives ~a=1~, ~b-3a=3~ so ~b=6~, and ~c-3b=2~ so ~c=20~. We check: ~-3c=-60~. Hence:

      $$x^3+3x^2+2x-60=(x-3)(x^2+6x+20)$$

   c. The quadratic ~x^2+6x+20~ has discriminant ~36-80=-44<0~: it has no real root. The only solution is ~x=3~. **The cuboid measures ~3~ dm by ~4~ dm by ~5~ dm.**

4.
   a. For ~x=1~: ~1-3+2=0~. So ~x-1~ is a factor. We look for ~a~, ~b~ and ~c~ such that ~x^3-3x+2=(x-1)(ax^2+bx+c)~: ~a=1~, ~b-a=0~ so ~b=1~, ~c-b=-3~ so ~c=-2~, and ~-c=2~ holds.

      The quadratic ~x^2+x-2~ has discriminant ~1+8=9~ and roots ~-2~ and ~1~, so ~x^2+x-2=(x-1)(x+2)~. Finally:

      $$x^3-3x+2=(x-1)^2(x+2)$$

   b. The ~x~-coordinates of the common points are the solutions of ~x^3=3x-2~, that is, of ~(x-1)^2(x+2)=0~: they are ~1~ and ~-2~. Using ~y=x^3~, **the common points are** $A(-2\,;-8)$ and $B(1\,;1)$.

   c. The position depends on the sign of ~x^3-(3x-2)=(x-1)^2(x+2)~. The square ~(x-1)^2~ is always positive or zero, so the sign is that of ~x+2~, except at ~1~ where the difference is zero:

      - if ~x< -2~, $\mathcal{C}$ is **below** ~(d)~;
      - if ~x>-2~ and $x\neq1$, $\mathcal{C}$ is **above** ~(d)~;
      - so at ~A~, the curve crosses the line;
      - at ~B~, it is above the line both before and after: **it touches the line without crossing it**.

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
