The idea: a line summarises almost aligned points well, but only where there are points. The further away we go, the less we can trust it.

1.
   a. The sum of the values of ~x~ is ~291~ and the sum of the values of ~y~ is ~88.65~:

      $$\dfrac{291}{9}\approx32.3$$

      $$\dfrac{88.65}{9}=9.85$$

      **The mean point has coordinates $(32.3\,;9.85)$ approximately.**
   b. The calculator gives $a\approx-0.00577$ and $b\approx10.0367$. **The equation of the line is ~y=-0.0058x+10.037~.**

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

   c. The gradient is ~-0.0058~. **On average, the record goes down by ~0.0058~ s per year.** In ten years, this makes ~0.058~ s, that is, **about ~6~ hundredths of a second**.

2.
   a. In 1980, ~x=20~:

      $$-0.0058\times20+10.037=9.921$$

      **The line gives about ~9.92~ s.** The year 1980 is between 1968 and 2007: **it is an interpolation**. The real record was still ~9.95~ s. The difference is ~3~ hundredths. Indeed, a record stays in place until the next one, whereas the line goes down all the time.
   b. In 2009, ~x=49~:

      $$-0.0058\times49+10.037=9.7528$$

      **The line gives about ~9.75~ s.**
   c. We look for ~x~ such that the line gives ~9.58~:

      $$\begin{align*} -0.0058x+10.037 &= 9.58 \\ -0.0058x &= -0.457 \\ x &= \dfrac{0.457}{0.0058} \end{align*}$$

      We find $x\approx78.8$, and ~1960+78.8=2038.8~. **This time would have been reached around 2039, thirty years later.** The line did not see Usain Bolt coming.

      And since then? At the end of 2025, ~9.58~ s is still the record, whereas the line gives ~9.66~ s for 2025.

      Source: World Athletics, ratified world records.

3.
   a. In 2960, ~x=1000~:

      $$-0.0058\times1\,000+10.037=4.237$$

      **The line predicts ~4.237~ s.** Speed is distance divided by time:

      $$\dfrac{100}{4.237}\approx23.6$$

      $$\dfrac{100}{4.237}\times3.6\approx85$$

      **That is about ~23.6~ m/s, or ~85~ km/h**: the speed of a car.
   b. We isolate ~x~:

      $$\begin{align*} -0.0058x+10.037 &= 0 \\ 0.0058x &= 10.037 \\ x &= \dfrac{10.037}{0.0058} \end{align*}$$

      We find $x\approx1\,731$, and ~1960+1731=3691~. **Around the year 3691, people would run the ~100~ m in ~0~ seconds!** This is absurd.
   c. **No.** The line describes forty years of records fairly well, but not the following centuries. The human body has limits, the line has none.

4.
   a. We put the terms in ~t~ on one side and the numbers on the other:

      $$\begin{align*} -0.01682t+12.385 &= -0.011t+10.916 \\ 12.385-10.916 &= 0.01682t-0.011t \\ 1.469 &= 0.00582t \\ t &= \dfrac{1.469}{0.00582} \end{align*}$$

      **We find $t\approx252.4$.** The lines cross during 2152. At the 2152 Games, ~t=252~: this is just before, and the men's champion is still slightly faster. At the next Games, ~t=256~:

      $$h(256)=8.1$$

      $$f(256)\approx8.079$$

      **According to these lines, the first Games where the women's champion would be faster are those of 2156.**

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

   b. We replace ~t~ with ~124~:

      $$h(124)=-0.011\times124+10.916\approx9.55$$

      $$f(124)=-0.01682\times124+12.385\approx10.30$$

      The real times are longer: ~9.79~ s instead of ~9.55~ s, and ~10.72~ s instead of ~10.30~ s. **After only twenty years, both lines are already too optimistic.**
   c. We solve ~f(t)=0~:

      $$\begin{align*} -0.01682t+12.385 &= 0 \\ t &= \dfrac{12.385}{0.01682} \end{align*}$$

      We find $t\approx736$, and ~1900+736=2636~. **The women's champion would run the ~100~ m in ~0~ seconds around 2636**: this is impossible, so the line stops being valid long before then.

      The prediction for 2156 is an extrapolation of ~152~ years, based on about a century of data. **We cannot rely on it, even though it was published in a great journal.** In fact, other researchers immediately criticised this method in the same journal.
