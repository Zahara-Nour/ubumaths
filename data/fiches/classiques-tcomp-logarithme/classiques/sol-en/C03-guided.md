We notice an addition when it is a large enough proportion of the mass. So the masses that we can tell apart form a geometric sequence, and the logarithm counts the steps.

1.
   a. We have ~0.05*100=5~ and $0.05\times1\,000=50$. **Starting from ~100~ g, the threshold is ~5~ g; starting from ~1~ kg, it is ~50~ g.**
   b. For ~2~ kg, the threshold is $0.05\times2\,000=100$ g. Now ~60<100~: **we notice nothing**. For ~500~ g, the threshold is ~0.05*500=25~ g. Now ~60>=25~: **we notice the addition**. The same addition is felt or not depending on the starting mass.

2.
   a. The smallest addition that we notice starting from $m_n$ is $0.05\,m_n$. So:

      $$m_{n+1}=m_n+0.05\,m_n=1.05\,m_n$$

      **The sequence $(m_n)$ is geometric, with common ratio ~1.05~ and first term ~100~: $m_n=100\times1.05^n$.**

   b. We look for the smallest ~n~ such that $100\times1.05^n\geqslant200$, that is $1.05^n\geqslant2$. The function $\ln$ is strictly increasing and the numbers are strictly positive:

      $$\begin{align*} 1.05^n\geqslant2 &\iff n\ln(1.05)\geqslant\ln(2) \\ &\iff n\geqslant\dfrac{\ln(2)}{\ln(1.05)} \end{align*}$$

      We divided by $\ln(1.05)$, which is strictly positive because ~1.05>1~. Now $\dfrac{\ln(2)}{\ln(1.05)}\approx14.21$. **It is step ~15~.**

   c. We have $\dfrac{m_n}{100}=1.05^n$, so:

      $$E(m_n)=\dfrac{\ln(1.05^n)}{\ln(1.05)}=\dfrac{n\ln(1.05)}{\ln(1.05)}=n$$

      The number of steps between two masses is the difference between their levels. From ~100~ g to ~200~ g:

      $$E(200)-E(100)=\dfrac{\ln(2)}{\ln(1.05)}\approx14.2$$

      From ~200~ g to ~400~ g:

      $$\begin{align*} E(400)-E(200) &= \dfrac{\ln(4)-\ln(2)}{\ln(1.05)} \\ &= \dfrac{\ln(2)}{\ln(1.05)}\approx14.2 \end{align*}$$

      From ~100~ g to ~1~ kg:

      $$E(1\,000)-E(100)=\dfrac{\ln(10)}{\ln(1.05)}\approx47.2$$

      **There are about ~14.2~ steps in the first two cases, and about ~47.2~ in the third.** Going from ~200~ g to ~400~ g has the same effect as going from ~100~ g to ~200~ g, although twice as much is added.

3.
   a. We have $\ln(1)=0$, so **~E(100)=0~**. Let ~c>=1~ and ~x>=100~. Then:

      $$\begin{align*} E(cx) &= \dfrac{\ln(c)+\ln\left(\frac{x}{100}\right)}{\ln(1.05)} \\ &= \dfrac{\ln(c)}{\ln(1.05)}+E(x) \end{align*}$$

      So **$E(cx)-E(x)=\dfrac{\ln(c)}{\ln(1.05)}$, which depends only on ~c~**. For ~c=1.05~, this number is ~1~: **$E(1.05x)=E(x)+1$**. Adding ~5~% means going up one step.

      **“Each time the stimulus is multiplied by the same number, the sensation increases by the same amount.”** This is Fechner's law.

   b. We write $E(x)=\dfrac{1}{\ln(1.05)}\left(\ln(x)-\ln(100)\right)$. So:

      $$E'(x)=\dfrac{1}{x\ln(1.05)}\text{ and }E''(x)=-\dfrac{1}{x^2\ln(1.05)}$$

      Since $\ln(1.05)>0$, we have $E'(x)>0$ and $E''(x)<0$. **The function ~E~ is strictly increasing and concave on $[100\,;+\infty[$.** The sensation increases with the mass, but more and more slowly: **the same amount added is noticed less and less**.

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

   c. We calculate:

      $$E'(100)=\dfrac{1}{100\ln(1.05)}\approx0.205$$

      $$E'(1\,000)=\dfrac{1}{1\,000\ln(1.05)}\approx0.0205$$

      Starting from ~100~ g, one more gram means going up about ~0.205~ of a step. Starting from ~1~ kg, it means going up about ~0.0205~ of a step. **The sensation increases ten times more slowly at ~1~ kg than at ~100~ g.**

   d. We look for ~x~ such that ~E(x)=60~:

      $$\begin{align*} E(x)=60 &\iff \ln\left(\dfrac{x}{100}\right)=60\ln(1.05) \\ &\iff x=100\,\mathrm{e}^{60\ln(1.05)} \end{align*}$$

      This is $100\times1.05^{60}$, that is **about $1\,868$ g**. At step ~60~, the mass is almost ~19~ times greater than at step ~0~.

4.
   a. We replace ~y~ with $\dfrac{y}{100}$:

      $$\begin{align*} M\left(\dfrac{y}{100}\right) &= -\dfrac{5}{\ln(100)}\left(\ln\left(\dfrac{y}{y_0}\right)-\ln(100)\right) \\ &= M(y)+5 \end{align*}$$

      **The magnitude increases by ~5~.** Since $\ln$ is strictly increasing, the minus sign makes the function ~M~ strictly decreasing: **the brighter a celestial body, the smaller its magnitude**.

   b. Let $y_1$ and $y_2$ be the brightnesses of two celestial bodies. We have:

      $$M(y_2)-M(y_1)=\dfrac{5}{\ln(100)}\ln\left(\dfrac{y_1}{y_2}\right)$$

      Let ~d~ be this difference. Then $\ln\left(\dfrac{y_1}{y_2}\right)=\dfrac{d\ln(100)}{5}$, so:

      $$\dfrac{y_1}{y_2}=\mathrm{e}^{\frac{d\ln(100)}{5}}$$

      For ~d=1~, we find $\mathrm{e}^{\frac{\ln(100)}{5}}\approx2.51$. **One magnitude less means a brightness about ~2.51~ times greater.**

   c. The difference in magnitude is ~d=6-(-1.46)=7.46~. We calculate:

      $$\mathrm{e}^{\frac{7.46\ln(100)}{5}}\approx964$$

      **Sirius is about ~964~ times brighter than a barely visible star.**

   d. The difference in magnitude is ~d=-12.7-(-26.7)=14~. We calculate:

      $$\mathrm{e}^{\frac{14\ln(100)}{5}}\approx398\,000$$

      **The Sun is about $400\,000$ times brighter than the full Moon.** The magnitude scale sums up this enormous gap with the number ~14~.

   e. Let ~y~ be the brightness of one of the two stars: ~M(y)=3~. The brightness of the pair is ~2y~. So:

      $$M(2y)=M(y)-\dfrac{5\ln(2)}{\ln(100)}\approx2.25$$

      **The student is wrong: the magnitude is about ~2.25~.** It is the brightnesses that add up, not the magnitudes. The pair is brighter than a single star, so its magnitude is smaller than ~3~.

5.
   a. We have $\ln(2x)=\ln(2)+\ln(x)$. So:

      $$\begin{align*} F(2x) &= k\,\mathrm{e}^{a\ln(2)+a\ln(x)} \\ &= \mathrm{e}^{a\ln(2)}\times F(x) \end{align*}$$

      **The quotient is $\mathrm{e}^{a\ln(2)}$, that is $2^a$: it does not depend on ~x~.** For Stevens, when the stimulus doubles, it is the quotient of the sensations that is constant. For Fechner, it is their difference.

   b. We compare each sensation with the previous one:

      | Stimulus | Difference | Quotient |
      | --- | --- | --- |
      | from $1$ to $2$ | $3.2$ | $1.32$ |
      | from $2$ to $4$ | $4.2$ | $1.32$ |
      | from $4$ to $8$ | $5.6$ | $1.32$ |
      | from $8$ to $16$ | $7.3$ | $1.32$ |

      The stimulus doubles in each row. The differences are not constant: Fechner's law does not fit. The quotients, rounded to the nearest hundredth, are all equal. **Stevens's law fits best.**

   c. We have $F(1)=k\,\mathrm{e}^{a\ln(1)}=k$, so **~k=10~**. Moreover, $\mathrm{e}^{a\ln(2)}\approx1.32$, so $a\ln(2)\approx\ln(1.32)$ and:

      $$a\approx\dfrac{\ln(1.32)}{\ln(2)}\approx0.40$$

      The stimulus ~32~ is twice ~16~. So we predict $30.3\times1.32\approx40$. **The predicted sensation is about ~40~.** The stimulus is ~32~ times greater than ~1~, but the sensation is only ~4~ times greater.

   d. We have $F(x)=k\,\mathrm{e}^{a\ln(x)}$, with ~k>0~. So:

      $$\ln(F(x))=\ln(k)+a\ln(x)$$

      This is a linear function of $\ln(x)$. **The points lie on a straight line**, with gradient ~a~ and intercept $\ln(k)$. This is a simple way of recognising Stevens's law in data.
