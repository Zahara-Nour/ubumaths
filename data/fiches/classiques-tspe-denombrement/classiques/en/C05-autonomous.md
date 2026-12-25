On a grid, we start from the point $O(0\,;0)$ and move along the lines, one square at a time, only to the right or upwards. Throughout the exercise, a **path** is a journey of this type. The figure shows one of the paths that go from ~O~ to $B(6\,;4)$, and the point $A(4\,;2)$.

```figure
fenetre: -0.8 ; 6.8 ; -0.8 ; 4.8
taille: moyenne
description: A grid 6 squares wide and 4 squares high. The point O is at the bottom left, B at the top right, and A is 4 squares to the right of O and 2 squares above it. An orange path goes from O to B along the lines, without going through A.
---
segment(point(0, 0, visible=faux), point(0, 4, visible=faux), couleur="gris")
segment(point(1, 0, visible=faux), point(1, 4, visible=faux), couleur="gris")
segment(point(2, 0, visible=faux), point(2, 4, visible=faux), couleur="gris")
segment(point(3, 0, visible=faux), point(3, 4, visible=faux), couleur="gris")
segment(point(4, 0, visible=faux), point(4, 4, visible=faux), couleur="gris")
segment(point(5, 0, visible=faux), point(5, 4, visible=faux), couleur="gris")
segment(point(6, 0, visible=faux), point(6, 4, visible=faux), couleur="gris")
segment(point(0, 0, visible=faux), point(6, 0, visible=faux), couleur="gris")
segment(point(0, 1, visible=faux), point(6, 1, visible=faux), couleur="gris")
segment(point(0, 2, visible=faux), point(6, 2, visible=faux), couleur="gris")
segment(point(0, 3, visible=faux), point(6, 3, visible=faux), couleur="gris")
segment(point(0, 4, visible=faux), point(6, 4, visible=faux), couleur="gris")
segment(point(0, 0, visible=faux), point(1, 0, visible=faux), couleur="orange", epaisseur=3)
segment(point(1, 0, visible=faux), point(1, 1, visible=faux), couleur="orange", epaisseur=3)
segment(point(1, 1, visible=faux), point(1, 2, visible=faux), couleur="orange", epaisseur=3)
segment(point(1, 2, visible=faux), point(2, 2, visible=faux), couleur="orange", epaisseur=3)
segment(point(2, 2, visible=faux), point(3, 2, visible=faux), couleur="orange", epaisseur=3)
segment(point(3, 2, visible=faux), point(3, 3, visible=faux), couleur="orange", epaisseur=3)
segment(point(3, 3, visible=faux), point(4, 3, visible=faux), couleur="orange", epaisseur=3)
segment(point(4, 3, visible=faux), point(5, 3, visible=faux), couleur="orange", epaisseur=3)
segment(point(5, 3, visible=faux), point(5, 4, visible=faux), couleur="orange", epaisseur=3)
segment(point(5, 4, visible=faux), point(6, 4, visible=faux), couleur="orange", epaisseur=3)
O = point(0, 0, etiquette="bas-gauche", couleur="noir")
A = point(4, 2, etiquette="bas-droite", couleur="bleu")
B = point(6, 4, etiquette="haut-droite", couleur="noir")
```

1. Let ~a~ and ~b~ be two natural numbers. Prove that the number of paths from ~O~ to the point with coordinates $(a\,;b)$ is $\dbinom{a+b}{a}$. How many paths go from ~O~ to ~B~? How many go through ~A~? How many avoid ~A~?
2. Let ~m~, ~n~ and ~r~ be three natural numbers such that $r\leqslant m$ and $r\leqslant n$.
   a. By counting in two ways the paths of ~m+n~ steps of which exactly ~r~ go upwards, prove Vandermonde's identity:

      $$\begin{align*} \dbinom{m+n}{r} &= \dbinom{m}{0}\dbinom{n}{r}+\dbinom{m}{1}\dbinom{n}{r-1} \\ &+\ldots+\dbinom{m}{r}\dbinom{n}{0} \end{align*}$$

   b. Deduce a simple expression for $\dbinom{n}{0}^2+\dbinom{n}{1}^2+\ldots+\dbinom{n}{n}^2$.
3. The grid is now ~n~ squares by ~n~, with $n\geqslant1$. Alice starts from $O(0\,;0)$ and heads for the opposite corner $C(n\,;n)$, with steps to the right or upwards. Bob starts from ~C~ at the same time and heads for ~O~, with steps to the left or downwards. Each of them covers one square per minute, at constant speed. At each step, each of them chooses between their two directions by tossing a coin, independently of everything else; at the edge of the grid, the choice may be forced.
   a. Show that Alice and Bob can only meet after ~n~ minutes, and that the probability of this meeting is $p(n)=\dfrac{1}{4^n}\dbinom{2n}{n}$. Calculate $p(4)$.
   b. Express $\dfrac{p(n+1)}{p(n)}$ in terms of ~n~, then prove that $p(n)\leqslant\dfrac{1}{\sqrt{n+1}}$ for every integer $n\geqslant1$. Deduce the limit of $p(n)$ as ~n~ tends to $+\infty$, and interpret it.
