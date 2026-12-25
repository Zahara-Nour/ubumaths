The entropy is the mean of the amounts of information provided by each result. It is large when the result is hard to predict.

1. **Limits.** We write $p\log_2(p)=\dfrac{p\ln(p)}{\ln(2)}$. By comparative growth, $p\ln(p)$ tends to ~0~ as ~p~ tends to ~0~. Moreover, ~1-p~ tends to ~1~, so $(1-p)\log_2(1-p)$ tends to $1\times\log_2(1)=0$. Adding these limits, **~h(p)~ tends to ~0~ as ~p~ tends to ~0~**.

   Replacing ~p~ by ~1-p~ swaps the two terms of ~h(p)~, so ~h(1-p)=h(p)~. As ~p~ tends to ~1~, ~1-p~ tends to ~0~. By composition, **~h(p)~ tends to ~0~ as ~p~ tends to ~1~**.

   **Derivative.** We have $\ln(2)\times h(p)=-p\ln(p)-(1-p)\ln(1-p)$. The derivative of $p\ln(p)$ is $\ln(p)+1$, that of $(1-p)\ln(1-p)$ is $-\ln(1-p)-1$. So:

   $$\begin{align*} \ln(2)\times h'(p) &= -\ln(p)-1+\ln(1-p)+1 \\ &= \ln\left(\dfrac{1-p}{p}\right) \end{align*}$$

   **Variations.** Since $\ln(2)>0$ and ~p>0~, $h'(p)>0$ is equivalent to $\dfrac{1-p}{p}>1$, so to ~1-p>p~, that is $p<\dfrac{1}{2}$. Similarly, $h'(p)<0$ is equivalent to $p>\dfrac{1}{2}$. The function ~h~ is strictly increasing on $\left]0\,;\dfrac{1}{2}\right]$, then strictly decreasing on $\left[\dfrac{1}{2}\,;1\right[$. **Its maximum is $h\left(\dfrac{1}{2}\right)=1$.**

   ```courbe
   x: -0.1 ; 1.1
   y: -0.1 ; 1.2
   grille: 0.1 ; 0.2
   h(x) = -(x*ln(x)+(1-x)*ln(1-x))/ln(2) sur ]0 ; 1[   bleu   nom=h
   points: M(0.5 ; 1), T(0.1 ; 0.469)
   taille: moyenne
   description: Graph of the function h between 0 and 1. It starts from 0, rises to the point M(0.5 ; 1), then falls back towards 0. It is symmetric about the line x = 0.5. The point T has coordinates approximately (0.1 ; 0.469).
   ```

   **The two coins.** Tossing a fair coin has an entropy of **~1~ bit**, the largest possible. For the biased coin, $h(0.1)=-0.1\log_2(0.1)-0.9\log_2(0.9)$, so **$h(0.1)\approx0.469$ bits** (point ~T~ on the graph). We expect to get heads: the result is rarely a surprise, and each toss tells us less on average.

2. **The inequality.** Let $f(x)=\ln(x)-x+1$ for ~x>0~. Then $f'(x)=\dfrac{1}{x}-1=\dfrac{1-x}{x}$, which has the same sign as ~1-x~: ~f~ is increasing on $]0\,;1]$, then decreasing on $[1\,;+\infty[$. Its maximum is ~f(1)=0~, so **$\ln(x)\leqslant x-1$**.

   **The gap $H-\log_2(n)$.** For each probability $p_i$:

   $$p_i\log_2\left(\dfrac{1}{np_i}\right)=-p_i\log_2(p_i)-p_i\log_2(n)$$

   We add up these ~n~ equalities. The sum of the $-p_i\log_2(p_i)$ is ~H~. The sum of the $p_i\log_2(n)$ is $\log_2(n)$, because the sum of the probabilities is ~1~. We do obtain the suggested equality.

   **The bound.** The inequality, with $x=\dfrac{1}{np_i}$, gives $\ln\left(\dfrac{1}{np_i}\right)\leqslant\dfrac{1}{np_i}-1$. We multiply by $p_i$ and divide by $\ln(2)$, which are positive:

   $$p_i\log_2\left(\dfrac{1}{np_i}\right)\leqslant\dfrac{1}{\ln(2)}\left(\dfrac{1}{n}-p_i\right)$$

   We add up these ~n~ inequalities. On the right, we obtain:

   $$\dfrac{1}{\ln(2)}\left(n\times\dfrac{1}{n}-1\right)=0$$

   So $H-\log_2(n)\leqslant0$, that is **$H\leqslant\log_2(n)$**.

   **Equally likely values.** If each probability is $\dfrac{1}{n}$, each amount of information is $-\log_2\left(\dfrac{1}{n}\right)=\log_2(n)$, and so is their mean: **$H=\log_2(n)$, the bound is reached**.

3. We give the shortest words to the most frequent symbols:

   | Symbol | A | B | C | D |
   | --- | --- | --- | --- | --- |
   | Word | 0 | 10 | 110 | 111 |

   No word is the beginning of another. The average length is:

   $$\dfrac{1}{2}\times1+\dfrac{1}{4}\times2+\dfrac{1}{8}\times3+\dfrac{1}{8}\times3=1.75$$

   **This code uses ~1.75~ digits per symbol on average**, instead of ~2~.

   **The bound is reached.** The amounts of information of the four symbols are $-\log_2\left(\dfrac{1}{2}\right)=1$, $-\log_2\left(\dfrac{1}{4}\right)=2$ and $-\log_2\left(\dfrac{1}{8}\right)=3$ bits for both C and D. These are exactly the lengths of the words, so ~H=1.75~ bits. By the accepted result, **no code of this type does better**.
