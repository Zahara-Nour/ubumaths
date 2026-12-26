Everything comes from a factorisation: the vertical gap between the chord and the parabola is $(x-a)(b-x)$.

1. We have $A(a\,;a^2)$ and $B(b\,;b^2)$. The gradient of $(AB)$ is $\dfrac{b^2-a^2}{b-a}=a+b$. The line with equation $y=(a+b)x-ab$ has this gradient, and it passes through ~A~, because $(a+b)a-ab=a^2$: it is $(AB)$.

   The gap between the chord and the parabola is $(a+b)x-ab-x^2=(x-a)(b-x)$: this is checked by expanding. On $[a\,;b]$, both factors are positive or zero: the chord is above the parabola. So the area is the integral of this gap, a continuous function.

   We write $b-x=(b-a)-(x-a)$, so:

   $$(x-a)(b-x)=(b-a)(x-a)-(x-a)^2$$

   Antiderivatives of $x-a$ and $(x-a)^2$ are $\dfrac{(x-a)^2}{2}$ and $\dfrac{(x-a)^3}{3}$: this is checked by differentiating. The area is:

   $$\begin{align*} &\left[(b-a)\dfrac{(x-a)^2}{2}-\dfrac{(x-a)^3}{3}\right]_a^b \\ &= \dfrac{(b-a)^3}{2}-\dfrac{(b-a)^3}{3} \end{align*}$$

   **The area between the chord and the parabola is $\dfrac{(b-a)^3}{6}$.**

2. Let $c=\dfrac{a+b}{2}$. The vertical line through ~C~ meets $[AB]$ at ~D~. By question 1), $CD=(c-a)(b-c)$. Now $c-a=b-c=\dfrac{b-a}{2}$, so $CD=\dfrac{(b-a)^2}{4}$.

   The segment $[CD]$ cuts ~ABC~ into two triangles with base ~CD~. Their heights, which are horizontal, are $c-a$ and $b-c$: their sum is $b-a$. So the area of ~ABC~ is:

   $$\dfrac{1}{2}\times\dfrac{(b-a)^2}{4}\times(b-a)=\dfrac{(b-a)^3}{8}$$

   Now $\dfrac{4}{3}\times\dfrac{(b-a)^3}{8}=\dfrac{(b-a)^3}{6}$. **The area between the chord and the parabola is $\dfrac{4}{3}$ of that of the triangle.**

3.
   a. By question 2), the area of a triangle built in this way on a chord is $\dfrac{1}{8}$ of the cube of the difference between the ~x~-coordinates of the endpoints. At each step, this difference is divided by ~2~, so the area of a triangle is divided by ~8~. Each triangle gives two: the area added is divided by ~4~ from one step to the next. This is a sum of terms of a geometric sequence:

      $$\begin{align*} S_n &= T\left(1+\dfrac{1}{4}+\ldots+\dfrac{1}{4^n}\right) \\ &= T\times\dfrac{1-\frac{1}{4^{n+1}}}{1-\frac{1}{4}} \end{align*}$$

      **So $S_n=\dfrac{4}{3}T\left(1-\dfrac{1}{4^{n+1}}\right)$.**
   b. By question 2), the area of the region is $\dfrac{4}{3}T$. After ~n~ steps, what remains to be covered is:

      $$\dfrac{4}{3}T-S_n=\dfrac{4}{3}T\times\dfrac{1}{4^{n+1}}$$

      Since $-1<\dfrac{1}{4}<1$, this remainder tends to ~0~. **Yes: the uncovered area becomes as small as we like**, and $S_n$ tends to $\dfrac{4}{3}T$. Yet a strictly positive area always remains: no finite number of steps is enough.
