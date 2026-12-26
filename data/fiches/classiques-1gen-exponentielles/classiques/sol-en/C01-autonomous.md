The idea: successive increases do not add up. We multiply the multipliers.

1.
   a. An increase of ~1~ % multiplies the capital by ~1.01~. There are ~12~ increases in one year, and $1.01^{12}\approx1.1268$. **The annual rate of A is about ~12.68~ %. Tom is wrong**: the interest from the first months earns interest itself.
   b. Let ~c~ be the monthly multiplier we want, with ~c>0~. In ~12~ months, the capital is multiplied by $c^{12}$. We want an increase of ~12~ %:

      $$\begin{align*} c^{12} &= 1.12 \\ c &= 1.12^{1/12}\approx1.0095 \end{align*}$$

      **The monthly rate that gives ~12~ % per year is about ~0.95~ %.**

2. Each month, the debt is multiplied by ~1.02~. In one year, it is multiplied by $1.02^{12}\approx1.2682$. **The debt increases by about ~26.82~ %, not ~24~ %.** We pay interest on the interest: the advert makes the loan look cheaper than it is.

3.
   a. Six months is ~0.5~ of a year.

      $$\begin{align*} f(0.5) &= 1\,000\times1.12^{0.5}\approx1\,058.30 \\ g(0.5) &= 1\,000+120\times0.5=1\,060 \end{align*}$$

      **After six months, ~g~ gives more**, by only about ~1.70~ €.

      $$\begin{align*} f(5) &= 1\,000\times1.12^5\approx1\,762.34 \\ g(5) &= 1\,000+120\times5=1\,600 \end{align*}$$

      **After five years, ~f~ gives more**, by about ~162.34~ €.

      ```courbe
      x: 0 ; 5.5
      y: 900 ; 1900
      grille: 1 ; 100
      axes: x = time (years) ; y = value (€)
      f(x) = 1000*1.12^x sur [0 ; 5]   bleu   nom=f
      g(x) = 1000+120*x sur [0 ; 5]   orange pointillé   nom=g
      taille: moyenne
      description: The curve of f and the straight line of g, dashed, start at 1000 and both pass through 1120 after one year. Almost identical up to then, they move apart afterwards. The curve of f is above.
      ```

      The two functions give the same value after one year: $1\,120$ €. After that, ~f~ is above and the gap grows.

   b. Since ~1.12>1~, the function ~f~ is increasing. We first try whole numbers of years:

      $$\begin{align*} f(6) &\approx 1\,973.82 \\ f(7) &\approx 2\,210.68 \end{align*}$$

      The change happens between ~6~ and ~7~ years. We go month by month. One month is $\dfrac{1}{12}$ of a year:

      $$\begin{align*} f\left(6+\dfrac{1}{12}\right) &\approx 1\,992.55 \\ f\left(6+\dfrac{2}{12}\right) &\approx 2\,011.46 \end{align*}$$

      **Investment B is worth more than $2\,000$ € after ~6~ years and ~2~ months.** The capital has then doubled.

4. We multiply the three multipliers:

   $$1.08\times0.95\times1.12=1.14912$$

   The mean annual multiplier is the positive number whose cube is ~1.14912~:

   $$1.14912^{1/3}\approx1.0474$$

   **The mean annual growth rate is about ~4.74~ %.** The average of the three rates is $\dfrac{8-5+12}{3}=5$. **This is not the mean annual growth rate**: with ~5~ % per year, the capital would be multiplied by $1.05^3\approx1.1576$, which is too much.
