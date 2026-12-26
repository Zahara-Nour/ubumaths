The shortest path is not the quickest: it is better to run a little further, because running is faster than swimming. We express the journey time in terms of ~x~, then look for where its derivative changes sign.

1. Let ~x~ and ~x+h~ be two numbers in the interval, with $h\neq0$. Since ~u~ is strictly positive, $\sqrt{u(x+h)}+\sqrt{u(x)}$ is not zero. We multiply by this number and use $\left(\sqrt{A}-\sqrt{B}\right)\left(\sqrt{A}+\sqrt{B}\right)=A-B$:

   $$\begin{align*} &\dfrac{\sqrt{u(x+h)}-\sqrt{u(x)}}{h} \\ &=\dfrac{u(x+h)-u(x)}{h}\times\dfrac{1}{\sqrt{u(x+h)}+\sqrt{u(x)}} \end{align*}$$

   As ~h~ gets close to ~0~, the first factor gets close to ~u'(x)~ and the second to $\dfrac{1}{2\sqrt{u(x)}}$. So $\sqrt{u}$ is differentiable and $\left(\sqrt{u}\right)'=\dfrac{u'}{2\sqrt{u}}$.

2. Triangles $MHE$ and $NKE$ are right-angled at $H$ and at $K$. By Pythagoras' theorem, $ME=\sqrt{x^2+100}$ and $EN=\sqrt{(39-x)^2+1296}$. Each time is the distance divided by the speed:

   $$t(x)=\dfrac{\sqrt{x^2+100}}{4.8}+\dfrac{\sqrt{(39-x)^2+1296}}{2}$$

   **Straight line.** If $E$ lies on $[MN]$, triangles $MHE$ and $NKE$ are similar: $\dfrac{x}{39-x}=\dfrac{10}{36}$, so ~46x=390~ and $x=\dfrac{390}{46}\approx8.48$. The journey time is $t\left(\dfrac{390}{46}\right)\approx26.33$, that is, about **~26.33~ s**.

   **Shortest swim.** We have ~x=39~ and $t(39)=\dfrac{\sqrt{1621}}{4.8}+18\approx26.39$, that is, about **~26.39~ s**.

3. **Derivative.** We have ~(39-x)^2+1296=x^2-78x+2817~, whose derivative is ~2x-78=-2(39-x)~. Both expressions under the square roots are strictly positive, so:

   $$t'(x)=\dfrac{x}{4.8\sqrt{x^2+100}}-\dfrac{39-x}{2\sqrt{(39-x)^2+1296}}$$

   Since $\sqrt{24^2+100}=26$ and $\sqrt{15^2+1296}=39$:

   $$t'(24)=\dfrac{24}{4.8\times26}-\dfrac{15}{2\times39}=\dfrac{5}{26}-\dfrac{5}{26}=0$$

   **Variation of $t'$.** For ~x>0~, $x=\sqrt{x^2}$, so $\dfrac{x}{\sqrt{x^2+100}}=\sqrt{\dfrac{x^2}{x^2+100}}=\dfrac{1}{\sqrt{1+\dfrac{100}{x^2}}}$. As ~x~ increases, $\dfrac{100}{x^2}$ decreases, so this quotient increases. It equals ~0~ at ~0~ and is strictly positive after that: it is strictly increasing on $[0\,;39]$.

   With ~d=39-x~, the second quotient can be written $\dfrac{d}{\sqrt{d^2+1296}}$. For the same reason, it increases with ~d~. But ~d~ decreases as ~x~ increases, so this quotient decreases as ~x~ increases.

   The first term of $t'(x)$ increases and we subtract from it a term that decreases: $t'$ is **strictly increasing** on $[0\,;39]$. Since $t'(24)=0$, we obtain the sign of $t'(x)$:

   ```variation
   variable: x
   domain: 0, 24, 39

   sign: t'(x)
     0,24: -
     24: z
     24,39: +

   variation: t(x)
     0: t(0), top
     24: 299/12, bottom
     39: t(39), top
   ```

   $$t(24)=\dfrac{26}{4.8}+\dfrac{39}{2}=\dfrac{299}{12}\approx24.92$$

   **The lifeguard should enter the water ~24~ m from $H$; the journey then takes about ~24.92~ s.**

4. The perpendicular to the shoreline through $E$ is parallel to $(MH)$ and to $(NK)$, so the alternate angles are equal: ~i~ is also the angle at vertex $M$ of the right-angled triangle $MHE$, and ~r~ the angle at vertex $N$ of the right-angled triangle $NKE$. So:

   $$\begin{align*} \sin i &= \dfrac{x}{\sqrt{x^2+100}} \\ \sin r &= \dfrac{39-x}{\sqrt{(39-x)^2+1296}} \end{align*}$$

   Hence $t'(x)=\dfrac{\sin i}{v_1}-\dfrac{\sin r}{v_2}$, and $t'(x)=0$ is equivalent to $\dfrac{\sin i}{v_1}=\dfrac{\sin r}{v_2}$. For ~x=39~, $\sin r=0$ and $\sin i\neq0$: neither equality is possible. Otherwise, we can divide by $\sin r$:

   $$\dfrac{\sin i}{\sin r}=\dfrac{v_1}{v_2}$$

   For light, $\sin r\approx\dfrac{\sin30^\circ}{1.33}\approx0.376$. With a calculator, **$r\approx22^\circ$**: on entering the water, the ray bends towards the perpendicular to the surface.
