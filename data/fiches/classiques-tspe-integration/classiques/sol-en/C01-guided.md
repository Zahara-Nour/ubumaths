The integral gives the area in a few lines. Archimedes, for his part, fills the region with smaller and smaller triangles.

1.
   a. We have $A(-1\,;1)$ and $B(2\,;4)$. For ~x=-1~, ~x+2=1~; for ~x=2~, ~x+2=4~. **The line with equation $y=x+2$ passes through ~A~ and ~B~: it is $(AB)$.**

      Moreover, $x+2-x^2=(x+1)(2-x)$. On $[-1\,;2]$, both factors are positive or zero: **$(AB)$ is above the parabola**.
   b. So the area is the integral of the difference, a continuous function:

      $$\displaystyle\int_{-1}^{2}(x+2-x^2)\,\mathrm{d}x=\left[\dfrac{x^2}{2}+2x-\dfrac{x^3}{3}\right]_{-1}^{2}$$

      This bracket is equal to $\dfrac{10}{3}-\left(-\dfrac{7}{6}\right)=\dfrac{9}{2}$.

      **The area of the shaded region is $\dfrac{9}{2}$ square units.**
   c. We have $C\left(\dfrac{1}{2}\,;\dfrac{1}{4}\right)$ and $D\left(\dfrac{1}{2}\,;\dfrac{5}{2}\right)$, so **$CD=\dfrac{5}{2}-\dfrac{1}{4}=\dfrac{9}{4}$**.

      Triangles ~ACD~ and ~BCD~ share the base $[CD]$, which is vertical. Their heights are horizontal: $\dfrac{1}{2}-(-1)=\dfrac{3}{2}$ and $2-\dfrac{1}{2}=\dfrac{3}{2}$. So the area of ~ABC~ is:

      $$\dfrac{1}{2}\times\dfrac{9}{4}\times\left(\dfrac{3}{2}+\dfrac{3}{2}\right)=\dfrac{27}{8}$$

      The quotient is $\dfrac{9}{2}\times\dfrac{8}{27}=\dfrac{4}{3}$. **The area of the region is $\dfrac{4}{3}$ of that of the triangle.**

2.
   a. We have $A(a\,;a^2)$ and $B(b\,;b^2)$. For ~x=a~, $(a+b)a-ab=a^2$. For ~x=b~, $(a+b)b-ab=b^2$. **The line with equation $y=(a+b)x-ab$ passes through ~A~ and ~B~: it is $(AB)$.**

      We expand: $(x-a)(b-x)=bx-x^2-ab+ax$. **This is indeed $(a+b)x-ab-x^2$.**
   b. On $[a\,;b]$, we have $x-a\geqslant0$ and $b-x\geqslant0$: the chord is above the parabola. So the area is the integral of $(x-a)(b-x)$ from ~a~ to ~b~. With $b-x=(b-a)-(x-a)$:

      $$(x-a)(b-x)=(b-a)(x-a)-(x-a)^2$$

      An antiderivative of $x-a$ is $\dfrac{(x-a)^2}{2}$, and an antiderivative of $(x-a)^2$ is $\dfrac{(x-a)^3}{3}$: this is checked by differentiating. So the area is:

      $$\begin{align*} &\left[(b-a)\dfrac{(x-a)^2}{2}-\dfrac{(x-a)^3}{3}\right]_a^b \\ &= \dfrac{(b-a)^3}{2}-\dfrac{(b-a)^3}{3} \end{align*}$$

      **The area is $\dfrac{(b-a)^3}{6}$.** With ~a=-1~ and ~b=2~, we recover $\dfrac{27}{6}=\dfrac{9}{2}$.

3.
   a. The derivative of $x^2$ is $2x$: the tangent at ~C~ has gradient $2c=a+b$. This is also the gradient of $(AB)$. **The two lines are parallel.**
   b. Let ~D~ be the point of $[AB]$ with ~x~-coordinate ~c~. By question 2) a), $CD=(c-a)(b-c)$. Now ~c~ is the midpoint: $c-a=b-c=\dfrac{b-a}{2}$. So $CD=\dfrac{(b-a)^2}{4}$.

      As in question 1) c), $[CD]$ cuts ~ABC~ into two triangles whose heights add up to $(c-a)+(b-c)=b-a$. The area of ~ABC~ is:

      $$\dfrac{1}{2}\times\dfrac{(b-a)^2}{4}\times(b-a)=\dfrac{(b-a)^3}{8}$$

      The quotient of the areas is $\dfrac{(b-a)^3}{6}\times\dfrac{8}{(b-a)^3}=\dfrac{4}{3}$. **The area between the chord and the parabola is $\dfrac{4}{3}$ of that of triangle ~ABC~: this is Archimedes' theorem.**

4.
   a. Question 3) b) applies to any chord: the area of the triangle depends only on the difference between the ~x~-coordinates of the endpoints. For $[AC]$ and for $[CB]$, this difference is $\dfrac{b-a}{2}$. So each of the two triangles has area:

      $$\dfrac{1}{8}\left(\dfrac{b-a}{2}\right)^3=\dfrac{1}{8}\times\dfrac{(b-a)^3}{8}=\dfrac{T}{8}$$

      **Together, they have area $\dfrac{T}{4}$.**
   b. This calculation holds for each triangle: at the next step, it gives two triangles whose total area is a quarter of its own. So the area added is $\dfrac{T}{4}$ at step 1, $\dfrac{T}{4^2}$ at step 2, and so on up to $\dfrac{T}{4^n}$. This is a sum of terms of a geometric sequence with common ratio $\dfrac{1}{4}$:

      $$\begin{align*} S_n &= T\left(1+\dfrac{1}{4}+\ldots+\dfrac{1}{4^n}\right) \\ &= T\times\dfrac{1-\frac{1}{4^{n+1}}}{1-\frac{1}{4}} \end{align*}$$

      **So $S_n=\dfrac{4}{3}T\left(1-\dfrac{1}{4^{n+1}}\right)$.** Since $-1<\dfrac{1}{4}<1$, $\dfrac{1}{4^{n+1}}$ tends to ~0~: **$S_n$ tends to $\dfrac{4}{3}T$**.
   c. By question 3) b), the area to be covered is $\dfrac{4}{3}T=\dfrac{(b-a)^3}{6}$. What remains is:

      $$\dfrac{4}{3}T-S_n=\dfrac{4}{3}T\times\dfrac{1}{4^{n+1}}$$

      **So what remains is $\dfrac{(b-a)^3}{6}\times\dfrac{1}{4^{n+1}}$, which tends to ~0~**: in the long run, the triangles fill the whole region.

5.
   a. The top is reached for ~x=0~: ~y=8~. Moreover, $8-0.08x^2=0$ is equivalent to $x^2=100$, that is $x=-10$ or $x=10$. **The arch is indeed ~8~ m high and ~20~ m wide.** Between ~-10~ and ~10~, $x^2\leqslant100$, so $y\geqslant0$. The area is:

      $$\displaystyle\int_{-10}^{10}(8-0.08x^2)\,\mathrm{d}x=\left[8x-\dfrac{0.08x^3}{3}\right]_{-10}^{10}$$

      This bracket is equal to $160-\dfrac{160}{3}=\dfrac{320}{3}$.

      **The area of the opening is $\dfrac{320}{3}$ m², that is about ~106.67~ m².**
   b. Between $-r$ and ~r~, $x^2\leqslant r^2$, so $y\geqslant0$. The area is:

      $$\displaystyle\int_{-r}^{r}\left(h-\dfrac{h}{r^2}x^2\right)\mathrm{d}x=\left[hx-\dfrac{hx^3}{3r^2}\right]_{-r}^{r}$$

      This bracket is equal to $2hr-\dfrac{2hr}{3}=\dfrac{4hr}{3}$.

      The rectangle has width $2r$ and height ~h~: its area is $2hr$. Now $\dfrac{4hr}{3}=\dfrac{2}{3}\times2hr$. **The area under the arch is always two thirds of that of the rectangle.** For the arch of question 5) a), $\dfrac{2}{3}\times20\times8=\dfrac{320}{3}$.
