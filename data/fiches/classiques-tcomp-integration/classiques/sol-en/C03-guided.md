The further the Lorenz curve sags below the line with equation $y=x$, the more unequal incomes are. The Gini index measures this with an area, and so with an integral.

1.
   a. The function $L$ is convex on $[0\,;1]$: its curve lies below its chords. The chord joining the points $(0\,;0)$ and $(1\,;1)$ lies on the line with equation $y=x$. **So $L(x)\leqslant x$ on $[0\,;1]$.** For example, the poorest ~20~% receive at most ~20~% of total income.

   b. The triangle under the line with equation $y=x$ has area $\dfrac{1\times1}{2}=\dfrac{1}{2}$. As $0\leqslant L(x)\leqslant x$, the area between the line and the curve is the area of the triangle minus the area under the curve: $\dfrac{1}{2}-\displaystyle\int_0^1 L(x)\,\mathrm{d}x$. We divide by $\dfrac{1}{2}$, that is, we multiply by $2$:

      $$\begin{align*} G &= 2\left(\dfrac{1}{2}-\displaystyle\int_0^1 L(x)\,\mathrm{d}x\right) \\ &= 1-2\displaystyle\int_0^1 L(x)\,\mathrm{d}x \end{align*}$$

      **The formula is proved.**

   c. The index $G$ is the quotient of two areas: it is positive or zero. The function $L$ is positive, so its integral is too, and $G=1-2\displaystyle\int_0^1 L(x)\,\mathrm{d}x\leqslant1$. **So $0\leqslant G\leqslant1$.**

      If all the inhabitants have the same income, the share $x$ of the population receives the share $x$ of income: **$L(x)=x$ and $G=0$**. The more the curve sags, the closer $G$ is to $1$.

2.
   a. An antiderivative of $x\mapsto x^n$ is $x\mapsto\dfrac{x^{n+1}}{n+1}$. So:

      $$\displaystyle\int_0^1 x^n\,\mathrm{d}x=\left[\dfrac{x^{n+1}}{n+1}\right]_0^1=\dfrac{1}{n+1}$$

      Hence:

      $$G=1-\dfrac{2}{n+1}=\dfrac{n+1-2}{n+1}=\dfrac{n-1}{n+1}$$

      **So $G=\dfrac{n-1}{n+1}$.** For $n=2$, **$G=\dfrac{1}{3}$**; for $n=3$, **$G=\dfrac{1}{2}$**.

   b. We have $G=1-\dfrac{2}{n+1}$ and $\dfrac{2}{n+1}$ tends to $0$. **So $G$ tends to $1$.**

      For $n=20$, $L(0.9)=0.9^{20}\approx0.12$. **The poorest ~90~% receive about ~12~% of total income**, and the richest ~10~% about ~88~%. When $G$ gets close to $1$, a tiny share of the population receives almost everything.

   c. We differentiate the product $(x-1)\times\mathrm{e}^{x-1}$. The derivative of $x\mapsto\mathrm{e}^{x-1}$ is itself:

      $$1\times\mathrm{e}^{x-1}+(x-1)\,\mathrm{e}^{x-1}=x\,\mathrm{e}^{x-1}$$

      **We find $L(x)$: this is indeed an antiderivative of $L$.** So:

      $$\begin{align*} \displaystyle\int_0^1 x\,\mathrm{e}^{x-1}\,\mathrm{d}x &= \left[(x-1)\,\mathrm{e}^{x-1}\right]_0^1 \\ &= 0-(-1)\times\mathrm{e}^{-1}=\dfrac{1}{\mathrm{e}} \end{align*}$$

      **The index is $G=1-\dfrac{2}{\mathrm{e}}\approx0.264$.**

3.
   a. Each trapezium has width ~0.1~, and its area is the width multiplied by the mean of the two heights. In the sum, each intermediate value is used twice, and so counts once in full. The end values, $0$ and $1$, count for one half. The sum of the nine intermediate values is ~3.033~. The area is:

      $$0.1\times\left(\dfrac{0+1}{2}+3.033\right)=0.1\times3.533=0.3533$$

      Hence $G\approx1-2\times0.3533=0.2934$. **The index is about ~0.293~.**

   b. The function $L$ is convex: its chords are above its curve. The area under the broken line is therefore greater than the area under the curve. As $G=1-2\displaystyle\int_0^1 L(x)\,\mathrm{d}x$, an integral that is too large gives an index that is too small. **The value found is too small.**

   c. We keep the $x$-coordinates $0$, ~0.2~, ~0.4~, ~0.6~, ~0.8~ and $1$. The width is ~0.2~:

      $$0.2\times\left(\dfrac{0+1}{2}+0.084+0.219+0.393+0.612\right)$$

      We find $0.2\times1.808=0.3616$, hence $G\approx1-0.7232$, that is, **$G\approx0.277$**.

      With fewer trapezia, the chords are even further from the curve: the index is underestimated even more. **We do find a number smaller than ~0.293~: this is consistent.**

   d. The model gives $G\approx0.264$, whereas the real index is greater than ~0.293~. **The model is therefore more equal than France in 2024.**

4.
   a. Let $R$ be the total income. The poorest share $x$ used to receive $L(x)\times R$. After the payment, it has $(1-t)L(x)\times R$ left. The money collected is $t\times R$; shared equally, it brings $x\times t\times R$ to this share $x$ of the population.

      Total income does not change: everything that is collected is redistributed. The ranking of the inhabitants does not change either: everyone keeps the same proportion of their income, then receives the same amount. So we divide by $R$: **$K(x)=(1-t)L(x)+tx$**.

   b. We calculate:

      $$\begin{align*} x-K(x) &= x-tx-(1-t)L(x) \\ &= (1-t)x-(1-t)L(x) \\ &= (1-t)\left(x-L(x)\right) \end{align*}$$

      If $F$ is an antiderivative of $x\mapsto x-L(x)$, then $(1-t)F$ is an antiderivative of $x\mapsto x-K(x)$. The area between the line and the curve is therefore multiplied by $1-t$. The area of the triangle does not change. **The new index is $(1-t)G$.**

   c. We solve $(1-t)\times0.5=0.3$: $1-t=0.6$, so **$t=0.4$**. We must collect ~40~% of each income. The index also falls by ~40~%. A single rate therefore reduces inequality, as soon as the money is redistributed equally.

5.
   a. We have $N(0)=0$ and $N(1)=\dfrac{1+2}{3}=1$. For every $x$ in $[0\,;1]$:

      $$N'(x)=\dfrac{1+6x^2}{3} \text{ and } N''(x)=\dfrac{12x}{3}=4x$$

      The derivative is strictly positive: **$N$ is increasing**. The second derivative is positive: **$N$ is convex**.

      By question 2), with $n=2$, the index of country B is $\dfrac{1}{3}$. For country C:

      $$\begin{align*} \displaystyle\int_0^1 N(x)\,\mathrm{d}x &= \left[\dfrac{1}{3}\left(\dfrac{x^2}{2}+\dfrac{x^4}{2}\right)\right]_0^1 \\ &= \dfrac{1}{3} \end{align*}$$

      Its index is $1-\dfrac{2}{3}=\dfrac{1}{3}$. **The two countries have the same Gini index, $\dfrac{1}{3}$.**

   b. We write the difference over a common denominator:

      $$\begin{align*} N(x)-M(x) &= \dfrac{x+2x^3-3x^2}{3} \\ &= \dfrac{x(2x^2-3x+1)}{3} \end{align*}$$

      But $(2x-1)(x-1)=2x^2-3x+1$. **The equality is checked.** On $[0\,;1]$, we have $x\geqslant0$ and $x-1\leqslant0$. The sign is therefore the opposite of that of $2x-1$. **The curve of $N$ is above that of $M$ on $\left[0\,;\dfrac{1}{2}\right]$, and below it on $\left[\dfrac{1}{2}\,;1\right]$.** The two curves meet at the $x$-coordinates $0$, $\dfrac{1}{2}$ and $1$.

      ```courbe
      x: 0 ; 1
      y: 0 ; 1
      grille: 0.1 ; 0.1
      repere: orthonormé
      e(x) = x   gris pointillé
      M(x) = x^2   bleu   nom=M
      N(x) = (x + 2*x^3)/3   orange   nom=N
      taille: grande
      description: The line with equation y = x, dashed, and the curves of M in blue and of N in orange. The two curves cross at the point with x-coordinate 0.5. Before it, the curve of N is above; after it, it is below.
      ```

   c. The poorest ~20~% receive the share $M(0.2)$ or $N(0.2)$, and the poorest half receive $M(0.5)$ or $N(0.5)$. The richest ~10~% receive what does not go to the poorest ~90~%: $1-M(0.9)$ or $1-N(0.9)$.

      | Income share | Country B | Country C |
      | --- | --- | --- |
      | poorest ~20~% | $4$% | $7.2$% |
      | poorest half | $25$% | $25$% |
      | richest ~10~% | $19$% | $21.4$% |

      **In country C, the poorest and the richest receive a larger share; between them, the middle of the population receives less.** The index is the same, but the two societies are different: a single number does not replace the curve.
