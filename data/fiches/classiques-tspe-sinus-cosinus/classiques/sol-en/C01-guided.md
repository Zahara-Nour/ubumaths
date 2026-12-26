We write the area in terms of the angle, then study the sign of its derivative.

1.
   a. Each side is the hypotenuse, of length ~10~, of a right-angled triangle with an angle ~\theta~. So the height is **$10\sin\theta$**. Each triangle adds $10\cos\theta$ to the width of the base: the width of the opening is **$10+20\cos\theta$**.
   b. The cross-section is made of a rectangle, with sides ~10~ and $10\sin\theta$, and of two right-angled triangles, whose perpendicular sides are $10\cos\theta$ and $10\sin\theta$. So:

      $$\begin{align*} A(\theta) &= 10\times10\sin\theta+2\times\dfrac{10\cos\theta\times10\sin\theta}{2} \\ &= 100\sin\theta+100\sin\theta\cos\theta \\ &= 100\sin\theta\,(1+\cos\theta) \end{align*}$$

   c. We have $A(0)=0$: the strip is flat. Then:

      $$\begin{align*} A\left(\dfrac{\pi}{4}\right) &= 100\times\dfrac{\sqrt{2}}{2}\left(1+\dfrac{\sqrt{2}}{2}\right) \\ &= 50\sqrt{2}+50\approx120.7 \end{align*}$$

      Finally $A\left(\dfrac{\pi}{2}\right)=100\times1\times(1+0)=100$. **No**: with an angle of $\dfrac{\pi}{4}$, the cross-section is larger than with vertical sides.

2.
   a. We differentiate the product of $u(\theta)=\sin\theta$ and $v(\theta)=1+\cos\theta$, with $u'(\theta)=\cos\theta$ and $v'(\theta)=-\sin\theta$:

      $$\begin{align*} A'(\theta) &= 100(\cos\theta\,(1+\cos\theta)-\sin^2\theta) \\ &= 100(\cos\theta+\cos^2\theta-(1-\cos^2\theta)) \\ &= 100(2\cos^2\theta+\cos\theta-1) \end{align*}$$

   b. We expand $(2\cos\theta-1)(\cos\theta+1)$: we get $2\cos^2\theta+2\cos\theta-\cos\theta-1$, that is $2\cos^2\theta+\cos\theta-1$.

      This is indeed the expression in question 2) a).
   c. On $\left[0\,;\dfrac{\pi}{2}\right]$, $\cos\theta\geqslant0$, so $\cos\theta+1>0$. Hence $A'(\theta)$ has the sign of $2\cos\theta-1$. Now $\cos\dfrac{\pi}{3}=\dfrac{1}{2}$ and the cosine function is strictly decreasing on $\left[0\,;\dfrac{\pi}{2}\right]$. So $2\cos\theta-1$ is positive before $\dfrac{\pi}{3}$, zero at $\dfrac{\pi}{3}$ and negative after it.

      ```variation
      variable: \theta
      domain: 0, \pi/3, \pi/2

      sign: A'(\theta)
        0,\pi/3: +
        \pi/3: z
        \pi/3,\pi/2: -

      variation: A(\theta)
        0: 0, bottom
        \pi/3: 75\sqrt{3}, top
        \pi/2: 100, bottom
      ```

      The area is greatest for **$\theta=\dfrac{\pi}{3}$**, and it is:

      $$A\left(\dfrac{\pi}{3}\right)=100\times\dfrac{\sqrt{3}}{2}\times\dfrac{3}{2}=75\sqrt{3}\approx129.9$$

      **The maximum area is $75\sqrt{3}$ cm², about ~129.9~ cm².**
   d. The opening measures $10+20\times\dfrac{1}{2}=20$ cm, twice the base. The midpoint of the opening is then ~10~ cm from the four vertices of the cross-section: it splits it into three equilateral triangles with side ~10~ cm. **The cross-section is half of a regular hexagon** with side ~10~ cm.

      ```figure
      fenetre: -2.6 ; 2.6 ; -0.6 ; 3.8
      taille: moyenne
      description: The cross-section for the best angle, split into three equilateral triangles with side 10 cm. The other half of the regular hexagon is dotted.
      ---
      S0 = point(-2, 1.732, visible=faux)
      S1 = point(-1, 0, visible=faux)
      S2 = point(1, 0, visible=faux)
      S3 = point(2, 1.732, visible=faux)
      S4 = point(1, 3.464, visible=faux)
      S5 = point(-1, 3.464, visible=faux)
      M = point(0, 1.732, visible=faux)
      polygone(S0, S1, S2, S3, couleur="bleu", epaisseur=0, remplissage="bleu", opacite_fond=0.15)
      segment(S0, S3, couleur="bleu", trait="tirets", epaisseur=2)
      segment(S0, S1, couleur="noir", epaisseur=3)
      segment(S1, S2, couleur="noir", epaisseur=3)
      segment(S2, S3, couleur="noir", epaisseur=3)
      segment(M, S1, couleur="bleu", trait="tirets")
      segment(M, S2, couleur="bleu", trait="tirets")
      segment(S3, S4, couleur="gris", trait="pointilles", epaisseur=2)
      segment(S4, S5, couleur="gris", trait="pointilles", epaisseur=2)
      segment(S5, S0, couleur="gris", trait="pointilles", epaisseur=2)
      texte(0, -0.25, "10 cm")
      texte(-1, 1.952, "10 cm")
      texte(1, 1.952, "10 cm")
      ```

      The other half of the hexagon is dotted.

3. In one second, the water moves forward ~50~ cm. The volume that passes is that of a prism with base $75\sqrt{3}$ cm² and height ~50~ cm:

   $$75\sqrt{3}\times50\approx6495$$

   About $6495$ cm³ passes each second, that is **about ~6.5~ L per second**.

4.
   a. The base has width ~30-2x~, in cm. The height is $x\sin\theta$, and each right-angled triangle has a base of $x\cos\theta$. So:

      $$\begin{align*} B(x) &= (30-2x)x\sin\theta+x\cos\theta\times x\sin\theta \\ &= 30x\sin\theta-2x^2\sin\theta+x^2\sin\theta\cos\theta \\ &= 30x\sin\theta-x^2\sin\theta\,(2-\cos\theta) \end{align*}$$

   b. For a fixed ~\theta~, $B(x)$ is a quadratic ~ax^2+bx~, with $a=-\sin\theta\,(2-\cos\theta)$ and $b=30\sin\theta$. Since $\sin\theta>0$ and $2-\cos\theta>0$, we have ~a<0~: it has a maximum, reached at:

      $$-\dfrac{b}{2a}=\dfrac{30\sin\theta}{2\sin\theta\,(2-\cos\theta)}=\dfrac{15}{2-\cos\theta}$$

      Since $0\leqslant\cos\theta<1$, we have $1<2-\cos\theta\leqslant2$. So this value is at least ~7.5~ and strictly less than ~15~: it is allowed. The maximum of a quadratic ~ax^2+bx~ is $-\dfrac{b^2}{4a}$:

      $$\dfrac{900\sin^2\theta}{4\sin\theta\,(2-\cos\theta)}=\dfrac{225\sin\theta}{2-\cos\theta}=225\,g(\theta)$$

   c. We differentiate the quotient:

      $$\begin{align*} g'(\theta) &= \dfrac{\cos\theta\,(2-\cos\theta)-\sin\theta\times\sin\theta}{(2-\cos\theta)^2} \\ &= \dfrac{2\cos\theta-(\cos^2\theta+\sin^2\theta)}{(2-\cos\theta)^2} \\ &= \dfrac{2\cos\theta-1}{(2-\cos\theta)^2} \end{align*}$$

      The denominator is strictly positive, so $g'(\theta)$ has the sign of $2\cos\theta-1$. By question 2) c), ~g~ is increasing up to $\dfrac{\pi}{3}$, then decreasing: **$g(\theta)$ is greatest for $\theta=\dfrac{\pi}{3}$**.
   d. Whatever the angle, the area is at most $225\,g(\theta)$, which is at most $225\,g\left(\dfrac{\pi}{3}\right)$. This value is reached for $\theta=\dfrac{\pi}{3}$ and:

      $$x=\dfrac{15}{2-\frac{1}{2}}=10$$

      The base then measures $30-2\times10=10$ cm. **The best fold is indeed the one with three equal strips and an angle of $\dfrac{\pi}{3}$.**

5. The semicircle has length ~30~ cm. If ~R~ is its radius, $\pi R=30$, so $R=\dfrac{30}{\pi}\approx9.5$ cm. The area of the cross-section is:

   $$\dfrac{\pi R^2}{2}=\dfrac{\pi}{2}\times\dfrac{900}{\pi^2}=\dfrac{450}{\pi}\approx143.2$$

   It is **about ~143.2~ cm²**. Now $\dfrac{143.2}{129.9}\approx1.10$: **the rounded gutter is better than all these folds, with about $10\,\%$ more area**.
