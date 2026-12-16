We read the variations of ~f~ on ~C_f~; the sign of ~f'~ follows; the curve of ~f'~ must have this sign.

1. On ~C_f~: ~f~ is increasing on $[-4\,;-2]$, decreasing on $[-2\,;2]$, increasing on $[2\,;4]$ (local maximum ~4~ at ~-2~, local minimum ~-4~ at ~2~).

   The variations of ~f~ give the **sign** of ~f'~: ~f'(x)>=0~ on $[-4\,;-2]$ and on $[2\,;4]$, ~f'(x)<=0~ on $[-2\,;2]$, with ~f'(-2)=f'(2)=0~.

   ```variation
   variable: x
   domain: -4, -2, 2, 4

   sign: f'(x)
     -4,-2: +
     -2: z
     -2,2: -
     2: z
     2,4: +

   variation: f(x)
     -4: -4, bottom
     -2: 4, top
     2: -4, bottom
     4: 4, top
   ```

2. The curve of ~f'~ must be above the axis on $[-4\,;-2]$ and $[2\,;4]$, below it on $[-2\,;2]$, and cross the axis at ~-2~ and at ~2~.
   - **B**: it has the opposite sign (above the axis on $[-2\,;2]$, whereas ~f~ decreases there). Ruled out.
   - **C**: it is zero only at ~0~, not at ~-2~ or ~2~; it is negative on $[-4\,;0]$, whereas ~f~ increases on $[-4\,;-2]$. Ruled out.
   - **D**: it has the right shape, but it is zero only at ~0~ and stays positive: ~f~ would be increasing everywhere. Ruled out.
   - **A** has the right sign and is zero at ~-2~ and at ~2~: **A is the curve of ~f'~.**

3. ~f''~ is the derivative of ~f'~: it is zero where curve A has a horizontal tangent, at ~0~. It is curve **C**: negative on $[-4\,;0]$ (where A goes down), positive on $[0\,;4]$ (where A goes up).

   Check: I read the **sign** of ~f''~, so I get the **convexity** of ~f~. ~f''<=0~ on $[-4\,;0]$: ~f~ is concave on $[-4\,;0]$; ~f''>=0~ on $[0\,;4]$: ~f~ is convex on $[0\,;4]$. This is what we see on ~C_f~: the curve bends downwards on $[-4\,;0]$, upwards on $[0\,;4]$, and crosses its tangent at the point of inflection $O(0\,;0)$.

For information: ~f(x)=x^3/4-3x~, ~f'(x)=(3x^2)/4-3~ (curve A), ~f''(x)=(3x)/2~ (curve C).
