The table given is the table of **variations** of ~f'~: it gives the convexity of ~f~. The **sign** of ~f'~, which gives the variations of ~f~, can also be read from this table, thanks to the zeros of ~f'~ at ~-2~ and at ~2~.

1. ~f'~ increases from ~-3.75~ to ~3~ on $[-3\,;0]$, passing through ~0~ at ~-2~, then decreases from ~3~ to ~-3.75~ on $[0\,;3]$, passing through ~0~ at ~2~. So ~f'(x)<0~ on $[-3\,;-2[$, ~f'(x)>0~ on $]{-2}\,;2[$, ~f'(x)<0~ on $]2\,;3]$. I read the sign of ~f'~, so I get the variations of ~f~:

   ```variation
   variable: x
   domain: -3, -2, 2, 3

   sign: f'(x)
     -3,-2: -
     -2: z
     -2,2: +
     2: z
     2,3: -

   variation: f(x)
     -3: f(-3), top
     -2: -3, bottom
     2: 5, top
     3: f(3), bottom
   ```

   ~f~ is decreasing on $[-3\,;-2]$, increasing on $[-2\,;2]$, decreasing on $[2\,;3]$: local minimum ~-3~ at ~-2~, local maximum ~5~ at ~2~.

2. I read the **variations** of ~f'~, so I get the **convexity** of ~f~: ~f'~ is increasing on $[-3\,;0]$, so ~f~ is **convex on $[-3\,;0]$**; ~f'~ is decreasing on $[0\,;3]$, so ~f~ is **concave on $[0\,;3]$**. ~f'~ has a maximum at ~0~: the curve of ~f~ has a **point of inflection** with coordinates $(0\,;f(0))=(0\,;1)$.

3. The gradient of the tangent at the point with ~x~-coordinate ~0~ is ~f'(0)=3~ (value read in the table of ~f'~). The tangent has equation ~y=3x+1~.

4. We plot the points $(-2\,;-3)$, $(0\,;1)$ and $(2\,;5)$, with a horizontal tangent at $(-2\,;-3)$ and at $(2\,;5)$ (because ~f'(-2)=f'(2)=0~), and the tangent ~y=3x+1~ at $(0\,;1)$. The curve bends upwards (convex) until the point of inflection, where it crosses its tangent, then bends downwards (concave).

   ```courbe
   x: -3 ; 3
   y: -4 ; 6
   grille: 1 ; 1
   f(x) = -x^3/4 + 3*x + 1   bleu   nom=C_f
   points: A(-2 ; -3), I(0 ; 1), B(2 ; 5)
   tangente: f ; 0
   taille: grande
   description: Curve of f, going down from (-3 ; -1.25) to the minimum (-2 ; -3), up to the maximum (2 ; 5) through the point of inflection I(0 ; 1) where it crosses its tangent y = 3x + 1, then down to (3 ; 3.25).
   ```

For information, a function that fits is ~f(x)=-x^3/4+3x+1~, with ~f'(x)=3-(3x^2)/4~; then ~f(-3)=-1.25~ and ~f(3)=3.25~.
