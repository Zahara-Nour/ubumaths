We express the angle at which the drop is seen in terms of the angle of incidence, then look for its maximum. Near a maximum, a function varies very little: many rays leave in almost the same direction, and that is where the drop shines.

1.
   a. The points $A$, $B$ and $C$ are on the circle, so $OA=OB=OC$: the triangles $OAB$ and $OBC$ are isosceles, with apex $O$. In an isosceles triangle, the base angles are equal.

      In $OAB$, the angle at $A$ is $r$, so the angle at $B$ is too. Reflection gives the same angle $r$ between $[BO]$ and $[BC]$. In $OBC$, the angle at $B$ is $r$, so the angle at $C$ is too.

   b. At $A$, the line $(OA)$ makes the angle $i$ with the old direction and the angle $r$ with the new one, on the same side. The deviation is the difference, $i-r$.

      At $B$, the angle between $[BA]$ and $[BC]$ is $2r$. The extension of $[AB]$ makes a straight angle with $[BA]$, so the deviation is $\pi-2r$.

      At $C$, the angle is $r$ in the water and $i$ in the air: the deviation is $i-r$ again.

   c. We add the three deviations:

      $$\begin{align*} D &= (i-r)+(\pi-2r)+(i-r) \\ &= \pi+2i-4r \end{align*}$$

2.
   a. For $i=30^\circ$, $\sin(r)=\dfrac{3}{4}\times\dfrac{1}{2}=0.375$, so $r\approx22.02^\circ$ and $\phi\approx4\times22.02-60\approx28.1^\circ$.

      For $i=60^\circ$, $\sin(r)=\dfrac{3}{4}\times\dfrac{\sqrt{3}}{2}\approx0.6495$, so $r\approx40.51^\circ$ and $\phi\approx4\times40.51-120\approx42.0^\circ$.

      | $i$ | $r$ | $\phi$ |
      | --- | --- | --- |
      | $30$ | $22.0$ | $28.1$ |
      | $60$ | $40.5$ | $42.0$ |

   b. In the table, $\phi$ increases, then decreases. It seems never to exceed **about $42^\circ$**, for $i$ close to $60^\circ$.

3.
   a. On the left, we differentiate a composite function: the derivative of $\sin(r(i))$ is $r'(i)\cos(r(i))$. The equality is true for every $i$, so the two derivatives are equal:

      $$r'(i)\cos(r(i))=\dfrac{3}{4}\cos(i)$$

      As $r(i)$ is in $\left[0\,;\dfrac{\pi}{2}\right[$, its cosine is strictly positive. We can divide:

      $$r'(i)=\dfrac{3\cos(i)}{4\cos(r(i))}$$

   b. We have $\phi'(i)=4r'(i)-2$, so:

      $$\phi'(i)=\dfrac{3\cos(i)}{\cos(r(i))}-2$$

      Thus $\phi'(i)\geqslant0$ is equivalent to $\dfrac{3\cos(i)}{\cos(r(i))}\geqslant2$. We multiply by $\cos(r(i))$, which is strictly positive: this is equivalent to $3\cos(i)\geqslant2\cos(r(i))$.

   c. We use $\cos^2+\sin^2=1$ twice:

      $$\begin{align*} \cos^2(r(i)) &= 1-\sin^2(r(i)) \\ &= 1-\dfrac{9}{16}\sin^2(i) \\ &= 1-\dfrac{9}{16}\left(1-\cos^2(i)\right) \\ &= \dfrac{7}{16}+\dfrac{9}{16}\cos^2(i) \end{align*}$$

      Both sides of $3\cos(i)\geqslant2\cos(r(i))$ are positive. Squaring therefore gives an equivalent inequality:

      $$\begin{align*} 9\cos^2(i) &\geqslant 4\cos^2(r(i)) \\ 9\cos^2(i) &\geqslant \dfrac{7}{4}+\dfrac{9}{4}\cos^2(i) \\ \dfrac{27}{4}\cos^2(i) &\geqslant \dfrac{7}{4} \end{align*}$$

      So $\phi'(i)\geqslant0$ is equivalent to $\cos^2(i)\geqslant\dfrac{7}{27}$.

4.
   a. On $\left[0\,;\dfrac{\pi}{2}\right[$, cosine is positive: the condition can be written $\cos(i)\geqslant\sqrt{\dfrac{7}{27}}$. There, cosine is continuous and strictly decreasing, from $1$ towards $0$. So there is a unique angle $i_0$ such that $\cos(i_0)=\sqrt{\dfrac{7}{27}}\approx0.509$. The condition is equivalent to $i\leqslant i_0$.

      The function $\phi$ is increasing on $[0\,;i_0]$, then decreasing: it has **a maximum, reached only at $i_0$**.

      ```variation
      variable: i
      domain: 0, i_0, \frac{\pi}{2}

      sign: \phi'(i)
        0,i_0: +
        i_0: z
        i_0,\frac{\pi}{2}: -

      variation: \phi(i)
        0: 0, bottom
        i_0: \phi(i_0), top
        \frac{\pi}{2}: , bottom
      ```

      In degrees, $i_0\approx59.39$, then $\sin(r(i_0))=\dfrac{3}{4}\sin(i_0)$ gives $r(i_0)\approx40.20$. So $\phi(i_0)=4r(i_0)-2i_0\approx42.03$. To one decimal place: **$i_0\approx59.4^\circ$, $r(i_0)\approx40.2^\circ$ and $\phi(i_0)\approx42.0^\circ$**.

   b. For $i=55^\circ$, $\phi\approx41.6^\circ$; for $i=65^\circ$, $\phi\approx41.3^\circ$. Between the two, $\phi$ goes up to $42.03^\circ$. It stays between $41.29^\circ$ and $42.03^\circ$: it varies by **less than one degree**. When $i$ goes from $10^\circ$ to $20^\circ$, $\phi$ goes from $9.9^\circ$ to $19.5^\circ$: it varies by almost $10^\circ$.

      Near $i_0$, the derivative of $\phi$ is close to $0$. Rays that entered at different angles therefore leave in almost the same direction. Their light adds up: the drop shines **at the angle of $42^\circ$**. Elsewhere, the light is spread out.

5.
   a. Differentiating $\sin(r(i))=\dfrac{1}{n}\sin(i)$ as in question 3) a), we get:

      $$r'(i)=\dfrac{\cos(i)}{n\cos(r(i))}$$

      So $\phi'(i)=\dfrac{4\cos(i)}{n\cos(r(i))}-2$. At $i_0$, this derivative is zero, hence $2\cos(i_0)=n\cos(r(i_0))$. We square, then use $n^2\sin^2(r(i_0))=\sin^2(i_0)$:

      $$\begin{align*} 4\cos^2(i_0) &= n^2\cos^2(r(i_0)) \\ &= n^2-n^2\sin^2(r(i_0)) \\ &= n^2-\sin^2(i_0) \\ &= n^2-1+\cos^2(i_0) \end{align*}$$

      So $3\cos^2(i_0)=n^2-1$, and **$\cos^2(i_0)=\dfrac{n^2-1}{3}$**. For $n=\dfrac{4}{3}$, we find $\dfrac{7}{27}$ again.

   b. We calculate $i_0$ with this formula, then $r(i_0)$ and $\phi(i_0)=4r(i_0)-2i_0$, in degrees.

      | Colour | $i_0$ | $r(i_0)$ | $\phi(i_0)$ |
      | --- | --- | --- | --- |
      | Red | $59.53$ | $40.36$ | $42.4$ |
      | Violet | $58.83$ | $39.58$ | $40.6$ |

      Red is seen at the greatest angle: it is **on the outside** of the rainbow, and violet on the inside. The rainbow is about $42.37-40.65\approx1.7$ degrees wide.

6.
   a. The directions that make an angle of $42^\circ$ with a fixed direction form a cone whose vertex is the eye. So we see **a circle**, centred on the direction opposite to the Sun. The ground hides part of it: an arc remains.

      The Sun is at the height $s$ above the horizon, so the opposite direction points $s$ degrees **below** the horizon. The top of the rainbow is $42^\circ$ above this direction, so at the height **$42^\circ-s$**. From the ground, a rainbow can be seen only if **$s<42^\circ$**: there is no rainbow when the Sun is high.

   b. One more reflection adds a deviation of $\pi-2r$:

      $$\pi+2i-4r+(\pi-2r)=2\pi+2i-6r$$

      We differentiate $\psi$ with the expression for $r'(i)$:

      $$\psi'(i)=2-6r'(i)=2-\dfrac{9\cos(i)}{2\cos(r(i))}$$

      As $\cos(r(i))>0$, $\psi'(i)\geqslant0$ is equivalent to $4\cos(r(i))\geqslant9\cos(i)$. Both sides are positive: we square, and use the expression for $\cos^2(r(i))$ from question 3) c).

      $$\begin{align*} 16\cos^2(r(i)) &\geqslant 81\cos^2(i) \\ 7+9\cos^2(i) &\geqslant 81\cos^2(i) \\ \dfrac{7}{72} &\geqslant \cos^2(i) \end{align*}$$

      Cosine is decreasing. So $\psi$ is decreasing as long as $\cos^2(i)>\dfrac{7}{72}$, then increasing: it is **minimal when $\cos^2(i)=\dfrac{7}{72}$**.

      We find $i\approx71.83^\circ$ and $r(i)\approx45.45^\circ$. In degrees, $\psi=180+2i-6r\approx$ **$51.0^\circ$**.

   c. The rays reflected once are seen at an angle of at most $42^\circ$. The rays reflected twice are seen at an angle of at least $51^\circ$. Between $42^\circ$ and $51^\circ$, the drops send **none** of these rays towards the observer: the sky looks darker there.
