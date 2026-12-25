The idea is that swapping the two coordinates of a point amounts to reflecting it in the line $d$.

1.
   a. We get:

      | $x$ | $0$ | $0.5$ | $1$ | $1.5$ | $2$ |
      | --- | --- | --- | --- | --- | --- |
      | $f(x)$ | $0$ | $0.25$ | $1$ | $2.25$ | $4$ |

      | $x$ | $0$ | $0.25$ | $1$ | $2.25$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $g(x)$ | $0$ | $0.5$ | $1$ | $1.5$ | $2$ |

   b. Here are the two graphs and the line $d$.

      ```courbe
      x: 0 ; 5.6
      y: 0 ; 4.2
      grille: 0.5 ; 0.5
      f(x) = x^2 sur [0 ; 2]   bleu   nom=C_f
      g(x) = sqrt(x) sur [0 ; 4]   orange   nom=C_g
      h(x) = x sur [0 ; 4]   gris pointillé   nom=d
      taille: moyenne
      description: The graphs of the functions f and g and the line d. All three pass through the origin and the point (1 ; 1). The two graphs look like mirror images of each other in the line d.
      ```

   c. **We conjecture that the two graphs are mirror images of each other in the line $d$.** Indeed, the two rows of the first table are swapped in the second one.

2.
   a. If ~b=a^2~ with ~a>=0~, then ~a~ is the number, positive or zero, whose square is ~b~: it is $\sqrt{b}$. Conversely, if $a=\sqrt{b}$, then $a^2=\left(\sqrt{b}\right)^2=b$. **The two equalities are equivalent.**
   b. $M(a\,;b)$ is on the graph of ~f~ is equivalent to ~b=a^2~. $N(b\,;a)$ is on the graph of ~g~ is equivalent to $a=\sqrt{b}$. By question 2) a), these two equalities are equivalent. **So ~M~ is on the graph of ~f~ if and only if ~N~ is on the graph of ~g~.**

3.
   a. The points ~E~ and ~N~ have the same y-coordinate, and so do ~M~ and ~F~: $[EN]$ and $[MF]$ are horizontal, with length ~3-1=2~. The points ~E~ and ~M~ have the same x-coordinate, and so do ~N~ and ~F~: $[EM]$ and $[NF]$ are vertical, with length ~3-1=2~. The quadrilateral has four right angles and four equal sides. **$ENFM$ is a square.**
   b. The diagonals of a square are perpendicular and meet at their midpoint. One of them is $[EF]$: the points ~E~ and ~F~ are on $d$, so it lies on $d$. The other is $[MN]$. So $d$ is perpendicular to $[MN]$ and passes through its midpoint: it is the perpendicular bisector of $[MN]$. **So ~M~ and ~N~ are mirror images of each other in $d$.**
   c. We take $E(a\,;a)$ and $F(b\,;b)$, which are on $d$. The sides $[EN]$ and $[MF]$ are horizontal, the sides $[EM]$ and $[NF]$ are vertical. Their length is the distance between ~a~ and ~b~, that is $|b-a|$, which is not zero. So $ENFM$ is a square, and we conclude as in question 3) b). **$M(a\,;b)$ and $N(b\,;a)$ are mirror images of each other in $d$.**

      If ~a=b~, the points ~M~ and ~N~ are the same point, which is on $d$: **~M~ is its own mirror image**.

   d. Let $M(a\,;b)$ be a point of the graph of ~f~. Its mirror image is $N(b\,;a)$, which is on the graph of ~g~ by question 2) b). The other way round, every point of the graph of ~g~ is the mirror image of a point of the graph of ~f~. **The two graphs are mirror images of each other in the line $d$.**

4.
   a. ~x^2-x=x(x-1)~. For ~x>0~, this product has the sign of ~x-1~.

      - If ~0<x<1~, then ~x-1<0~, so **~x^2<x~**.
      - If ~x=1~, then **~x^2=x~**.
      - If ~x>1~, then ~x-1>0~, so **~x^2>x~**.

   b. We apply this result to the number $\sqrt{x}$, whose square is ~x~. Moreover, $\sqrt{x}$ and ~x~ are on the same side of ~1~, because the square root function is increasing and $\sqrt{1}=1$.

      - If ~0<x<1~, then $0<\sqrt{x}<1$. The square of $\sqrt{x}$ is smaller than $\sqrt{x}$: **$x<\sqrt{x}$**.
      - If ~x=1~, then **$\sqrt{x}=x$**.
      - If ~x>1~, then $\sqrt{x}>1$. The square of $\sqrt{x}$ is larger than $\sqrt{x}$: **$x>\sqrt{x}$**.

      For example, for ~x=0.5~: ~x^2=0.25~ and $\sqrt{x}\approx0.707$. We do have $0.25<0.5<0.707$.

   c. If ~0<x<1~, then $x^2<x<\sqrt{x}$. If ~x>1~, then $\sqrt{x}<x<x^2$. In both cases, ~f(x)~ and ~g(x)~ are different. For ~x=0~ and ~x=1~, they are equal. **The points common to the two graphs are $(0\,;0)$ and $(1\,;1)$.**

5.
   a. **No**: $\sqrt{4}=2$, not ~-2~. A square root is never negative.
   b. $\sqrt{3^2}=\sqrt{9}=3$ and $\sqrt{(-3)^2}=\sqrt{9}=3$. We get ~x~ back if it is positive, and ~-x~ if it is negative. **For every real number ~x~, $\sqrt{x^2}=|x|$.**
   c. The points $(2\,;4)$ and $(-2\,;4)$ are on the parabola. Their mirror images $(4\,;2)$ and $(4\,;-2)$ are on the reflected curve. So the number ~4~ would have two images. **It is not the graph of a function.** This is why we kept only the numbers that are positive or zero at the beginning.

6.
   a. We swap the coordinates: the mirror image is $\left(\dfrac{1}{a}\,;a\right)$. The reciprocal of $\dfrac{1}{a}$ is ~a~, so this point is also on the graph. **The graph of the reciprocal function is its own mirror image: the line $d$ is a line of symmetry of this graph.**
   b. ~2^3=8~, so **~c(8)=2~**. ~(-3)^3= -27~, so **~c(-27)= -3~**.
   c. Every real number is the cube of a real number: **the function ~c~ is defined on $\mathbb{R}$**. The point $M(a\,;b)$ is on the graph of the cube function when ~b=a^3~, that is when ~a=c(b)~. This means that $N(b\,;a)$ is on the graph of ~c~. **The graph of ~c~ is the mirror image of the graph of the cube function in the line $d$.** By contrast, the square root function is defined only on $[0\,;+\infty[$, because a strictly negative number is not the square of any real number.
