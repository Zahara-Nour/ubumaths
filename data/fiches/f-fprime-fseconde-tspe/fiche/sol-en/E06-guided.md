On the curve of ~f'~, the **sign** (position relative to the axis) gives the variations of ~f~; the **variations** (the curve goes up or down) give the convexity of ~f~. If ~f'~ is zero without changing sign, there is no extremum.

1. The curve of ~f'~ is below the axis on $[-2.5\,;-2[$, crosses the axis at ~-2~, is above it on $]{-2}\,;1[$, **touches** the axis at ~1~ without crossing it, and stays above it on $]1\,;2.5]$. I read the sign of ~f'~, so I get the variations of ~f~:

   ```variation
   variable: x
   domain: -2.5, -2, 1, 2.5

   sign: f'(x)
     -2.5,-2: -
     -2: z
     -2,1: +
     1: z
     1,2.5: +

   variation: f(x)
     -2.5: f(-2.5), top
     -2: f(-2), bottom
     2.5: f(2.5), top
   ```

   ~f~ is decreasing on $[-2.5\,;-2]$ and increasing on $[-2\,;2.5]$.

2.
   a. ~f'(1)=0~: the gradient of the tangent at the point with ~x~-coordinate ~1~ is zero, so the tangent is **horizontal**. But ~f'~ does not change sign at ~1~ (positive before, positive after): ~f~ keeps increasing, it has **no extremum** at ~1~. Trap: ~f'(1)=0~ is not enough, a change of sign is needed.
   b. ~f'(-2)=0~ and ~f'~ goes from negative to positive at ~-2~: the tangent is horizontal and ~f~ has a **local minimum** at ~-2~.

3. I read the **variations** of ~f'~, so I get the **convexity** of ~f~. The curve of ~f'~ goes up on $[-2.5\,;-1]$, down on $[-1\,;1]$, up on $[1\,;2.5]$:
   - ~f'~ increasing on $[-2.5\,;-1]$: ~f~ **convex** on $[-2.5\,;-1]$;
   - ~f'~ decreasing on $[-1\,;1]$: ~f~ **concave** on $[-1\,;1]$;
   - ~f'~ increasing on $[1\,;2.5]$: ~f~ **convex** on $[1\,;2.5]$.

   ~f'~ has a local maximum at ~-1~ and a local minimum at ~1~: the curve of ~f~ has two **points of inflection, with ~x~-coordinates ~-1~ and ~1~**.

4. At the point with ~x~-coordinate ~1~, the tangent is horizontal (question 2) a)) and the curve of ~f~ goes from concave to convex: it **crosses** its tangent. It is a point of inflection with a horizontal tangent, like the cube function at ~0~.

For information: ~f'(x)=((x-1)^2(x+2))/2~ and ~f''(x)=(3(x-1)(x+1))/2~.
