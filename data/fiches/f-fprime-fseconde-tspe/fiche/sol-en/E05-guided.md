The curve given is that of ~f'~: on it we read the **sign** of ~f'~ (position relative to the axis), which gives the variations of ~f~, and the **variations** of ~f'~ (the curve goes up or down), which give the convexity of ~f~.

1. The curve of ~f'~ crosses the ~x~-axis at ~-1~ and at ~3~; it is above the axis on $[-2\,;-1]$ and on $[3\,;4]$, below it on $[-1\,;3]$. I read the sign of ~f'~, so I get the variations of ~f~:

   ```variation
   variable: x
   domain: -2, -1, 3, 4

   sign: f'(x)
     -2,-1: +
     -1: z
     -1,3: -
     3: z
     3,4: +

   variation: f(x)
     -2: f(-2), bottom
     -1: f(-1), top
     3: f(3), bottom
     4: f(4), top
   ```

   ~f~ is increasing on $[-2\,;-1]$, decreasing on $[-1\,;3]$, increasing on $[3\,;4]$.

2. ~f'~ is zero and changes sign at ~-1~ (from positive to negative): ~f~ has a **local maximum at ~-1~**. ~f'~ is zero and changes sign at ~3~ (from negative to positive): ~f~ has a **local minimum at ~3~**.

3. Now I read the **variations** of ~f'~: the curve of ~f'~ goes down on $[-2\,;1]$ and up on $[1\,;4]$ (its lowest point is $(1\,;-4)$). So ~f'~ is decreasing on $[-2\,;1]$ and increasing on $[1\,;4]$.

   The variations of ~f'~ give the **convexity** of ~f~: ~f~ is **concave on $[-2\,;1]$** and **convex on $[1\,;4]$**. ~f'~ has a minimum at ~1~: the curve of ~f~ has a **point of inflection with ~x~-coordinate ~1~**.

4. ~f''~ is the derivative of ~f'~: its sign is read from the variations of ~f'~. ~f''(x)<=0~ on $[-2\,;1]$, ~f''(1)=0~, ~f''(x)>=0~ on $[1\,;4]$.

   ```variation
   variable: x
   domain: -2, 1, 4

   sign: f''(x)
     -2,1: -
     1: z
     1,4: +
   ```

5. The gradient of the tangent at the point with ~x~-coordinate ~0~ is the derivative ~f'(0)~: it is a **value** of ~f'~, read on its curve, which passes through $(0\,;-3)$. So ~f'(0)=-3~.

6. The student reads the curve of ~f'~ as if it were the curve of ~f~. The curve going down on $[-2\,;1]$ means that ~f'~ is decreasing, so that ~f~ is **concave** on $[-2\,;1]$. The variations of ~f~ are read from the **sign** of ~f'~: on $[-2\,;-1]$, ~f'~ is positive, so ~f~ is **increasing** on $[-2\,;-1]$; it only decreases on $[-1\,;3]$.

For information: ~f'(x)=x^2-2x-3=(x+1)(x-3)~ and ~f''(x)=2x-2~.
