The idea: when you move into a new band, the new rate applies only to the euros above the threshold. The euros below it are taxed as before.

1.
   a. With $29\,900$ €, Léa pays nothing on the first $12\,000$ euros. She pays ~11~ % on the rest, that is on $29\,900-12\,000=17\,900$ euros. Now $0.11\times17\,900=1\,969$. **Her tax is $1\,969$ €.**
   b. With $30\,100$ €, the ~11~ % band is full: it holds $30\,000-12\,000=18\,000$ euros. There are also ~100~ euros in the ~30~ % band. The tax, in euros, is:

      $$\begin{align*} 0.11\times18\,000+0.30\times100 &= 1\,980+30 \\ &= 2\,010 \end{align*}$$

      **Her new tax is $2\,010$ €.**

   c. The tax goes up by $2\,010-1\,969=41$ euros. The income goes up by ~200~ euros, and ~200-41=159~. **She has ~159~ € more left: she does not lose money.**

2.
   a. Max applies a single rate to the whole income: ~11~ % for $29\,900$ €, then ~30~ % for $30\,100$ €.

      | Income (€) | $29\,900$ | $30\,100$ |
      | --- | --- | --- |
      | Tax according to Max (€) | $3\,289$ | $9\,030$ |
      | Amount left according to Max (€) | $26\,611$ | $21\,070$ |

      For example, $0.11\times29\,900=3\,289$ and $29\,900-3\,289=26\,611$.

   b. $26\,611-21\,070=5\,541$. **According to Max, Léa would lose $5\,541$ €.** This is the fear behind the sentence at the start.

      **Max is wrong: the rate of ~30~ % does not apply to the whole income.** It applies only to the euros above $30\,000$ €. For Léa, that is ~100~ €, not $30\,100$ €.

3.
   a. You pay ~11~ % on the part of the income above $12\,000$ €. This part is $x-12\,000$. So:

      $$\begin{align*} f(x) &= 0.11(x-12\,000) \\ &= 0.11x-0.11\times12\,000 \\ &= 0.11x-1\,320 \end{align*}$$

   b. The tax on the first $30\,000$ euros is $1\,980$ €: this is the calculation $0.11\times18\,000$ from question 1) b). Then you pay ~30~ % on the part above $30\,000$ €:

      $$\begin{align*} f(x) &= 1\,980+0.30(x-30\,000) \\ &= 1\,980+0.30x-9\,000 \\ &= 0.30x-7\,020 \end{align*}$$

   c. We replace ~x~ with $30\,000$ in both expressions:

      $$\begin{align*} 0.11\times30\,000-1\,320 &= 1\,980 \\ 0.30\times30\,000-7\,020 &= 1\,980 \end{align*}$$

      **Both give $1\,980$ €: the tax does not jump when the band changes.**

      The gradient ~0.30~ tells us how much the tax goes up when the income goes up by ~1~ €. **Each extra euro earned costs ~30~ cents in tax.** This is the marginal rate, ~30~ %.

4.
   a. We work out ~x-f(x)~ in each band, taking care with the brackets.

      Between $12\,000$ and $30\,000$:

      $$\begin{align*} g(x) &= x-(0.11x-1\,320) \\ &= 0.89x+1\,320 \end{align*}$$

      Between $30\,000$ and $80\,000$:

      $$\begin{align*} g(x) &= x-(0.30x-7\,020) \\ &= 0.70x+7\,020 \end{align*}$$

      Above $80\,000$:

      $$\begin{align*} g(x) &= x-(0.41x-15\,820) \\ &= 0.59x+15\,820 \end{align*}$$

   b. The gradients ~0.89~, ~0.70~ and ~0.59~ are all positive: ~g~ is increasing in each of these bands. In the first band, there is no tax and ~g(x)=x~: ~g~ is increasing there too. Since there is no jump, ~g~ is increasing everywhere.

      **No: with this tax, if you earn more, you always keep more.** But each extra euro brings in less and less: ~89~ cents, then ~70~, then ~59~.

   c. We use the expression for the right band. For example, $f(80\,000)=0.30\times80\,000-7\,020=16\,980$ and $f(100\,000)=0.41\times100\,000-15\,820=25\,180$.

      | $x$ | $12\,000$ | $30\,000$ | $80\,000$ | $100\,000$ |
      | --- | --- | --- | --- | --- |
      | $f(x)$ | $0$ | $1\,980$ | $16\,980$ | $25\,180$ |

      We plot the points, add the origin, then join them with line segments. On the graph, both axes are in thousands of euros.

      ```courbe
      x: 0 ; 105
      y: 0 ; 28
      grille: 10 ; 4
      axes: x = income (thousand €) ; y = tax (thousand €)
      f(x) = 0*x sur [0 ; 12]   bleu
      g(x) = 0.11*x-1.32 sur [12 ; 30]   orange
      h(x) = 0.3*x-7.02 sur [30 ; 80]   violet
      k(x) = 0.41*x-15.82 sur [80 ; 100]   vert
      points: A(12 ; 0), B(30 ; 1.98), C(80 ; 16.98), D(100 ; 25.18)
      taille: moyenne
      description: Graph made of four line segments, one per tax band, steeper and steeper. It joins the points (0 ; 0), A(12 ; 0), B(30 ; 1.98), C(80 ; 16.98) and D(100 ; 25.18).
      ```

      The segments get steeper and steeper: the rate goes up with each band. But they follow on from one another with no jump.

5.
   a. $40\,000$ is between $30\,000$ and $80\,000$. So the tax is:

      $$f(40\,000)=0.30\times40\,000-7\,020=4\,980$$

      We divide the tax by the income:

      $$\dfrac{4\,980}{40\,000}=0.1245$$

      **The tax is $4\,980$ €, and the average rate is ~12.45~ %.** It is much lower than the marginal rate, ~30~ %, because a large part of the income is taxed at ~0~ % or ~11~ %.

   b. The tax is equal to ~10~ % of the income, that is ~0.10x~. We solve the equation:

      $$\begin{align*} 0.30x-7\,020 &= 0.10x \\ 0.20x &= 7\,020 \\ x &= 35\,100 \end{align*}$$

      This income is indeed between $30\,000$ and $80\,000$. The tax is $0.10\times35\,100=3\,510$. **This person has an income of $35\,100$ € and pays $3\,510$ € in tax.**

6.
   a. For $30\,000$ €, the tax is $1\,980$ € and the benefit is paid:

      $$30\,000-1\,980+600=28\,620$$

      For $30\,100$ €, the tax is $2\,010$ € and there is no longer any benefit:

      $$30\,100-2\,010=28\,090$$

      **There is $28\,620$ € left in the first case and $28\,090$ € in the second.** This time, by earning ~100~ € more, you keep ~530~ € less!

   b. Above $30\,000$ €, there is no longer any benefit and the amount left is $0.70x+7\,020$ euros. We look for ~x~ such that:

      $$\begin{align*} 0.70x+7\,020 &\geqslant 28\,620 \\ 0.70x &\geqslant 21\,600 \\ x &\geqslant \dfrac{21\,600}{0.70} \end{align*}$$

      Now $\dfrac{21\,600}{0.70}\approx30\,857.14$. The first whole number that works is $30\,858$. Check: $0.70\times30\,858+7\,020=28\,620.60$, whereas $0.70\times30\,857+7\,020=28\,619.90$.

      **An income of at least $30\,858$ € is needed to stop losing out.**

      **It is not the tax band that makes you lose money: it is the benefit, which stops all at once.** The tax itself goes up little by little.
