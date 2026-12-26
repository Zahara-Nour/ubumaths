The idea: when you move into a new band, the new rate applies only to the euros above the threshold. The euros below it are taxed as before.

1.
   a. Before the pay rise, Léa pays ~11~ % on the part of her income above $12\,000$ €, that is on $29\,900-12\,000=17\,900$ euros. Her tax is $0.11\times17\,900=1\,969$ euros.

      After the pay rise, her income is $30\,100$ €. She pays ~11~ % on $18\,000$ euros, then ~30~ % on the ~100~ euros above $30\,000$ €:

      $$\begin{align*} 0.11\times18\,000+0.30\times100 &= 1\,980+30 \\ &= 2\,010 \end{align*}$$

      The tax goes from $1\,969$ € to $2\,010$ €: it goes up by $2\,010-1\,969=41$ euros. Now ~200-41=159~. **Léa has ~159~ € more left: she does not lose money.**

   b. Max applies a single rate to the whole income: ~11~ % for $29\,900$ €, then ~30~ % for $30\,100$ €.

      | Income (€) | $29\,900$ | $30\,100$ |
      | --- | --- | --- |
      | Tax according to Max (€) | $3\,289$ | $9\,030$ |
      | Amount left according to Max (€) | $26\,611$ | $21\,070$ |

      $26\,611-21\,070=5\,541$. **According to Max, Léa would lose $5\,541$ €.** His mistake: he applies the rate of ~30~ % to the whole income. This rate applies only to the euros above $30\,000$ €, that is ~100~ € for Léa.

2.
   a. **Between ~0~ and $12\,000$, there is no tax: ~f(x)=0~.**

      Between $12\,000$ and $30\,000$, you pay ~11~ % on the part above $12\,000$ €:

      $$\begin{align*} f(x) &= 0.11(x-12\,000) \\ &= 0.11x-1\,320 \end{align*}$$

      Between $30\,000$ and $80\,000$, the ~11~ % band is full and costs $0.11\times18\,000=1\,980$ euros. We add ~30~ % of the part above $30\,000$ €:

      $$\begin{align*} f(x) &= 1\,980+0.30(x-30\,000) \\ &= 1\,980+0.30x-9\,000 \\ &= 0.30x-7\,020 \end{align*}$$

      We check where the band changes. For $12\,000$ €, the first expression gives ~0~, and so does the second:

      $$0.11\times12\,000-1\,320=0$$

      For $30\,000$ €, the second and third give:

      $$\begin{align*} 0.11\times30\,000-1\,320 &= 1\,980 \\ 0.30\times30\,000-7\,020 &= 1\,980 \end{align*}$$

      **The expressions give the same tax: there is no jump when the band changes.** Here is the graph of ~f~, with both axes in thousands of euros.

      ```courbe
      x: 0 ; 85
      y: 0 ; 19
      grille: 10 ; 2
      axes: x = income (thousand €) ; y = tax (thousand €)
      f(x) = 0*x sur [0 ; 12]   bleu
      g(x) = 0.11*x-1.32 sur [12 ; 30]   orange
      h(x) = 0.3*x-7.02 sur [30 ; 80]   violet
      points: A(12 ; 0), B(30 ; 1.98), C(80 ; 16.98)
      taille: moyenne
      description: Graph made of three line segments, one per tax band, steeper and steeper. It joins the points (0 ; 0), A(12 ; 0), B(30 ; 1.98) and C(80 ; 16.98).
      ```

   b. In the first band, ~g(x)=x~. In the second:

      $$\begin{align*} g(x) &= x-(0.11x-1\,320) \\ &= 0.89x+1\,320 \end{align*}$$

      In the third:

      $$\begin{align*} g(x) &= x-(0.30x-7\,020) \\ &= 0.70x+7\,020 \end{align*}$$

      The gradients ~1~, ~0.89~ and ~0.70~ are positive: ~g~ is increasing in each band. The tax does not jump, so ~g~ does not jump either. **The function ~g~ is increasing from ~0~ to $80\,000$: with this tax, earning more always leaves you with more.** In the third band, each extra euro leaves you with ~70~ cents.

3. The tax is equal to ~10~ % of the income, that is ~0.10x~. The income is in the third band, so $f(x)=0.30x-7\,020$. We solve the equation:

   $$\begin{align*} 0.30x-7\,020 &= 0.10x \\ 0.20x &= 7\,020 \\ x &= 35\,100 \end{align*}$$

   This income is indeed between $30\,000$ and $80\,000$. The tax is $0.10\times35\,100=3\,510$. **This person has an income of $35\,100$ € and pays $3\,510$ € in tax.** Their marginal rate is ~30~ %. It is much higher than their average rate, because a large part of the income is taxed at ~0~ % or ~11~ %.

4.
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
