If the number of occurrences is inversely proportional to the rank, the logarithms must give a line with gradient ~-1~. We then only have to see whether the points lie on a line.

1.
   a. We obtain:

      | $x$ | $y$ | $x\times y$ |
      | --- | --- | --- |
      | $10$ | $1\,822$ | $18\,220$ |
      | $20$ | $1\,104$ | $22\,080$ |
      | $50$ | $445$ | $22\,250$ |
      | $100$ | $178$ | $17\,800$ |
      | $200$ | $78$ | $15\,600$ |
      | $500$ | $29$ | $14\,500$ |
      | $1\,000$ | $14$ | $14\,000$ |
      | $2\,000$ | $7$ | $14\,000$ |

      The rank is multiplied by ~200~ between the first row and the last one. Yet the products stay of the same order, between $14\,000$ and $22\,250$. **The result supports Zipf's idea, but only "roughly":** the products are not equal.
   b. The points are squeezed against the vertical axis, then against the horizontal axis. **The values have sizes that are too different** for us to recognise the shape of the curve.

2.
   a. The logarithm of a quotient is a difference:

      $$\ln(y)=\ln(C)-\ln(x)$$

      **The points $(\ln(x)\,;\ln(y))$ lie on a line with gradient ~-1~** and intercept $\ln(C)$.
   b. We have $\ln(x^s)=\ln\left(e^{s\ln(x)}\right)=s\ln(x)$, so:

      $$\ln(y)=\ln(C)-s\ln(x)$$

      **The points lie on a line with gradient ~-s~.** Zipf's idea corresponds to ~s=1~.

3.
   a. We obtain:

      | $x$ | $y$ | $t=\ln(x)$ | $z=\ln(y)$ |
      | --- | --- | --- | --- |
      | $10$ | $1\,822$ | $2.30$ | $7.51$ |
      | $20$ | $1\,104$ | $3.00$ | $7.01$ |
      | $50$ | $445$ | $3.91$ | $6.10$ |
      | $100$ | $178$ | $4.61$ | $5.18$ |
      | $200$ | $78$ | $5.30$ | $4.36$ |
      | $500$ | $29$ | $6.21$ | $3.37$ |
      | $1\,000$ | $14$ | $6.91$ | $2.64$ |
      | $2\,000$ | $7$ | $7.60$ | $1.95$ |

   b. The calculator gives **$z=-1.086t+10.17$** and **$r\approx-0.999$**. In the figure, the equation shown is that of this line, with ~x~ and ~y~ instead of ~t~ and ~z~.

      ```nuage
      titre: Scatter plot of (t, z) and its line
      nom x: t = ln(x)
      nom y: z = ln(y)
      x: 2.30 ; 3.00 ; 3.91 ; 4.61 ; 5.30 ; 6.21 ; 6.91 ; 7.60
      y: 7.51 ; 7.01 ; 6.10 ; 5.18 ; 4.36 ; 3.37 ; 2.64 ; 1.95
      ajustement: affine
      description: The eight points lie almost on the decreasing line.
      ```

   c. The points $(t\,;z)$ are almost aligned, and the gradient is close to ~-1~. **The data are compatible with Zipf's idea, for these eight ranks.** This is not a proof: eight well-aligned points say nothing about the other ranks.

4.
   a. We have $\ln(y)=-1.086\ln(x)+10.17$, so:

      $$\begin{align*} y &= e^{10.17}\times e^{-1.086\ln(x)} \\ &= \dfrac{e^{10.17}}{x^{1.086}} \end{align*}$$

      Now $e^{10.17}\approx26\,100$, so **$y\approx\dfrac{26\,100}{x^{1.086}}$**.
   b. Replacing ~x~ with ~2x~ multiplies $x^{1.086}$ by $2^{1.086}$. So the number ~y~ is multiplied by:

      $$\dfrac{1}{2^{1.086}}\approx0.47$$

      **When the rank is twice as large, the number of occurrences is multiplied by about ~0.47~**, a little less than one half.

5.
   a. We calculate:

      $$\dfrac{26\,100}{300^{1.086}}\approx53$$

      $$\dfrac{26\,100}{5\,000^{1.086}}\approx2.5$$

      **The predictions are good:** ~53~ for ~49~ real occurrences, and ~2.5~ for ~3~. Rank ~300~ is an interpolation. Rank $5\,000$ is an extrapolation, because the table stops at rank $2\,000$.
   b. We calculate:

      $$\dfrac{26\,100}{1^{1.086}}=26\,100$$

      $$\dfrac{26\,100}{5^{1.086}}\approx4\,550$$

      At rank ~1~, the model predicts about four times too many occurrences ($26\,100$ instead of $6\,316$). At rank ~5~, it still predicts far too many ($4\,550$ instead of $2\,940$). **The law describes the very first ranks badly.** Here too, we are extrapolating: the table starts at rank ~10~.
   c. A single occurrence means ~y=1~, so ~z=0~. We solve $-1.086t+10.17=0$:

      $$t=\dfrac{10.17}{1.086}$$

      $$x=e^t\approx11\,700$$

      **The model predicts a single occurrence around rank $11\,700$.** This is the right order of magnitude: the novel has $14\,639$ different words. The $7\,212$ words that occur only once take up ranks $7\,428$ to $14\,639$, and $11\,700$ is one of them.

6. **It is useful to start with the most frequent words:** one hundred words are enough to cover more than half of the text. **But rare words carry the meaning:** knowing "of", "to" and "a" is not enough to understand a sentence. For the other novel, the gradient ~-1.10~ is close to ~-1.086~. **So the regularity is not specific to a single book.** Yet two novels by the same author are not enough to speak about all texts.
