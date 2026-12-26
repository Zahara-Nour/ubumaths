We translate “neither a break nor a corner” into four conditions on ~f~ and on ~f'~. The second derivative then gives the point of inflection, and the jolt felt by the passengers.

1. With no break, the join goes from the point $(0\,;0)$ to the point $(40\,;4)$: ~f(0)=0~ and ~f(40)=4~. With no corner, it has at these points the same tangent line as the tracks, which are horizontal: ~f'(0)=0~ and ~f'(40)=0~.

   We have ~f'(x)=3a x^2+2b x+c~. The conditions at ~0~ give ~d=0~ and ~c=0~. The conditions at ~40~ then read:

   $$\begin{cases} 64000a+1600b=4 \\ 4800a+80b=0 \end{cases}$$

   The second equation gives ~b=-60a~. The first one becomes ~64000a-96000a=4~, so $a=-\dfrac{4}{32000}=-\dfrac{1}{8000}$, then $b=\dfrac{60}{8000}$. There is only one solution, and it satisfies the four conditions: **the only suitable function is $f(x)=\dfrac{60x^2-x^3}{8000}=\dfrac{x^2(60-x)}{8000}$**.

2. We differentiate twice:

   $$\begin{align*} f'(x) &= \dfrac{120x-3x^2}{8000}=\dfrac{3x(40-x)}{8000} \\ f''(x) &= \dfrac{120-6x}{8000}=\dfrac{3(20-x)}{4000} \end{align*}$$

   So ~f''~ is positive on $[0\,;20]$ and negative on $[20\,;40]$: **~f~ is convex on $[0\,;20]$ and concave on $[20\,;40]$**. Since ~f''~ is zero and changes sign at ~20~, and only there, and since $f(20)=\dfrac{400\times40}{8000}=2$, the point of inflection is **$I(20\,;2)$**.

   The gradient is ~f'(x)~. From the sign of ~f''~, ~f'~ is increasing on $[0\,;20]$, then decreasing on $[20\,;40]$. Its maximum is ~f'(20)=0.15~: **the gradient is greatest at ~I~, where it is equal to ~15~%**.

   The tangent line at ~I~ has equation ~y=0.15(x-20)+2~, that is ~y=0.15x-1~. Now:

   $$\begin{align*} f(x)-(0.15x-1) &= \dfrac{60x^2-x^3-1200x+8000}{8000} \\ &= -\dfrac{(x-20)^3}{8000} \end{align*}$$

   This difference is positive if ~x<20~ and negative if ~x>20~: **the curve goes from above to below its tangent line at ~I~, so it crosses it**.

   ```courbe
   x: -20 ; 60
   y: -1 ; 5
   grille: 10 ; 1
   u(x) = 0 sur [-20 ; 0]   bleu
   w(x) = 4 sur [40 ; 60]   bleu
   f(x) = x^2*(60-x)/8000 sur [0 ; 40]   orange
   h(x) = 0.15*x-1   gris pointillé
   points: I(20 ; 2)
   taille: grande
   description: The join, in orange, links the end of track 1 to the start of track 2, in blue. It is tangent to both tracks. Its tangent line at the point of inflection I(20 ; 2), dashed in grey, is below the curve before I and above it after I. The two axes do not have the same scale.
   ```

3. The function $y$ is the composition of $t\mapsto10t$, whose derivative is ~10~, followed by ~f~. So $y'(t)=10f'(10t)$, then $y''(t)=100f''(10t)$.

   At the start, ~x=0~ and ~f''(0)=0.015~; at the end, ~x=40~ and ~f''(40)=-0.015~. **The lateral acceleration is ~1.5~ m/s² at the start and ~-1.5~ m/s² at the end.** On both tracks, the lateral position is constant, so the lateral acceleration is zero. **At each end of the join, it jumps suddenly between ~0~ and a non-zero value: this is the jolt.**

4. **The conditions.** Let $p(s)=4\left(10s^3-15s^4+6s^5\right)$. Then $g(x)=p\left(\dfrac{x}{40}\right)$ and, by composition, $g'(x)=\dfrac{1}{40}p'(s)$. So:

   $$\begin{align*} g'(x) &= \dfrac{4}{40}\left(30s^2-60s^3+30s^4\right) \\ &= 3s^2(1-s)^2 \end{align*}$$

   For ~x=0~, we have ~s=0~, so ~g(0)=0~ and ~g'(0)=0~. For ~x=40~, we have ~s=1~, so ~g(40)=4(10-15+6)=4~ and ~g'(40)=0~. **The join is suitable.**

   **The jolt.** We differentiate $3s^2-6s^3+3s^4$ in the same way:

   $$\begin{align*} g''(x) &= \dfrac{1}{40}\left(6s-18s^2+12s^3\right) \\ &= \dfrac{3}{20}\left(s-3s^2+2s^3\right) \end{align*}$$

   For ~s=0~ and for ~s=1~, we find ~0~: the lateral acceleration is zero at the start and at the end, as on the tracks. **The jolt has disappeared.**

   **The maximum.** We study ~q(s)=s-3s^2+2s^3~ on $[0\,;1]$. Its derivative $q'(s)=1-6s+6s^2$ has discriminant ~12~ and roots:

   $$s_1=\dfrac{3-\sqrt{3}}{6}\text{ and }s_2=\dfrac{3+\sqrt{3}}{6}$$

   It is negative between its roots and positive outside them. So ~q~ is increasing on $[0\,;s_1]$, decreasing on $[s_1\,;s_2]$ and increasing on $[s_2\,;1]$. We have ~q(0)=q(1)=0~.

   To calculate the other two values, we factorise: ~q(s)=s(1-s)(1-2s)~. Now $1-s_1=s_2$, $s_1\times s_2=\dfrac{9-3}{36}=\dfrac{1}{6}$ and $1-2s_1=\dfrac{\sqrt{3}}{3}$. So $q(s_1)=\dfrac{\sqrt{3}}{18}$ and, similarly, $q(s_2)=-\dfrac{\sqrt{3}}{18}$.

   So the greatest value of $\left|g''(x)\right|$ is $\dfrac{3}{20}\times\dfrac{\sqrt{3}}{18}=\dfrac{\sqrt{3}}{120}\approx0.0144$. For ~f~, the linear function ~f''~ decreases from ~0.015~ to ~-0.015~: the greatest value of $\left|f''(x)\right|$ is ~0.015~.

   Multiplying by ~100~, the maximum lateral acceleration is about ~1.44~ m/s² with ~g~, compared with ~1.5~ m/s² with ~f~. **No, it is not greater: it is even slightly lower, and the jolt has disappeared.**
