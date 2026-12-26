The sign table of ~f''~ gives the variations of ~f'~, and so the convexity of ~f~; the table of variations of ~f~ gives the sign of ~f'~. Together, they tell how the curve goes up or down.

1. I read the **sign** of ~f''~, so I get the **variations** of ~f'~: ~f''>=0~ on $[0\,;2]$, so ~f'~ is **increasing** on $[0\,;2]$; ~f''<=0~ on $[2\,;6]$, so ~f'~ is **decreasing** on $[2\,;6]$.

2. ~f''~ is zero and changes sign at ~2~: the curve of ~f~ has a **point of inflection** with coordinates $(2\,;f(2))=(2\,;2)$. It goes from convex (on $[0\,;2]$) to concave (on $[2\,;6]$).

3.
   a. On $[0\,;2]$, ~f'~ is positive (~f~ increases) and increasing (~f~ convex): the gradient grows, the curve goes up **faster and faster**.
   b. On $[2\,;4]$, ~f'~ is positive (~f~ increases) but decreasing (~f~ concave): the gradient falls to ~0~ at ~4~, the curve goes up **more and more slowly**, until a horizontal tangent at the top $(4\,;4)$.

4. We plot $(0\,;0)$, $(2\,;2)$, $(4\,;4)$ and $(6\,;0)$. The curve goes up faster and faster until $(2\,;2)$, then more and more slowly until the top $(4\,;4)$, where the tangent is horizontal, then goes down to $(6\,;0)$, still bending downwards.

   ```courbe
   x: 0 ; 6
   y: -1 ; 5
   grille: 1 ; 1
   f(x) = x^2*(6-x)/8   bleu   nom=C_f
   points: O(0 ; 0), I(2 ; 2), S(4 ; 4), B(6 ; 0)
   tangente: f ; 2
   taille: grande
   description: Curve of f, from O(0 ; 0) to the top S(4 ; 4) through the point of inflection I(2 ; 2) where it crosses its tangent, then down to B(6 ; 0).
   ```

   Remark: $O$, $I$ and $S$ lie on a straight line. On $[0\,;2]$, the (convex) curve is below the segment $[OI]$; on $[2\,;4]$, the (concave) curve is above the segment $[IS]$.

For information, a function that fits is ~f(x)=(x^2(6-x))/8~, with ~f'(x)=(3x(4-x))/8~ and ~f''(x)=(3(2-x))/4~.
