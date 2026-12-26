The idea: the mean shares out the sum of all the values, so a single huge value moves it a lot. The median depends only on the middle of the ordered data set.

1. **Before.** The sum of the nine incomes is $18\,000$ €, so the mean is $\dfrac{18\,000}{9}=2\,000$. The median is the fifth value, $2\,000$. A quarter of ~9~ is ~2.25~: $Q_1$ is the third value, $1\,600$. Three quarters of ~9~ is ~6.75~: $Q_3$ is the seventh one, $2\,300$. The interquartile range is $2\,300-1\,600=700$.

   **After.** The sum is $10\,018\,000$, so the mean is $\dfrac{10\,018\,000}{10}=1\,001\,800$. The median is half the sum of the fifth and the sixth values: $\dfrac{2\,000+2\,100}{2}=2\,050$. A quarter of ~10~ is ~2.5~: $Q_1$ is the third value, $1\,600$. Three quarters of ~10~ is ~7.5~: $Q_3$ is the eighth one, $2\,500$. The interquartile range is $2\,500-1\,600=900$.

   The calculator gives the standard deviations, about ~521~ € then about $2\,999\,400$ €. Here are all the results, in euros.

   | | Before | After |
   | --- | --- | --- |
   | Mean | $2\,000$ | $1\,001\,800$ |
   | Standard deviation (approximate) | $521$ | $2\,999\,400$ |
   | Median | $2\,000$ | $2\,050$ |
   | Interquartile range | $700$ | $900$ |

   **The mean and the standard deviation change enormously. The median and the interquartile range change little.** After the arrival, the mean no longer describes anybody: nine customers earn at most $3\,000$ €.

2. The sum of the ten incomes is $18\,000+x$.

   $$m(x)=\dfrac{18\,000+x}{10}=0.1x+1\,800$$

   We solve $m(x)=3\,000$:

   $$\begin{align*} 0.1x+1\,800 &= 3\,000 \\ 0.1x &= 1\,200 \\ x &= 12\,000 \end{align*}$$

   **We have $m(x)=0.1x+1\,800$. The new mean is $3\,000$ € if the tenth person earns $12\,000$ €.**

3. There are ~10~ values. The median is half the sum of the fifth and the sixth values of the ordered data set. For example, for $x=1\,000$, it is equal to $1\,900$, and for $x=1\,900$, to $1\,950$. We consider three cases.

   **If $x\leqslant1\,800$**, the middle values are $1\,800$ and $2\,000$. The median is $\dfrac{1\,800+2\,000}{2}=1\,900$.

   **If $1\,800\leqslant x\leqslant2\,100$**, the middle values are ~x~ and $2\,000$. The median is $\dfrac{2\,000+x}{2}$. Now:

   $$\begin{align*} 3\,800\leqslant 2\,000+x &\leqslant 4\,100 \\ 1\,900\leqslant \dfrac{2\,000+x}{2} &\leqslant 2\,050 \end{align*}$$

   **If $x\geqslant2\,100$**, the middle values are $2\,000$ and $2\,100$. The median is $\dfrac{2\,000+2\,100}{2}=2\,050$.

   **In all cases, the new median is in $[1\,900\,;2\,050]$**, while the mean always increases with ~x~. On the graph, the mean is the solid blue line. The median is the dashed red line.

   ```courbe
   x: 0 ; 4000
   y: 1700 ; 2300
   grille: 500 ; 100
   m(x) = 0.1*x+1800 sur [0 ; 4000]   bleu
   p(x) = 1900 sur [0 ; 1800]   rouge pointillé
   q(x) = 1000+0.5*x sur [1800 ; 2100]   rouge pointillé
   r(x) = 2050 sur [2100 ; 4000]   rouge pointillé
   taille: moyenne
   description: In blue, the mean: a segment that rises from 1800 to 2200 as x goes from 0 to 4000. In dashed red, the median: it is 1900 up to x = 1800, rises to 2050 at x = 2100, then stays constant.
   ```

4. **No, the customers cannot all earn strictly less than the mean.** Suppose that this is the case for ~N~ customers. By adding their incomes, we get a sum strictly less than ~N~ times the mean. But by definition, the sum is equal to ~N~ times the mean. This is impossible.

   **However, it is possible for all the customers except one.** In question 1), after the tenth person arrives, nine customers out of ten earn strictly less than the mean.
