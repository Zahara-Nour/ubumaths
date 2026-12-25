We write the area of the cross-section in terms of the angle, then study the sign of its derivative. When the width ~x~ varies too, we first choose the best ~x~, then the best angle.

1. Each side is the hypotenuse, of length ~10~, of a right-angled triangle with an angle ~\theta~. So the cross-section is made of a rectangle, with sides ~10~ and $10\sin\theta$, and of two right-angled triangles, whose perpendicular sides are $10\cos\theta$ and $10\sin\theta$. Its area, in cm², is:

   $$\begin{align*} A(\theta) &= 100\sin\theta+2\times\dfrac{100\sin\theta\cos\theta}{2} \\ &= 100\sin\theta\,(1+\cos\theta) \end{align*}$$

   We differentiate this product, then replace $\sin^2\theta$ by $1-\cos^2\theta$:

   $$\begin{align*} A'(\theta) &= 100(\cos\theta\,(1+\cos\theta)-\sin^2\theta) \\ &= 100(2\cos^2\theta+\cos\theta-1) \end{align*}$$

   The quadratic $2X^2+X-1$ has roots ~-1~ and $\dfrac{1}{2}$, so:

   $$A'(\theta)=100(2\cos\theta-1)(\cos\theta+1)$$

   On $\left[0\,;\dfrac{\pi}{2}\right]$, $\cos\theta+1>0$, so $A'(\theta)$ has the sign of $2\cos\theta-1$. The cosine function is strictly decreasing there and $\cos\dfrac{\pi}{3}=\dfrac{1}{2}$: $A'(\theta)$ is positive before $\dfrac{\pi}{3}$ and negative after it.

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

   **The area is greatest for $\theta=\dfrac{\pi}{3}$. It is $100\times\dfrac{\sqrt{3}}{2}\times\dfrac{3}{2}=75\sqrt{3}$ cm², about ~129.9~ cm².** This is better than vertical sides, which give ~100~ cm².

2.
   a. The base has width ~30-2x~, the height is $x\sin\theta$ and each right-angled triangle has a base of $x\cos\theta$. So the area is:

      $$\begin{align*} B(x) &= (30-2x)x\sin\theta+x\cos\theta\times x\sin\theta \\ &= 30x\sin\theta-x^2\sin\theta\,(2-\cos\theta) \end{align*}$$

      For a fixed ~\theta~, this is a quadratic ~ax^2+bx~, with $a=-\sin\theta\,(2-\cos\theta)$ and $b=30\sin\theta$. Since $\sin\theta>0$ and $2-\cos\theta>0$, we have ~a<0~. So it has a maximum, reached at:

      $$x=-\dfrac{b}{2a}=\dfrac{15}{2-\cos\theta}$$

      Since $0\leqslant\cos\theta<1$, we have $1<2-\cos\theta\leqslant2$, so $7.5\leqslant x<15$: this value is allowed. The maximum is:

      $$-\dfrac{b^2}{4a}=\dfrac{900\sin^2\theta}{4\sin\theta\,(2-\cos\theta)}=\dfrac{225\sin\theta}{2-\cos\theta}$$

   b. We look for the angle that makes this maximum as large as possible. Let $g(\theta)=\dfrac{\sin\theta}{2-\cos\theta}$ on $\left]0\,;\dfrac{\pi}{2}\right]$:

      $$\begin{align*} g'(\theta) &= \dfrac{\cos\theta\,(2-\cos\theta)-\sin^2\theta}{(2-\cos\theta)^2} \\ &= \dfrac{2\cos\theta-1}{(2-\cos\theta)^2} \end{align*}$$

      As in question 1), $g'(\theta)$ is positive before $\dfrac{\pi}{3}$ and negative after it: $g(\theta)$ is greatest for $\theta=\dfrac{\pi}{3}$. The width is then $x=\dfrac{15}{2-\frac{1}{2}}=10$, and the base measures ~30-20=10~ cm. **The best fold is indeed the one with three equal strips and an angle of $\dfrac{\pi}{3}$.**

3. The semicircle has length ~30~ cm. If ~R~ is its radius, $\pi R=30$, so $R=\dfrac{30}{\pi}$. The area of the cross-section is:

   $$\dfrac{\pi R^2}{2}=\dfrac{\pi}{2}\times\dfrac{900}{\pi^2}=\dfrac{450}{\pi}\approx143.2$$

   We compare with the best fold:

   $$\dfrac{450}{\pi}\times\dfrac{1}{75\sqrt{3}}\approx1.10$$

   **Yes: the rounded gutter has a cross-section about $10\,\%$ larger.**
