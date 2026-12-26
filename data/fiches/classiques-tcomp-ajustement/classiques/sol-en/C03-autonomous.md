If the number of occurrences is inversely proportional to the rank, the logarithms must give a line with gradient ~-1~. We then only have to see whether the points lie on a line.

1. We have $\ln(x^s)=\ln\left(e^{s\ln(x)}\right)=s\ln(x)$, so:

   $$\ln(y)=\ln(C)-s\ln(x)$$

   **The points $(\ln(x)\,;\ln(y))$ lie on a line with gradient ~-s~.** For Zipf, ~y~ is inversely proportional to ~x~: $y=\dfrac{C}{x}$, so ~s=1~. **The expected gradient is ~-1~.**

2. We obtain:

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

   The calculator gives **$z=-1.086t+10.17$** and **$r\approx-0.999$**. In the figure, the equation shown is that of this line, with ~x~ and ~y~ instead of ~t~ and ~z~.

   ```nuage
   titre: Scatter plot of (t, z) and its line
   nom x: t = ln(x)
   nom y: z = ln(y)
   x: 2.30 ; 3.00 ; 3.91 ; 4.61 ; 5.30 ; 6.21 ; 6.91 ; 7.60
   y: 7.51 ; 7.01 ; 6.10 ; 5.18 ; 4.36 ; 3.37 ; 2.64 ; 1.95
   ajustement: affine
   description: The eight points lie almost on the decreasing line.
   ```

   The points are almost aligned, and the gradient is close to ~-1~. **The data are compatible with Zipf's idea, for these eight ranks.** This is not a proof: eight well-aligned points say nothing about the other ranks.

3. We have $\ln(y)=-1.086\ln(x)+10.17$, so:

   $$\begin{align*} y &= e^{10.17}\times e^{-1.086\ln(x)} \\ &= \dfrac{e^{10.17}}{x^{1.086}} \end{align*}$$

   Now $e^{10.17}\approx26\,100$, so **$y\approx\dfrac{26\,100}{x^{1.086}}$**. Replacing ~x~ with ~2x~ multiplies ~y~ by:

   $$\dfrac{1}{2^{1.086}}\approx0.47$$

   **When the rank doubles, the number of occurrences is multiplied by about ~0.47~**, a little less than one half.

4. At rank ~1~, the formula gives $26\,100$. At the other two ranks:

   $$\dfrac{26\,100}{300^{1.086}}\approx53$$

   $$\dfrac{26\,100}{5\,000^{1.086}}\approx2.5$$

   **The model is good at rank ~300~** (~53~ for ~49~ real occurrences), an interpolation, **and at rank $5\,000$** (~2.5~ for ~3~), an extrapolation. **It is poor at rank ~1~:** it predicts about four times too many occurrences. The law describes the very first ranks badly.

5. A single occurrence means ~y=1~, so ~z=0~. We solve $-1.086t+10.17=0$:

   $$t=\dfrac{10.17}{1.086}$$

   $$x=e^t\approx11\,700$$

   **The model predicts a single occurrence around rank $11\,700$.** This is the right order of magnitude: the novel has $14\,639$ different words. The $7\,212$ words that occur only once take up ranks $7\,428$ to $14\,639$, and $11\,700$ is one of them.
