The idea: successive increases do not add up. We multiply the multipliers.

1.
   a. An increase of ~1~ % multiplies the capital by ~1.01~. There are ~12~ increases in one year:

      $$1\,000\times1.01^{12}\approx1\,126.83$$

      **After one year, investment A is worth about $1\,126.83$ €.**

   b. In one year, the capital is multiplied by $1.01^{12}\approx1.1268$. **The annual rate of investment A is about ~12.68~ %.**
   c. Each month, the rate of ~1~ % applies to the starting capital **and** to the interest already earned. **The interest from the first months earns interest itself.** So the two investments are not the same: A earns more than B.

2.
   a. In ~12~ months, the capital is multiplied ~12~ times by ~c~, that is by $c^{12}$. An increase of ~12~ % multiplies it by ~1.12~. So $c^{12}=1.12$.

      The number ~c~ is the positive number whose power ~12~ is ~1.12~. **So $c=1.12^{1/12}$.**

   b. $1.12^{1/12}\approx1.0095$. **The monthly rate we want is about ~0.95~ %**, slightly less than ~1~ %.
   c. We multiply the exponents:

      $$\left(1.12^{1/12}\right)^{12}=1.12^1=1.12$$

      **In one year, the capital is indeed multiplied by ~1.12~: it increases by ~12~ %.**

3.
   a. Six months is ~0.5~ of a year. One year and three months is ~1.25~ years.

      $$\begin{align*} f(0.5) &= 1\,000\times1.12^{0.5}\approx1\,058.30 \\ f(1.25) &= 1\,000\times1.12^{1.25}\approx1\,152.19 \end{align*}$$

      **B is worth about $1\,058.30$ € after six months, and $1\,152.19$ € after one year and three months.**

   b. We use the property $a^{x+y}=a^x\times a^y$:

      $$\begin{align*} f(x+1) &= 1\,000\times1.12^{x+1} \\ &= 1\,000\times1.12^x\times1.12 \\ &= 1.12\times f(x) \end{align*}$$

      **The investment gains ~12~ % over any period of one year, whatever the starting date.** The multiplier is the same over equal lengths of time: this is the mark of exponential growth.

   c. Since ~1.12>1~, the function $x\mapsto1.12^x$ is increasing. Multiplying by $1\,000$, a positive number, does not change this. **The function ~f~ is increasing**: the value of the investment goes up all the time.

4.
   a. We get:

      | $x$ | $f(x)$ | $g(x)$ |
      | --- | --- | --- |
      | $0$ | $1\,000$ | $1\,000$ |
      | $0.5$ | $1\,058.30$ | $1\,060$ |
      | $1$ | $1\,120$ | $1\,120$ |
      | $2$ | $1\,254.40$ | $1\,240$ |
      | $3$ | $1\,404.93$ | $1\,360$ |
      | $5$ | $1\,762.34$ | $1\,600$ |

   b. The function ~g~ is linear: its graph is a straight line. The graph of ~f~ rises faster and faster.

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

   c. Before one year, the two graphs are almost identical: the table is what helps. After six months, Tom says $1\,060$ € instead of $1\,058.30$ €, which is ~1.70~ € too much. **Tom's figure is slightly too high between ~0~ and ~1~ year.**

      After one year, the two values are equal. **After that, Tom's figure is too low, and the gap grows.** After ~5~ years, it is already more than ~160~ € short. Tom forgets the interest on the interest.

5.
   a. We try several whole numbers of years:

      $$\begin{align*} f(6) &\approx 1\,973.82 \\ f(7) &\approx 2\,210.68 \end{align*}$$

      The function ~f~ is increasing: before ~6~ years, the value is even smaller. **Investment B is worth more than $2\,000$ € for the first time after ~7~ whole years.**

   b. The change happens during the seventh year. We go month by month, starting from ~6~ years:

      $$\begin{align*} f\left(6+\dfrac{1}{12}\right) &\approx 1\,992.55 \\ f\left(6+\dfrac{2}{12}\right) &\approx 2\,011.46 \end{align*}$$

      Since ~f~ is increasing, **B is worth more than $2\,000$ € after ~6~ years and ~2~ months.** The capital has then doubled.

6.
   a. An increase of ~8~ % multiplies by ~1.08~, a decrease of ~5~ % by ~0.95~, an increase of ~12~ % by ~1.12~.

      $$1.08\times0.95\times1.12=1.14912$$

      **Over three years, the capital is multiplied by ~1.14912~**, an increase of about ~14.9~ %.

   b. The mean annual multiplier is the positive number whose cube is ~1.14912~:

      $$1.14912^{1/3}\approx1.0474$$

      **The mean annual growth rate is about ~4.74~ %.**

   c. With ~5~ % every year, the capital would be multiplied by $1.05^3\approx1.1576$. But it is multiplied by ~1.14912~, which is smaller. **So the mean annual growth rate is not ~5~ %.** We do not average the rates: we use the multipliers.
