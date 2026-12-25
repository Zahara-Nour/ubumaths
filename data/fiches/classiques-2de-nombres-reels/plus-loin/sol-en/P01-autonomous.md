The idea: for a fraction, the denominators decrease, so the process stops. For $\sqrt{2}$, the same number keeps coming back: the process never stops.

1. **The process applied to $\sqrt{2}$.** We have ~1<2<4~, so $1<\sqrt{2}<2$. The integer part of $\sqrt{2}$ is ~1~ and its remainder is $\sqrt{2}-1$, which is not zero. Now:

   $$(\sqrt{2}-1)(\sqrt{2}+1)=2-1=1$$

   So the reciprocal of the remainder is $1+\sqrt{2}$. Since $2<1+\sqrt{2}<3$, the integer part of this number is ~2~, and its remainder is $1+\sqrt{2}-2$, that is, $\sqrt{2}-1$: this is the same remainder as before. Its reciprocal is again $1+\sqrt{2}$, and so on. The number $1+\sqrt{2}$ keeps coming back and the remainder is never zero.

   **The process never stops, and the continued fraction of $\sqrt{2}$ is $(1\,;2\,;2\,;2\,;\ldots)$**, with endless ~2~s.

   **The process applied to a fraction.** Let ~a~ and ~b~ be two strictly positive integers. We divide ~a~ by ~b~, with a whole-number quotient ~n~ and a remainder ~r~: ~a=bn+r~, with ~0<=r<b~. We divide this equality by ~b~:

   $$\dfrac{a}{b}=n+\dfrac{r}{b}$$

   Since $0\leqslant\dfrac{r}{b}<1$, the integer part is ~n~ and the remainder of the process is $\dfrac{r}{b}$. If ~r=0~, we stop. Otherwise, we start again with $\dfrac{b}{r}$: this is again a fraction of strictly positive integers, and its denominator ~r~ is strictly smaller than ~b~.

   So at each step the denominator is a strictly positive integer, strictly smaller than the previous one. Starting from ~b~, there are at most ~b~ possible denominators: ~b~, ~b-1~, and so on down to ~1~. **So the process stops for every fraction.**

   **Conclusion.** We use proof by contradiction. If $\sqrt{2}$ were rational, since it is strictly positive, we could write it as $\dfrac{a}{b}$, with ~a~ and ~b~ strictly positive integers, and the process would stop. But it never stops. This is a contradiction, because the integer parts and the remainders depend only on the number, not on the way it is written. So **$\sqrt{2}$ is irrational**.

2.
   a. For $\dfrac{1}{1}$, the next fraction is $1+\dfrac{1}{2}$, that is, ~1~ plus the reciprocal of ~1+1~. The other fractions $\dfrac{p}{q}$ have the form $(1\,;2\,;\ldots\,;2)$. If we add ~1~ to such a fraction, only the first integer changes: we obtain $(2\,;2\,;\ldots\,;2)$. Taking the reciprocal, then adding ~1~, amounts to placing a ~1~ in front: we obtain $(1\,;2\,;2\,;\ldots\,;2)$, with one more ~2~. So in every case the next fraction is equal to ~1~ plus the reciprocal of $1+\dfrac{p}{q}$.

      We have $1+\dfrac{p}{q}=\dfrac{p+q}{q}$, whose reciprocal is $\dfrac{q}{p+q}$. So the next fraction is:

      $$1+\dfrac{q}{p+q}=\dfrac{p+q+q}{p+q}=\dfrac{p+2q}{p+q}$$

      The first six fractions are:

      $$\dfrac{1}{1}\,;\ \dfrac{3}{2}\,;\ \dfrac{7}{5}\,;\ \dfrac{17}{12}\,;\ \dfrac{41}{29}\,;\ \dfrac{99}{70}$$

   b. **The number ~p^2-2q^2~.** For the next fraction, we need to work out ~(p+2q)^2-2(p+q)^2~. We expand:

      $$\begin{align*} (p+2q)^2 &= p^2+4pq+4q^2 \\ 2(p+q)^2 &= 2p^2+4pq+2q^2 \end{align*}$$

      The difference is ~-p^2+2q^2~, that is, ~-(p^2-2q^2)~. So at each step the number ~p^2-2q^2~ is replaced with its opposite. It is ~-1~ for $\dfrac{1}{1}$: throughout the list, it is alternately ~-1~ and ~1~.

      **The distance.** We use the identity ~(x-y)(x+y)=x^2-y^2~:

      $$\begin{align*} \left(\dfrac{p}{q}-\sqrt{2}\right)\left(\dfrac{p}{q}+\sqrt{2}\right) &= \dfrac{p^2}{q^2}-2 \\ &= \dfrac{p^2-2q^2}{q^2} \end{align*}$$

      The numerator is ~1~ or ~-1~. Let ~s~ be the sum $\dfrac{p}{q}+\sqrt{2}$. We divide by ~s~. So the distance between $\dfrac{p}{q}$ and $\sqrt{2}$ is:

      $$\left|\dfrac{p}{q}-\sqrt{2}\right|=\dfrac{1}{q^2 s}$$

      The first fraction is ~1~, and the others, which have the form $1+\dfrac{q}{p+q}$, are greater than ~1~. Since $\sqrt{2}>1$, we have ~s>2~. So the denominator is strictly greater than ~2q^2~, and **the distance is strictly less than $\dfrac{1}{2q^2}$**.

      **Comparison.** For $\dfrac{99}{70}$, the distance is less than $\dfrac{1}{9800}$, that is, about ~0.0001~. For $\dfrac{141}{100}$, it is about ~0.0042~. **Yes, $\dfrac{99}{70}$ is more accurate**, with a smaller denominator.

3. **The continued fraction.** We have ~4<5<9~, so $2<\sqrt{5}<3$. The integer part of $\sqrt{5}$ is ~2~ and its remainder is $\sqrt{5}-2$, which is not zero. Now:

   $$(\sqrt{5}-2)(\sqrt{5}+2)=5-4=1$$

   So the reciprocal of the remainder is $2+\sqrt{5}$. Since $4<2+\sqrt{5}<5$, its integer part is ~4~, and its remainder is $2+\sqrt{5}-4$, that is, $\sqrt{5}-2$ again. The number $2+\sqrt{5}$ keeps coming back: **the continued fraction of $\sqrt{5}$ is $(2\,;4\,;4\,;4\,;\ldots)$**, with endless ~4~s. It does not stop, so $\sqrt{5}$ is irrational too.

   **The rule.** For $\dfrac{2}{1}$, the next one is $2+\dfrac{1}{4}$, that is, ~2~ plus the reciprocal of ~2+2~. The other fractions $\dfrac{p}{q}$ have the form $(2\,;4\,;\ldots\,;4)$. We add ~2~: we obtain $(4\,;4\,;\ldots\,;4)$. We take the reciprocal, then add ~2~: we obtain $(2\,;4\,;4\,;\ldots\,;4)$, with one more ~4~. So the next fraction is equal to ~2~ plus the reciprocal of $2+\dfrac{p}{q}$. Now $2+\dfrac{p}{q}=\dfrac{p+2q}{q}$. We obtain:

   $$2+\dfrac{q}{p+2q}=\dfrac{2p+4q+q}{p+2q}=\dfrac{2p+5q}{p+2q}$$

   Starting from $\dfrac{2}{1}$, the first four fractions are:

   $$\dfrac{2}{1}\,;\ \dfrac{9}{4}\,;\ \dfrac{38}{17}\,;\ \dfrac{161}{72}$$

   **The fourth one.** We work out:

   $$161^2-5\times72^2=25921-25920=1$$

   So the square of $\dfrac{161}{72}$ is strictly greater than ~5~. Since $\dfrac{161}{72}$ is positive, **$\dfrac{161}{72}$ is larger than $\sqrt{5}$**.

4. We apply the process with a calculator, without rounding the intermediate results:

   $$\pi\approx3+0.14159265$$

   $$\dfrac{1}{0.14159265}\approx7+0.0625$$

   $$\dfrac{1}{0.0625\ldots}\approx15+0.997$$

   $$\dfrac{1}{0.997\ldots}\approx1+0.003$$

   The first four integers are **~3~, ~7~, ~15~ and ~1~**. We work out each fraction beginning at the end.

   - For $(3)$, we obtain $\dfrac{3}{1}$.
   - For $(3\,;7)$, we obtain $3+\dfrac{1}{7}=\dfrac{22}{7}$.
   - For $(3\,;7\,;15)$, we work out $7+\dfrac{1}{15}=\dfrac{106}{15}$, then $3+\dfrac{15}{106}=\dfrac{333}{106}$.
   - For $(3\,;7\,;15\,;1)$, we work out ~15+1=16~, then $7+\dfrac{1}{16}=\dfrac{113}{16}$, then $3+\dfrac{16}{113}=\dfrac{355}{113}$.

   So the four fractions are **~3~, $\dfrac{22}{7}$, $\dfrac{333}{106}$ and $\dfrac{355}{113}$**. For the fourth one:

   $$\dfrac{355}{113}\approx3.14159292$$

   $$\dfrac{355}{113}-\pi\approx0.00000027$$

   The error is about $2.7\times10^{-7}$: **$\dfrac{355}{113}$ does give $\pi$ with an error of less than $10^{-6}$**.
