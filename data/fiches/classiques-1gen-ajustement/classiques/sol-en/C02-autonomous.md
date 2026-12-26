The idea: a line summarises almost aligned points well, but only where there are points. So we compare its predictions with reality, then we look at what it says very far away.

1. The calculator gives $a\approx-0.00577$ and $b\approx10.0367$. **The equation of the line is ~y=-0.0058x+10.037~.**

   ```nuage
   titre: The records and the line of best fit
   nom x: years since 1960
   nom y: record (s)
   x: 8 ; 23 ; 28 ; 31 ; 34 ; 36 ; 39 ; 45 ; 47
   y: 9.95 ; 9.93 ; 9.92 ; 9.86 ; 9.85 ; 9.84 ; 9.79 ; 9.77 ; 9.74
   ajustement: affine
   arrondi: 4
   description: The nine points are close to the line, which goes down.
   ```

   The number ~a~ is the gradient. **On average, the record goes down by ~0.0058~ s per year**, that is, about ~6~ hundredths of a second in ten years.

2.
   a. In 2009, ~x=49~:

      $$-0.0058\times49+10.037=9.7528$$

      **The line predicted about ~9.75~ s.** Usain Bolt ran much faster.
   b. We look for ~x~ such that the line gives ~9.58~:

      $$\begin{align*} -0.0058x+10.037 &= 9.58 \\ -0.0058x &= -0.457 \\ x &= \dfrac{0.457}{0.0058} \end{align*}$$

      We find $x\approx78.8$, and ~1960+78.8=2038.8~. **This time would have been reached around 2039, thirty years later.** Even two years after the last data point, the line can be clearly wrong.

      And since then? At the end of 2025, ~9.58~ s is still the record, whereas the line gives ~9.66~ s for 2025.

      Source: World Athletics, ratified world records.

3. We look for ~x~ such that the line gives ~0~:

   $$\begin{align*} -0.0058x+10.037 &= 0 \\ 0.0058x &= 10.037 \\ x &= \dfrac{10.037}{0.0058} \end{align*}$$

   We find $x\approx1\,731$, and ~1960+1731=3691~. **Around the year 3691, people would run the ~100~ m in ~0~ seconds!** This is absurd.

   **The line can describe forty years of records, but not the following centuries.** The human body has limits, the line has none.

4.
   a. First, we look for the moment when the two times are equal:

      $$\begin{align*} -0.01682t+12.385 &= -0.011t+10.916 \\ 12.385-10.916 &= 0.01682t-0.011t \\ 1.469 &= 0.00582t \\ t &= \dfrac{1.469}{0.00582} \end{align*}$$

      We find $t\approx252.4$: the lines cross during 2152. We calculate the times at the 2152 Games (~t=252~), then at the 2156 Games (~t=256~):

      | Games | $h(t)$ (s) | $f(t)$ (s) |
      | --- | --- | --- |
      | 2152 | $8.144$ | $8.146$ |
      | 2156 | $8.100$ | $8.079$ |

      In 2152, the men's champion is still slightly faster. **According to these lines, the first Games where the women's champion would be faster are those of 2156.**

      ```courbe
      x: 0 ; 330
      y: 6 ; 13
      grille: 50 ; 1
      axes: x = t ; y = Time (s)
      h(x) = -0.011*x+10.916   bleu   nom=h
      f(x) = -0.01682*x+12.385   orange   nom=f
      points: I(252.4 ; 8.14)
      description: Two lines going down. The line f for the women's champions starts higher, goes down faster and crosses the line h for the men's champions at the point I, whose x-coordinate is about 252.4.
      ```

   b. In 2024, ~t=124~:

      $$h(124)=-0.011\times124+10.916\approx9.55$$

      $$f(124)=-0.01682\times124+12.385\approx10.30$$

      The real times are longer: ~9.79~ s instead of ~9.55~ s, and ~10.72~ s instead of ~10.30~ s. After only twenty years, both lines are already too optimistic.

      Yet the prediction for 2156 is an extrapolation of ~152~ years, based on about a century of data. **We cannot rely on it, even though it was published in a great journal.** In fact, other researchers immediately criticised this method in the same journal.
