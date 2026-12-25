The logarithm turns the product of the probabilities into a sum: this is what we need for independent pieces of information to add up. The entropy is the mean of these amounts of information.

1.
   a. Coin: $-\log_2\left(\dfrac{1}{2}\right)=1$, so **~1~ bit**. Card: $-\log_2\left(\dfrac{1}{32}\right)=\log_2(2^5)=5$, so **~5~ bits**. Certain event: $-\log_2(1)=0$, so **~0~ bits**: it tells us nothing.

   b. The events are independent, so $P(A\cap B)=pq$. The logarithm of a product is the sum of the logarithms:

      $$\begin{align*} I(pq) &= -\log_2(pq) \\ &= -\log_2(p)-\log_2(q) \\ &= I(p)+I(q) \end{align*}$$

   c. "The card is a heart" has probability $\dfrac{8}{32}=\dfrac{1}{4}$ and provides ~2~ bits. "The card is a king" has probability $\dfrac{4}{32}=\dfrac{1}{8}$ and provides ~3~ bits. The king of hearts has probability $\dfrac{1}{32}=\dfrac{1}{4}\times\dfrac{1}{8}$: the two events are independent, and we find again **~2+3=5~ bits**.

2.
   a. We write $p\log_2(p)=\dfrac{p\ln(p)}{\ln(2)}$. By comparative growth, $p\ln(p)$ tends to ~0~ as ~p~ tends to ~0~. Moreover, ~1-p~ tends to ~1~, so $(1-p)\log_2(1-p)$ tends to $1\times\log_2(1)=0$. Adding these limits:

      $$\lim\limits_{p \to 0} h(p)=0$$

      Replacing ~p~ by ~1-p~ swaps the two terms of ~h(p)~, so ~h(1-p)=h(p)~. As ~p~ tends to ~1~, ~1-p~ tends to ~0~. By composition, **~h(p)~ also tends to ~0~ as ~p~ tends to ~1~**.

   b. We have $\ln(2)\times h(p)=-p\ln(p)-(1-p)\ln(1-p)$. We differentiate each product. The derivative of $p\ln(p)$ is $\ln(p)+1$. That of $(1-p)\ln(1-p)$ is:

      $$\begin{align*} & -\ln(1-p)+(1-p)\times\dfrac{-1}{1-p} \\ &= -\ln(1-p)-1 \end{align*}$$

      So:

      $$\begin{align*} \ln(2)\times h'(p) &= -\ln(p)-1+\ln(1-p)+1 \\ &= \ln\left(\dfrac{1-p}{p}\right) \end{align*}$$

      We divide by $\ln(2)$: **$h'(p)=\log_2\left(\dfrac{1-p}{p}\right)$**.

   c. $h'(p)>0$ is equivalent to $\dfrac{1-p}{p}>1$, because $\log_2$ is strictly increasing and $\log_2(1)=0$. Since ~p>0~, this is equivalent to ~1-p>p~, that is $p<\dfrac{1}{2}$. Similarly, $h'(p)<0$ is equivalent to $p>\dfrac{1}{2}$.

      The function ~h~ is strictly increasing on $\left]0\,;\dfrac{1}{2}\right]$, then strictly decreasing on $\left[\dfrac{1}{2}\,;1\right[$. Its maximum is:

      $$h\left(\dfrac{1}{2}\right)=\dfrac{1}{2}\times1+\dfrac{1}{2}\times1=1$$

      **The entropy is greatest for $p=\dfrac{1}{2}$, and is then equal to ~1~ bit.**

      ```courbe
      x: -0.1 ; 1.1
      y: -0.1 ; 1.2
      grille: 0.1 ; 0.2
      h(x) = -(x*ln(x)+(1-x)*ln(1-x))/ln(2) sur ]0 ; 1[   bleu   nom=h
      points: M(0.5 ; 1), T(0.1 ; 0.469)
      taille: moyenne
      description: Graph of the function h between 0 and 1. It starts from 0, rises to the point M(0.5 ; 1), then falls back towards 0. It is symmetric about the line x = 0.5. The point T has coordinates approximately (0.1 ; 0.469).
      ```

   d. $h(0.1)=-0.1\log_2(0.1)-0.9\log_2(0.9)$, so **$h(0.1)\approx0.469$ bits** (point ~T~ on the graph). With this coin, we expect to get heads: the result is rarely a surprise, and each toss tells us, on average, less than half of what the toss of a fair coin tells us.

3.
   a. For ~x>0~, $f'(x)=\dfrac{1}{x}-1=\dfrac{1-x}{x}$, which has the same sign as ~1-x~. The function ~f~ is increasing on $]0\,;1]$, then decreasing on $[1\,;+\infty[$. Its maximum is $f(1)=\ln(1)-1+1=0$. So $f(x)\leqslant0$, that is **$\ln(x)\leqslant x-1$**.

   b. The number $\dfrac{1}{np_1}$ is strictly positive, so $\ln\left(\dfrac{1}{np_1}\right)\leqslant\dfrac{1}{np_1}-1$. We multiply by $p_1$, which is positive:

      $$p_1\ln\left(\dfrac{1}{np_1}\right)\leqslant\dfrac{1}{n}-p_1$$

      We divide by $\ln(2)$, which is positive: **we obtain the required inequality**.

   c. We add up the ~n~ inequalities. On the right, $\dfrac{1}{n}$ appears ~n~ times and the sum of the probabilities is ~1~:

      $$\dfrac{1}{\ln(2)}\left(n\times\dfrac{1}{n}-1\right)=0$$

      **So the sum on the left is less than or equal to ~0~.**

   d. For each probability $p_i$:

      $$p_i\log_2\left(\dfrac{1}{np_i}\right)=-p_i\log_2(p_i)-p_i\log_2(n)$$

      We add up. The sum of the $-p_i\log_2(p_i)$ is ~H~. The sum of the $p_i\log_2(n)$ is $\log_2(n)$, because the sum of the probabilities is ~1~. We obtain $H-\log_2(n)$. By question 3) c), $H-\log_2(n)\leqslant0$, so **$H\leqslant\log_2(n)$**.

   e. If each probability is $\dfrac{1}{n}$, each amount of information is $-\log_2\left(\dfrac{1}{n}\right)=\log_2(n)$, and so is their mean: **$H=\log_2(n)$**. The bound is reached: the entropy is as large as possible when all the values are equally likely, that is when the result is hardest to predict.

4.
   a. We split up the message: 0, then 10, then 0, then 110, then 111. **We read A B A C D.**

   b. Average length:

      $$\dfrac{1}{2}\times1+\dfrac{1}{4}\times2+\dfrac{1}{8}\times3+\dfrac{1}{8}\times3=1.75$$

      The words have **~1.75~ digits on average**. With words of equal length, a single digit gives only two words, 0 and 1, whereas we need four. Two digits are enough: 00, 01, 10 and 11. **The smallest possible length is ~2~.**

   c. The amounts of information of the four symbols are ~1~, ~2~, ~3~ and ~3~ bits: exactly the lengths of the words. So the entropy is the same mean: **~H=1.75~ bits**.

      The average length is equal to the entropy. By the accepted result, no code of this type does better: **the code in the table is the best possible**. It gives the shortest words to the most frequent symbols.

5.
   a. Each question has ~2~ possible answers, so ~k~ questions give **$2^k$ sequences of answers**. If two characters give the same sequence of answers, we cannot tell them apart. So with ~20~ questions, we can distinguish at most **$2^{20}=1048576$ characters**.

   b. We need at least as many sequences of answers as characters: $2^k\geqslant10^6$. The function $\log_2$ is increasing, so $k\geqslant\log_2(10^6)$. Now $\log_2(10^6)=\dfrac{6\ln(10)}{\ln(2)}\approx19.93$. **At least ~20~ questions are needed.**

   c. An answer has only two values, so its entropy is at most ~1~: **an answer provides at most ~1~ bit on average**. This maximum is reached when "yes" and "no" are equally likely: **a good question splits the remaining characters into two halves**. With questions of this kind, ~20~ are enough for one million characters, because $10^6\leqslant2^{20}$.

6.
   a. There are three results: the balance tips to the left, it tips to the right, or it stays level. By question 3) with ~n=3~, **a weighing provides at most $\log_2(3)\approx1.585$ bits on average**.

   b. The ~9~ numbers are equally likely. By question 3) e), the entropy is:

      $$\log_2(9)=\log_2(3^2)=2\log_2(3)\approx3.170$$

      **This is twice the maximum information from one weighing.**

   c. A weighing has three results, so it distinguishes at most three cases. But there are ~9~: **at least two weighings are needed**.

      Two weighings are enough. In each one, the three results must be equally likely, to provide as much information as possible:

      - **first weighing**: we place ~3~ coins against ~3~ others. If the balance tips, the heavy coin is among the ~3~ on the lower side. If it stays level, the heavy coin is among the ~3~ coins left aside;
      - **second weighing**: we take these ~3~ coins and compare ~2~ of them. If the balance tips, the heavy coin is on the lower side. If it stays level, it is the third one.
