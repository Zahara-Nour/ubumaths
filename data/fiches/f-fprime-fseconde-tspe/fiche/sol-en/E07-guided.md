The curve given is that of ~f''~: on it we read the **sign** of ~f''~, which gives the variations of ~f'~ and the convexity of ~f~. It says nothing about the sign of ~f'~, so nothing about the variations of ~f~.

1. The curve of ~f''~ crosses the ~x~-axis at ~-1~ and at ~2~; it is above the axis on $[-3\,;-1]$ and on $[2\,;4]$, below it on $[-1\,;2]$. I read the sign of ~f''~, so I get the convexity of ~f~: ~f~ is **convex on $[-3\,;-1]$ and on $[2\,;4]$**, **concave on $[-1\,;2]$**.

2. ~f''~ is zero and changes sign at ~-1~ and at ~2~: the curve of ~f~ has two **points of inflection, with ~x~-coordinates ~-1~ and ~2~**.

3. The sign of ~f''~ gives the variations of ~f'~:

   ```variation
   variable: x
   domain: -3, -1, 2, 4

   sign: f''(x)
     -3,-1: +
     -1: z
     -1,2: -
     2: z
     2,4: +

   variation: f'(x)
     -3: f'(-3), bottom
     -1: f'(-1), top
     2: f'(2), bottom
     4: f'(4), top
   ```

   ~f'~ is increasing on $[-3\,;-1]$, decreasing on $[-1\,;2]$, increasing on $[2\,;4]$. It has a **local maximum at ~-1~** and a **local minimum at ~2~**.

4.
   a. **No.** The variations of ~f~ are read from the **sign** of ~f'~. The curve of ~f''~ gives the variations of ~f'~, not its sign: we do not know whether ~f'~ is above or below the axis. Trap: you cannot skip two levels.
   b. We differentiate twice:

      $$\begin{align*} g'(x) &= \frac{x^3}{3}-\frac{x^2}{2}-2x \\ g''(x) &= x^2-x-2=(x+1)(x-2) \end{align*}$$

      ~h(x)=g(x)+20x~, so ~h'(x)=g'(x)+20~ and ~h''(x)=g''(x)~: a linear term disappears when differentiating twice. The two functions have **the same second derivative**, the one drawn.

      Yet ~g'(1)=1/3-1/2-2=-13/6<0~: ~g~ is decreasing around ~1~; and ~h'(1)=-13/6+20=107/6>0~: ~h~ is increasing around ~1~. Two functions with the same curve of ~f''~ can have different variations: the curve of ~f''~ alone does not give the variations of ~f~.
