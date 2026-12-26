The idea is that swapping the two coordinates of a point amounts to reflecting it in the line $d$.

1. A few values, then the graphs:

   | $x$ | $0$ | $0.5$ | $1$ | $1.5$ | $2$ |
   | --- | --- | --- | --- | --- | --- |
   | $f(x)$ | $0$ | $0.25$ | $1$ | $2.25$ | $4$ |

   | $x$ | $0$ | $0.25$ | $1$ | $2.25$ | $4$ |
   | --- | --- | --- | --- | --- | --- |
   | $g(x)$ | $0$ | $0.5$ | $1$ | $1.5$ | $2$ |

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

   **We conjecture that the two graphs are mirror images of each other in the line $d$.**

   **Swapping the coordinates.** Let ~a>=0~ and ~b>=0~. If ~b=a^2~, then ~a~ is the number, positive or zero, whose square is ~b~, so $a=\sqrt{b}$. Conversely, if $a=\sqrt{b}$, then ~a^2=b~. So $M(a\,;b)$ is on the graph of ~f~ if and only if $N(b\,;a)$ is on the graph of ~g~.

   **The mirror.** Suppose that ~a~ and ~b~ are different. The points $E(a\,;a)$ and $F(b\,;b)$ are on $d$. The segments $[EN]$ and $[MF]$ are horizontal, the segments $[EM]$ and $[NF]$ are vertical, and all of them have length $|b-a|$, which is not zero. So $ENFM$ is a square. Here is the example ~a=1~ and ~b=3~:

   ```figure
   fenetre: -0.6 ; 4.6 ; -0.6 ; 4.4
   axes: oui
   graduations: 1
   taille: moyenne
   description: The points E(1 ; 1), N(3 ; 1), F(3 ; 3) and M(1 ; 3), joined in this order. The dashed line d passes through E and F. The segment [MN] is drawn.
   ---
   segment(point(0, 0, visible=faux), point(4.1, 4.1, visible=faux), couleur="gris", trait="tirets", epaisseur=2)
   E = point(1, 1, etiquette="bas-droite")
   N = point(3, 1, etiquette="bas-droite")
   F = point(3, 3, etiquette="bas-droite")
   M = point(1, 3, etiquette="haut-gauche")
   segment(E, N, couleur="orange", epaisseur=2)
   segment(N, F, couleur="orange", epaisseur=2)
   segment(F, M, couleur="orange", epaisseur=2)
   segment(M, E, couleur="orange", epaisseur=2)
   segment(M, N, couleur="bleu", epaisseur=2)
   texte(4.3, 3.8, "d")
   ```

   The diagonals of a square are perpendicular and meet at their midpoint. One of them, $[EF]$, lies on $d$. So $d$ is the perpendicular bisector of the other, $[MN]$: the points ~M~ and ~N~ are mirror images of each other in $d$. If ~a=b~, the points ~M~ and ~N~ are the same point, which is on $d$: ~M~ is its own mirror image.

   So every point of one graph has its mirror image on the other. **The two graphs are mirror images of each other in the line $d$.**

2. ~x^2-x=x(x-1)~. For ~x>0~, this product has the sign of ~x-1~. **So ~x^2<x~ if ~0<x<1~, and ~x^2>x~ if ~x>1~.** They are equal for ~x=1~.

   We apply this result to the number $\sqrt{x}$, whose square is ~x~. The square root function is increasing and $\sqrt{1}=1$: so $\sqrt{x}$ and ~x~ are on the same side of ~1~.

   - If ~0<x<1~, then $0<\sqrt{x}<1$, so **$x<\sqrt{x}$**.
   - If ~x>1~, then $\sqrt{x}>1$, so **$x>\sqrt{x}$**.

   So $x^2<x<\sqrt{x}$ if ~0<x<1~, and $\sqrt{x}<x<x^2$ if ~x>1~. The graphs can only meet for ~x=0~ or ~x=1~, and ~f(x)=g(x)~ in these two cases. **The common points are $(0\,;0)$ and $(1\,;1)$.**

3. The points $(2\,;4)$ and $(-2\,;4)$ are on the parabola. Their mirror images $(4\,;2)$ and $(4\,;-2)$ are on the reflected curve. So the number ~4~ would have two images. **It is not the graph of a function.**

   For ~x>=0~, $\sqrt{x^2}=x$. For ~x<0~, $\sqrt{x^2}=-x$: for example, $\sqrt{(-3)^2}=\sqrt{9}=3$. **For every real number ~x~, $\sqrt{x^2}=|x|$.**

4. Let ~a~ be a non-zero number. The point $\left(a\,;\dfrac{1}{a}\right)$ is on the graph of the reciprocal function. Its mirror image is $\left(\dfrac{1}{a}\,;a\right)$. The reciprocal of $\dfrac{1}{a}$ is ~a~, so this point is also on the graph. **The graph of the reciprocal function is its own mirror image.**

   ~2^3=8~, so **~c(8)=2~**. ~(-3)^3= -27~, so **~c(-27)= -3~**. Every real number is the cube of a real number: **the function ~c~ is defined on $\mathbb{R}$**.

   The point $M(a\,;b)$ is on the graph of the cube function when ~b=a^3~, that is when ~a=c(b)~. This means that $N(b\,;a)$ is on the graph of ~c~. **The graph of ~c~ is the mirror image of the graph of the cube function in the line $d$.** The square root function is defined only on $[0\,;+\infty[$, because a square is never negative.
