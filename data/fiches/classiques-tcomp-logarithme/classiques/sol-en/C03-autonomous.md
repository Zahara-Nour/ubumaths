We notice an addition when it is a large enough proportion of the mass. So the masses that we can tell apart form a geometric sequence, and the logarithm counts the steps.

1. For ~2~ kg, the threshold is $0.05\times2\,000=100$ g. Now ~60<100~: **we notice nothing**. For ~500~ g, the threshold is ~0.05*500=25~ g. Now ~60>=25~: **we notice the addition**.

   The smallest addition that we notice starting from $m_n$ is $0.05\,m_n$. So:

   $$m_{n+1}=m_n+0.05\,m_n=1.05\,m_n$$

   The sequence $(m_n)$ is geometric, with common ratio ~1.05~ and first term ~100~: **$m_n=100\times1.05^n$**.

   We look for the smallest ~n~ such that $100\times1.05^n\geqslant200$, that is $1.05^n\geqslant2$. The function $\ln$ is strictly increasing and the numbers are strictly positive:

   $$\begin{align*} 1.05^n\geqslant2 &\iff n\ln(1.05)\geqslant\ln(2) \\ &\iff n\geqslant\dfrac{\ln(2)}{\ln(1.05)} \end{align*}$$

   We divided by $\ln(1.05)$, which is strictly positive because ~1.05>1~. Now $\dfrac{\ln(2)}{\ln(1.05)}\approx14.21$. **It is step ~15~.**

2.
   a. We have $\dfrac{m_n}{100}=1.05^n$, so:

      $$E(m_n)=\dfrac{\ln(1.05^n)}{\ln(1.05)}=\dfrac{n\ln(1.05)}{\ln(1.05)}=n$$

      Let ~c>=1~ and ~x>=100~. Then:

      $$\begin{align*} E(cx) &= \dfrac{\ln(c)+\ln\left(\frac{x}{100}\right)}{\ln(1.05)} \\ &= \dfrac{\ln(c)}{\ln(1.05)}+E(x) \end{align*}$$

      So **$E(cx)-E(x)=\dfrac{\ln(c)}{\ln(1.05)}$, which depends only on ~c~**. **Each time the stimulus is multiplied by the same number, the sensation increases by the same amount.** For example, each time the mass doubles, we go up about ~14.2~ steps.

   b. We write $E(x)=\dfrac{1}{\ln(1.05)}\left(\ln(x)-\ln(100)\right)$. So:

      $$E'(x)=\dfrac{1}{x\ln(1.05)}\text{ and }E''(x)=-\dfrac{1}{x^2\ln(1.05)}$$

      Since $\ln(1.05)>0$, we have $E'(x)>0$ and $E''(x)<0$. **The function ~E~ is strictly increasing and concave on $[100\,;+\infty[$.** We calculate:

      $$E'(100)=\dfrac{1}{100\ln(1.05)}\approx0.205$$

      $$E'(1\,000)=\dfrac{1}{1\,000\ln(1.05)}\approx0.0205$$

      Starting from ~100~ g, one more gram means going up about ~0.205~ of a step; starting from ~1~ kg, it is ten times less. **The same amount added is noticed less and less.**

      In the figure, the masses of ~A~, ~B~, ~C~ and ~D~ double from one point to the next. Their levels of sensation are evenly spaced.

      ```courbe
      x: 0 ; 1000
      y: 0 ; 50
      grille: 100 ; 10
      axes: x = Mass (g) ; y = Level of sensation
      E(x) = ln(x/100)/ln(1.05) sur [100 ; 1000]   bleu
      points: A(100 ; 0), B(200 ; 14.21), C(400 ; 28.41), D(800 ; 42.62)
      taille: grande
      description: The blue curve of E, on the interval from 100 to 1000, rises more and more slowly. The points A, B, C and D have x-coordinates 100, 200, 400 and 800; their heights, about 0, 14.2, 28.4 and 42.6, are evenly spaced.
      ```

   c. We look for ~x~ such that ~E(x)=60~:

      $$\begin{align*} E(x)=60 &\iff \ln\left(\dfrac{x}{100}\right)=60\ln(1.05) \\ &\iff x=100\,\mathrm{e}^{60\ln(1.05)} \end{align*}$$

      This is $100\times1.05^{60}$, that is **about $1\,868$ g**.

3.
   a. We replace ~y~ with $\dfrac{y}{100}$:

      $$\begin{align*} M\left(\dfrac{y}{100}\right) &= -\dfrac{5}{\ln(100)}\left(\ln\left(\dfrac{y}{y_0}\right)-\ln(100)\right) \\ &= M(y)+5 \end{align*}$$

      **The magnitude increases by ~5~.** The brighter a celestial body, the smaller its magnitude.

   b. Let $y_1$ and $y_2$ be the brightnesses of two celestial bodies. We have:

      $$M(y_2)-M(y_1)=\dfrac{5}{\ln(100)}\ln\left(\dfrac{y_1}{y_2}\right)$$

      Let ~d~ be this difference. Then $\ln\left(\dfrac{y_1}{y_2}\right)=\dfrac{d\ln(100)}{5}$, so:

      $$\dfrac{y_1}{y_2}=\mathrm{e}^{\frac{d\ln(100)}{5}}$$

      Between Sirius and a star of magnitude ~6~, we have ~d=6-(-1.46)=7.46~. The quotient of the brightnesses is:

      $$\mathrm{e}^{\frac{7.46\ln(100)}{5}}\approx964$$

      **Sirius is about ~964~ times brighter than a barely visible star.**

      Between the Sun and the full Moon, we have ~d=-12.7-(-26.7)=14~. The quotient of the brightnesses is:

      $$\mathrm{e}^{\frac{14\ln(100)}{5}}\approx398\,000$$

      **The Sun is about $400\,000$ times brighter than the full Moon.**

   c. Let ~y~ be the brightness of one of the two stars: ~M(y)=3~. The brightness of the pair is ~2y~. So:

      $$M(2y)=M(y)-\dfrac{5\ln(2)}{\ln(100)}\approx2.25$$

      **The magnitude of the pair is about ~2.25~**, and not ~6~: it is the brightnesses that add up, not the magnitudes.

4. In the table, the stimulus doubles from one row to the next. According to Fechner, the sensation should then always increase by the same amount, by question 2) a). According to Stevens:

   $$\begin{align*} F(2x) &= k\,\mathrm{e}^{a\ln(2)+a\ln(x)} \\ &= \mathrm{e}^{a\ln(2)}\times F(x) \end{align*}$$

   The sensation should always be multiplied by the same number, $\mathrm{e}^{a\ln(2)}$. We compare each sensation with the previous one:

   | Stimulus | Difference | Quotient |
   | --- | --- | --- |
   | from $1$ to $2$ | $3.2$ | $1.32$ |
   | from $2$ to $4$ | $4.2$ | $1.32$ |
   | from $4$ to $8$ | $5.6$ | $1.32$ |
   | from $8$ to $16$ | $7.3$ | $1.32$ |

   The differences are not constant. The quotients, rounded to the nearest hundredth, are all equal. **Stevens's law fits best.**

   We have $F(1)=k\,\mathrm{e}^{a\ln(1)}=k$, so **~k=10~**. Moreover, $\mathrm{e}^{a\ln(2)}\approx1.32$, so $a\ln(2)\approx\ln(1.32)$ and:

   $$a\approx\dfrac{\ln(1.32)}{\ln(2)}\approx0.40$$

   The stimulus ~32~ is twice ~16~. So we predict $30.3\times1.32\approx40$. **The predicted sensation is about ~40~.**

   Finally, $F(x)=k\,\mathrm{e}^{a\ln(x)}$, with ~k>0~. So **$\ln(F(x))=\ln(k)+a\ln(x)$: it is a linear function of $\ln(x)$**. If we plot the points with first coordinate $\ln(x)$ and second coordinate $\ln(F(x))$, **they lie on a straight line**, with gradient ~a~.
