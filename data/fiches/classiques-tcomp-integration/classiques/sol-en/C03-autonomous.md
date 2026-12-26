The further the Lorenz curve sags below the line with equation $y=x$, the more unequal incomes are. The Gini index measures this with an area, and so with an integral.

1. The function $L$ is convex on $[0\,;1]$: its curve lies below its chords. The chord joining the points $(0\,;0)$ and $(1\,;1)$ lies on the line with equation $y=x$. **So $L(x)\leqslant x$ on $[0\,;1]$.**

   The triangle under this line has area $\dfrac{1}{2}$. The area between the line and the curve is the area of the triangle minus the area under the curve. We divide by $\dfrac{1}{2}$:

   $$\begin{align*} G &= 2\left(\dfrac{1}{2}-\displaystyle\int_0^1 L(x)\,\mathrm{d}x\right) \\ &= 1-2\displaystyle\int_0^1 L(x)\,\mathrm{d}x \end{align*}$$

   **The formula is proved.** The index is a quotient of two areas, so $G\geqslant0$. The function $L$ is positive, so its integral is too, and $G\leqslant1$. **The index lies between $0$ and $1$.**

   $G=0$ means that the area between the line and the curve is zero. The curve is then the line itself: $L(x)=x$ for every $x$. **This is perfect equality: all the inhabitants have the same income.**

2. An antiderivative of $x\mapsto x^n$ is $x\mapsto\dfrac{x^{n+1}}{n+1}$, so $\displaystyle\int_0^1 x^n\,\mathrm{d}x=\dfrac{1}{n+1}$. Hence:

   $$G=1-\dfrac{2}{n+1}=\dfrac{n-1}{n+1}$$

   **So $G=\dfrac{n-1}{n+1}$.** As $n$ tends to $+\infty$, $\dfrac{2}{n+1}$ tends to $0$. **So $G$ tends to $1$.**

   For $n=20$, for example, the poorest ~90~% receive only $0.9^{20}\approx0.12$, that is, about ~12~% of total income. **In the limit, a tiny share of the population receives almost everything.**

3. Each trapezium has width ~0.1~, and its area is the width multiplied by the mean of the two heights. In the sum, each intermediate value counts once in full, and the end values, $0$ and $1$, count for one half. The sum of the nine intermediate values is ~3.033~. The area is:

   $$0.1\times\left(\dfrac{0+1}{2}+3.033\right)=0.3533$$

   Hence $G\approx1-2\times0.3533=0.2934$. **The index is about ~0.293~.**

   The function $L$ is convex: its chords are above its curve. The trapezia therefore give an integral that is too large. **The value found for $G$ is too small.**

   With ~5~ trapezia of width ~0.2~, the area is:

   $$0.2\times\left(\dfrac{0+1}{2}+0.084+0.219+0.393+0.612\right)$$

   We find ~0.3616~, hence $G\approx1-0.7232$, that is, **$G\approx0.277$**. The chords are further from the curve, and the index is even smaller: this is consistent.

4. Let $R$ be the total income. After the payment, the poorest share $x$ has $(1-t)L(x)\times R$ left. The money collected, $t\times R$, is shared equally: this share $x$ of the population receives $x\times t\times R$ of it. Total income does not change. Neither does the ranking of the inhabitants, because everyone keeps the same proportion of their income, then receives the same amount. We divide by $R$: **$K(x)=(1-t)L(x)+tx$**.

   So:

   $$\begin{align*} x-K(x) &= (1-t)x-(1-t)L(x) \\ &= (1-t)\left(x-L(x)\right) \end{align*}$$

   If $F$ is an antiderivative of $x\mapsto x-L(x)$, then $(1-t)F$ is an antiderivative of $x\mapsto x-K(x)$. The area between the line and the curve is therefore multiplied by $1-t$. **The new index is $(1-t)G$.**

   We solve $(1-t)\times0.5=0.3$: $1-t=0.6$, so **$t=0.4$**. Collecting ~40~% of each income and redistributing it equally makes the index fall by ~40~%.

5. By question 2), with $n=2$, the index of country B is $\dfrac{1}{3}$. For country C:

   $$\begin{align*} \displaystyle\int_0^1 N(x)\,\mathrm{d}x &= \left[\dfrac{1}{3}\left(\dfrac{x^2}{2}+\dfrac{x^4}{2}\right)\right]_0^1 \\ &= \dfrac{1}{3} \end{align*}$$

   Its index is $1-\dfrac{2}{3}$. **The two countries have the same index, $\dfrac{1}{3}$.**

   We study the sign of the difference. We factorise $2x^2-3x+1$, which is zero at $1$ and at $\dfrac{1}{2}$:

   $$\begin{align*} N(x)-M(x) &= \dfrac{x(2x^2-3x+1)}{3} \\ &= \dfrac{x(2x-1)(x-1)}{3} \end{align*}$$

   On $[0\,;1]$, we have $x\geqslant0$ and $x-1\leqslant0$: the sign is the opposite of that of $2x-1$. **The curve of $N$ is above that of $M$ on $\left[0\,;\dfrac{1}{2}\right]$, and below it on $\left[\dfrac{1}{2}\,;1\right]$.**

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

   The richest ~10~% receive what does not go to the poorest ~90~%: $1-M(0.9)$ or $1-N(0.9)$.

   | Income share | Country B | Country C |
   | --- | --- | --- |
   | poorest ~20~% | $4$% | $7.2$% |
   | richest ~10~% | $19$% | $21.4$% |

   In country C, both ends receive a larger share, and the middle of the population receives less. **So two different societies can have the same Gini index: a single number does not replace the curve.**
