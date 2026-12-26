We translate “neither a break nor a corner” into conditions on ~f~ and on ~f'~. The second derivative then gives the point of inflection, and the jolt felt by the passengers.

1.
   a. No break: the join starts at the end of track 1, the point $(0\,;0)$, and finishes at the start of track 2, the point $(40\,;4)$. So **~f(0)=0~ and ~f(40)=4~**. No corner: at these two points, the join has the same tangent line as the track, which is horizontal. So **~f'(0)=0~ and ~f'(40)=0~**.
   b. We have ~f'(x)=3a x^2+2b x+c~. The condition ~f(0)=0~ gives ~d=0~, and ~f'(0)=0~ gives ~c=0~. This leaves ~f(x)=a x^3+b x^2~.

      The condition ~f(40)=4~ reads ~64000a+1600b=4~. We divide by ~40~: **~1600a+40b=0.1~**.

      The condition ~f'(40)=0~ reads ~4800a+80b=0~. We divide by ~80~: **~60a+b=0~**.

   c. The second equation gives ~b=-60a~. We substitute into the first one:

      $$1600a-2400a=0.1$$

      So ~-800a=0.1~, hence $a=-\dfrac{1}{8000}$, then $b=\dfrac{60}{8000}$. Thus:

      $$f(x)=-\dfrac{x^3}{8000}+\dfrac{60x^2}{8000}$$

      So **$f(x)=\dfrac{x^2(60-x)}{8000}$**.

2.
   a. We differentiate $f(x)=\dfrac{60x^2-x^3}{8000}$:

      $$f'(x)=\dfrac{120x-3x^2}{8000}=\dfrac{3x(40-x)}{8000}$$

      For ~x~ in $[0\,;40]$, ~x>=0~ and ~40-x>=0~, so ~f'(x)>=0~: **~f~ is increasing on $[0\,;40]$**.

   b. We differentiate again:

      $$f''(x)=\dfrac{120-6x}{8000}=\dfrac{3(20-x)}{4000}$$

      So ~f''(x)>=0~ on $[0\,;20]$ and ~f''(x)<=0~ on $[20\,;40]$: **~f~ is convex on $[0\,;20]$ and concave on $[20\,;40]$**. The second derivative is zero and changes sign at ~20~, and only there. Moreover, $f(20)=\dfrac{400\times40}{8000}=2$. The unique point of inflection is **$I(20\,;2)$**, halfway between the two tracks.

   c. The gradient at the point with ~x~-coordinate ~x~ is ~f'(x)~. Since ~f''~ is positive on $[0\,;20]$ and negative on $[20\,;40]$, ~f'~ is increasing, then decreasing: it is greatest at ~20~. Now $f'(20)=\dfrac{3\times20\times20}{8000}=0.15$. **The gradient is greatest at the point of inflection ~I~, where it is equal to ~15~%.**
   d. The tangent line at ~I~ has equation ~y=0.15(x-20)+2~, that is **~y=0.15x-1~**. We calculate the difference:

      $$\begin{align*} f(x)-(0.15x-1) &= \dfrac{60x^2-x^3-1200x+8000}{8000} \\ &= -\dfrac{x^3-60x^2+1200x-8000}{8000} \end{align*}$$

      Now $(x-20)^3=x^3-60x^2+1200x-8000$. So **$f(x)-(0.15x-1)=-\dfrac{(x-20)^3}{8000}$**.

      This difference is positive if ~x<20~ and negative if ~x>20~: the curve is above its tangent line before ~I~, and below it after. **The curve crosses its tangent line at ~I~**, which confirms that ~I~ is a point of inflection.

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

3.
   a. The function ~y~ is the composition of $t\mapsto vt$, whose derivative is ~v~, followed by ~f~. So **$y'(t)=v\,f'(vt)$**. We differentiate $t\mapsto f'(vt)$ in the same way: **$y''(t)=v^2f''(vt)$**.
   b. At the start, $f''(0)=\dfrac{60}{4000}=0.015$; at the end, $f''(40)=-\dfrac{60}{4000}=-0.015$. With ~v^2=100~, the lateral acceleration is **~1.5~ m/s² at the start and ~-1.5~ m/s² at the end**.

      On tracks 1 and 2, the lateral position is constant: the lateral acceleration is **zero**. So it jumps suddenly from ~0~ to ~1.5~ at the start, and from ~-1.5~ to ~0~ at the end. **The passengers feel one jolt at the start and another at the end.**

   c. We have $f_L(0)=0$ and $f_L(L)=12-8=4$: there is no break. Moreover:

      $$f_L'(x)=\dfrac{24x}{L^2}-\dfrac{24x^2}{L^3}$$

      So $f_L'(0)=0$ and $f_L'(L)=\dfrac{24}{L}-\dfrac{24}{L}=0$: there is no corner. **The join is suitable.**

   d. We differentiate again:

      $$f_L''(x)=\dfrac{24}{L^2}-\dfrac{48x}{L^3}$$

      This is a decreasing linear function. It is equal to $\dfrac{24}{L^2}$ at ~0~ and $-\dfrac{24}{L^2}$ at ~L~. So, for every ~x~ in $[0\,;L]$:

      $$-\dfrac{24}{L^2}\leqslant f_L''(x)\leqslant\dfrac{24}{L^2}$$

      **So the greatest value of $\left|f_L''(x)\right|$ is $\dfrac{24}{L^2}$**, reached at both ends.

      With ~v=10~, the lateral acceleration is at most $\dfrac{2400}{L^2}$ in absolute value. Since ~L>0~, we have $\dfrac{2400}{L^2}\leqslant1$ if and only if $L\geqslant\sqrt{2400}$. Now $\sqrt{2400}\approx48.99$. **A length of ~49~ m is needed.**

4.
   a. Let ~p~ be the function defined by $p(s)=4\left(10s^3-15s^4+6s^5\right)$. Its derivative is:

      $$\begin{align*} p'(s) &= 4\left(30s^2-60s^3+30s^4\right) \\ &= 120s^2\left(1-2s+s^2\right) \\ &= 120s^2(1-s)^2 \end{align*}$$

      Now $g(x)=p\left(\dfrac{x}{40}\right)$. By composition, $g'(x)=\dfrac{1}{40}\times p'(s)$, so **$g'(x)=3s^2(1-s)^2$**.

      For ~x=0~, we have ~s=0~, so ~g(0)=0~ and ~g'(0)=0~. For ~x=40~, we have ~s=1~, so ~g(40)=4(10-15+6)=4~ and ~g'(40)=0~. **The four conditions are satisfied.**

   b. We expand: $3s^2(1-s)^2=3s^2-6s^3+3s^4$. We differentiate with respect to ~s~, then multiply by $\dfrac{1}{40}$, as in the previous question:

      $$\begin{align*} g''(x) &= \dfrac{1}{40}\left(6s-18s^2+12s^3\right) \\ &= \dfrac{3}{20}s\left(1-3s+2s^2\right) \end{align*}$$

      Now ~(1-s)(1-2s)=1-3s+2s^2~. So **$g''(x)=\dfrac{3}{20}s(1-s)(1-2s)$**.

      For ~s=0~ and for ~s=1~, we find ~g''(0)=0~ and ~g''(40)=0~. The lateral acceleration is zero at the start and at the end, as on the tracks: there is no jump any more. **The jolt has disappeared.**

      For ~0<s<1~, ~g''(x)~ has the sign of ~1-2s~: positive if $s<\dfrac{1}{2}$, negative if $s>\dfrac{1}{2}$. So the second derivative changes sign for $s=\dfrac{1}{2}$, that is ~x=20~. Moreover:

      $$g(20)=4\left(\dfrac{10}{8}-\dfrac{15}{16}+\dfrac{6}{32}\right)=2$$

      **The point of inflection is still $I(20\,;2)$.**

   c. We have $q'(s)=1-6s+6s^2$. Its discriminant is ~36-24=12~ and its roots are:

      $$s_1=\dfrac{3-\sqrt{3}}{6}\text{ and }s_2=\dfrac{3+\sqrt{3}}{6}$$

      Both numbers are in $[0\,;1]$. Since ~6>0~, $q'$ is negative between its roots and positive outside them. So **~q~ is increasing on $[0\,;s_1]$, decreasing on $[s_1\,;s_2]$ and increasing on $[s_2\,;1]$**.

      We calculate ~q(s_1)~ with the factorised form ~q(s)=s(1-s)(1-2s)~. We have $1-s_1=s_2$ and $1-2s_1=\dfrac{\sqrt{3}}{3}$. Moreover:

      $$s_1\times s_2=\dfrac{(3-\sqrt{3})(3+\sqrt{3})}{36}=\dfrac{1}{6}$$

      So $q(s_1)=\dfrac{1}{6}\times\dfrac{\sqrt{3}}{3}=\dfrac{\sqrt{3}}{18}$. Similarly, $1-s_2=s_1$ and $1-2s_2=-\dfrac{\sqrt{3}}{3}$, so $q(s_2)=-\dfrac{\sqrt{3}}{18}$. Finally, ~q(0)=q(1)=0~.

      So the greatest value of $\left|q(s)\right|$ on $[0\,;1]$ is $\dfrac{\sqrt{3}}{18}$. Since $g''(x)=\dfrac{3}{20}q(s)$, **the greatest value of $\left|g''(x)\right|$ is $\dfrac{3}{20}\times\dfrac{\sqrt{3}}{18}=\dfrac{\sqrt{3}}{120}\approx0.0144$**.

      For ~f~, the greatest value is ~0.015~, reached at the ends. **The join ~g~ removes the jolt, and its maximum lateral acceleration is even slightly lower.** In return, its gradient at ~I~ is greater: $g'(20)=\dfrac{3}{16}=0.1875$ instead of ~0.15~.
