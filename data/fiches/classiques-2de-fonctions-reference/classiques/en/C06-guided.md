Let ~f~ and ~g~ be the functions defined on $[0\,;+\infty[$ by ~f(x)=x^2~ and $g(x)=\sqrt{x}$. The axes are perpendicular, with the same scale. Let $d$ be the line formed by the points whose y-coordinate is equal to their x-coordinate: it is the graph of the linear function that maps ~x~ to ~x~.

1. Observing.
   a. Copy and complete the two tables.

      | $x$ | $0$ | $0.5$ | $1$ | $1.5$ | $2$ |
      | --- | --- | --- | --- | --- | --- |
      | $f(x)$ | | | | | |

      | $x$ | $0$ | $0.25$ | $1$ | $2.25$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $g(x)$ | | | | | |

   b. On the same axes, draw the graph of ~f~ on $[0\,;2]$, the graph of ~g~ on $[0\,;4]$ and the line $d$.
   c. What can we conjecture about the two graphs?
2. Swapping the coordinates. Let ~a~ and ~b~ be two numbers, positive or zero.
   a. Show that ~b=a^2~ is equivalent to $a=\sqrt{b}$.
   b. Deduce that $M(a\,;b)$ is on the graph of ~f~ if and only if $N(b\,;a)$ is on the graph of ~g~.
3. The mirror. Here is an example first: $M(1\,;3)$, $N(3\,;1)$, $E(1\,;1)$ and $F(3\,;3)$.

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

   a. What type of quadrilateral is $ENFM$? Justify.
   b. Deduce that ~M~ and ~N~ are mirror images of each other in the line $d$.
   c. Do this reasoning again with $M(a\,;b)$ and $N(b\,;a)$, when ~a~ and ~b~ are different. What happens if ~a=b~?
   d. Prove the conjecture of question 1) c).
4. Above or below?
   a. Factorise ~x^2-x~. Deduce, for ~x>0~, how ~x^2~ and ~x~ compare.
   b. The number $\sqrt{x}$ is positive and its square is ~x~. Using question 4) a), compare $\sqrt{x}$ and ~x~.
   c. Which points do the two graphs have in common?
5. What about the whole parabola? We now consider ~x^2~ for every real number ~x~.
   a. The point $(-2\,;4)$ is on the parabola. Is the point $(4\,;-2)$ on the graph of ~g~?
   b. Work out $\sqrt{x^2}$ for ~x=3~ and for ~x= -3~. What is $\sqrt{x^2}$ equal to for any real number ~x~?
   c. We draw the mirror image of the whole parabola in the line $d$. Is it the graph of a function?
6. Two other mirror images.
   a. Let ~a~ be a non-zero number. The point $\left(a\,;\dfrac{1}{a}\right)$ is on the graph of the reciprocal function. What is its mirror image in $d$? What can we say about the mirror image of this graph?
   b. The cube function is increasing on $\mathbb{R}$. We accept that every real number ~x~ is the cube of exactly one real number, and we write this number ~c(x)~. Work out ~c(8)~ and ~c(-27)~.
   c. What is the domain of the function ~c~? What can we say about its graph? Compare with the square root function.
