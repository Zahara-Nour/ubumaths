The shortest path is not the quickest: it is better to run a little further, because running is faster than swimming. We express the journey time in terms of ~x~, then look for where its derivative changes sign.

1.
   a. The product $\left(\sqrt{A}-\sqrt{B}\right)\left(\sqrt{A}+\sqrt{B}\right)$ equals ~A-B~. With $A=u(x+h)$ and $B=u(x)$, the numerator becomes ~u(x+h)-u(x)~:

      $$\begin{align*} &\dfrac{\sqrt{u(x+h)}-\sqrt{u(x)}}{h} \\ &=\dfrac{u(x+h)-u(x)}{h\left(\sqrt{u(x+h)}+\sqrt{u(x)}\right)} \\ &=\dfrac{u(x+h)-u(x)}{h}\times\dfrac{1}{\sqrt{u(x+h)}+\sqrt{u(x)}} \end{align*}$$

      The number we multiply by is not zero, because ~u~ is strictly positive.

   b. As ~h~ gets close to ~0~, the first factor is the rate of change of ~u~: it gets close to ~u'(x)~. The second gets close to $\dfrac{1}{\sqrt{u(x)}+\sqrt{u(x)}}=\dfrac{1}{2\sqrt{u(x)}}$. So the rate of change of $\sqrt{u}$ gets close to the product of these two numbers:

      $$\left(\sqrt{u}\right)'(x)=\dfrac{u'(x)}{2\sqrt{u(x)}}$$

   c. Here ~u(x)=x^2+1~. Since ~x^2>=0~, we have ~u(x)>=1~, so ~u~ is strictly positive. Moreover ~u'(x)=2x~, so:

      $$f'(x)=\dfrac{2x}{2\sqrt{x^2+1}}=\dfrac{x}{\sqrt{x^2+1}}$$

2.
   a. Triangle $MHE$ is right-angled at $H$, with $MH=10$ and $HE=x$. Triangle $NKE$ is right-angled at $K$, with $NK=36$ and $KE=39-x$. By Pythagoras' theorem, and since ~36^2=1296~:

      $$\begin{align*} ME &= \sqrt{x^2+100} \\ EN &= \sqrt{(39-x)^2+1296} \end{align*}$$

   b. A time is the distance divided by the speed. We add the running time, $\dfrac{ME}{4.8}$, and the swimming time, $\dfrac{EN}{2}$: this gives the required formula.

   c. $$\begin{align*} t(39) &= \dfrac{\sqrt{1621}}{4.8}+\dfrac{\sqrt{1296}}{2} \\ &\approx 8.39+18 \\ &\approx 26.39 \end{align*}$$

      The journey takes about **~26.39~ s**.

   d. The sides of the two similar triangles are proportional: $\dfrac{HE}{KE}=\dfrac{MH}{NK}$, that is, $\dfrac{x}{39-x}=\dfrac{10}{36}$. So ~36x=390-10x~, then ~46x=390~ and $x=\dfrac{390}{46}\approx8.48$.

      With a calculator, $t\left(\dfrac{390}{46}\right)\approx26.33$: the straight-line path takes about **~26.33~ s**.

3.
   a. Let ~v(x)=(39-x)^2+1296~. We expand, then differentiate:

      $$\begin{align*} v(x) &= x^2-78x+2817 \\ v'(x) &= 2x-78=-2(39-x) \end{align*}$$

      The functions ~x^2+100~ and ~v~ are strictly positive, so we can apply the property to their square roots. The derivative of the first is $\dfrac{x}{\sqrt{x^2+100}}$ and that of the second is:

      $$\dfrac{v'(x)}{2\sqrt{v(x)}}=-\dfrac{39-x}{\sqrt{(39-x)^2+1296}}$$

      We divide the first by ~4.8~ and the second by ~2~, then add: this gives the expression for $t'(x)$.

   b. For ~x>0~, we have $x=\sqrt{x^2}$, so:

      $$\begin{align*} \dfrac{\sqrt{x^2+100}}{x} &= \sqrt{\dfrac{x^2+100}{x^2}} \\ &= \sqrt{1+\dfrac{100}{x^2}} \end{align*}$$

      Taking reciprocals gives the required equality. As ~x~ increases, $\dfrac{100}{x^2}$ decreases, so $\sqrt{1+\dfrac{100}{x^2}}$ decreases, and its reciprocal **increases**. At ~x=0~, the quotient equals ~0~; after that it is strictly positive. So it is strictly increasing on $[0\,;39]$.

   c. Let ~d=39-x~. The quotient can be written $\dfrac{d}{\sqrt{d^2+1296}}$, which equals $\dfrac{1}{\sqrt{1+\dfrac{1296}{d^2}}}$ for ~d>0~. As in the previous question, it increases as ~d~ increases. But ~d~ decreases as ~x~ increases, so the quotient **decreases** as ~x~ increases.

      In $t'(x)$, the first term increases, and we subtract from it a term that decreases. So $t'$ is **strictly increasing** on $[0\,;39]$.

   d. We have $\sqrt{24^2+100}=\sqrt{676}=26$ and $\sqrt{15^2+1296}=\sqrt{1521}=39$. So:

      $$\begin{align*} t'(24) &= \dfrac{24}{4.8\times26}-\dfrac{15}{2\times39} \\ &= \dfrac{5}{26}-\dfrac{5}{26}=0 \end{align*}$$

      Since $t'$ is strictly increasing, $t'(x)<0$ before ~24~ and $t'(x)>0$ after it.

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

      **The lifeguard should enter the water ~24~ m from $H$; the journey then takes about ~24.92~ s.** This is about ~1.4~ s quicker than the straight line.

4.
   a. The perpendicular to the shoreline through $E$ is parallel to $(MH)$ and to $(NK)$. So the alternate angles are equal: ~i~ is also the angle at vertex $M$ of triangle $MHE$, and ~r~ is the angle at vertex $N$ of triangle $NKE$. In these right-angled triangles, the sine is the opposite side divided by the hypotenuse:

      $$\begin{align*} \sin i &= \dfrac{HE}{ME}=\dfrac{x}{\sqrt{x^2+100}} \\ \sin r &= \dfrac{KE}{EN}=\dfrac{39-x}{\sqrt{(39-x)^2+1296}} \end{align*}$$

   b. From questions 3) a) and 4) a), $t'(x)=\dfrac{\sin i}{v_1}-\dfrac{\sin r}{v_2}$. So $t'(x)=0$ is equivalent to $\dfrac{\sin i}{v_1}=\dfrac{\sin r}{v_2}$. If ~x=39~, then $\sin r=0$ but $\sin i\neq0$: neither equality is possible. Otherwise $\sin r\neq0$, and multiplying by $v_1$ and dividing by $\sin r$ gives:

      $$\dfrac{\sin i}{\sin r}=\dfrac{v_1}{v_2}$$

      For ~x=24~, $\sin i=\dfrac{24}{26}=\dfrac{12}{13}$ and $\sin r=\dfrac{15}{39}=\dfrac{5}{13}$. The quotient equals $\dfrac{12}{5}=2.4$, and $\dfrac{v_1}{v_2}=\dfrac{4.8}{2}=2.4$: the equality holds.

   c. The equality gives $\sin r\approx\dfrac{\sin30^\circ}{1.33}=\dfrac{0.5}{1.33}\approx0.376$. With a calculator, $r\approx22^\circ$. On entering the water, the ray of light **bends towards the perpendicular** to the surface.
