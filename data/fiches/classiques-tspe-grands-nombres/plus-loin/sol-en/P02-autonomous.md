We translate "the needle touches a crack" into an inequality between ~x~ and $\theta$; the probability we want becomes a quotient of two areas.

1. **The condition.** The half-needle, of length $\dfrac{a}{2}$, is the hypotenuse of a right-angled triangle with one side perpendicular to the cracks. This side is opposite the angle $\theta$, or $\pi-\theta$ if $\theta$ is obtuse, and $\sin(\pi-\theta)=\sin(\theta)$. So from the midpoint to one end, we move forward by $\dfrac{a}{2}\sin(\theta)$ perpendicular to the cracks.

   One of the two halves goes towards the nearest crack, at distance ~x~ from the midpoint. It reaches it if, and only if, $\dfrac{a}{2}\sin(\theta)\geqslant x$. The other crack is at distance ~d-x~, greater than or equal to ~x~: if the needle touches it, it also touches the nearest one. **The needle touches a crack if, and only if, $x\leqslant\dfrac{a}{2}\sin(\theta)$.**

   **The two areas.** The area of the rectangle is $\dfrac{\pi d}{2}$. The favourable points $(\theta\,;x)$ are those under the curve with equation $x=\dfrac{a}{2}\sin(\theta)$. The sine is positive or zero on $[0\,;\pi]$, so their area is:

   $$\begin{align*} \int_0^{\pi}\dfrac{a}{2}\sin(\theta)\,d\theta &= \left[-\dfrac{a}{2}\cos(\theta)\right]_0^{\pi} \\ &= \dfrac{a}{2}+\dfrac{a}{2}=a \end{align*}$$

   **The assumption.** The maximum of $\dfrac{a}{2}\sin(\theta)$ is $\dfrac{a}{2}$, and $\dfrac{a}{2}\leqslant\dfrac{d}{2}$ because $a\leqslant d$. **So the curve does not go over the top of the rectangle**, and the whole part under the curve is inside the rectangle. Here is the case ~a=d=1~:

   ```courbe
   x: 0 ; 1.15*pi
   y: 0 ; 0.6
   grille: pi/4 ; 0.1
   f(x) = 0.5*sin(x) sur [0 ; pi]   bleu
   g(x) = 0.5 sur [0 ; pi]   orange pointillé
   aire: f ; 0 ; pi
   axes: x = θ ; y = x
   taille: moyenne
   description: In the case where a = d = 1, the curve of half the sine between 0 and π, in blue, starts at 0, rises to 0.5 at π/2, then falls back to 0. The area under the curve is shaded. The top of the rectangle, at height 0.5, is in dashed orange: the curve touches it without going over it.
   ```

   **The probability.** We divide the two areas:

   $$p=\dfrac{a}{\dfrac{\pi d}{2}}=\dfrac{2a}{\pi d}$$

2. **The estimate.** Here $p=\dfrac{2}{\pi}\approx0.6366$, so $\pi=\dfrac{2}{p}$. The throws are independent with the same distribution. By the law of large numbers, $F_n$ is probably close to ~p~ when ~n~ is large. **So we estimate $\pi$ by $\dfrac{2}{F_n}$.**

   **The number of throws.** We have $\dfrac{1}{4}-p(1-p)=\left(p-\dfrac{1}{2}\right)^2\geqslant0$, so $p(1-p)\leqslant\dfrac{1}{4}$. $F_n$ is the mean of a sample of variables with expected value ~p~ and variance ~p(1-p)~. The concentration inequality, with $\delta=0.01$, gives:

   $$\begin{align*} P(|F_n-p|\geqslant0.01) &\leqslant \dfrac{p(1-p)}{n\times0.01^2} \\ &\leqslant \dfrac{1}{4n\times0.0001}=\dfrac{2500}{n} \end{align*}$$

   It is enough to have $\dfrac{2500}{n}\leqslant0.05$, that is, $n\geqslant50000$. **~50000~ throws are enough.**

   **The precision.** When $F_n$ is less than ~0.01~ away from ~p~, we have $\dfrac{2}{\pi}-0.01<F_n<\dfrac{2}{\pi}+0.01$. These numbers are strictly positive, and the reciprocal function is decreasing on $]0\,;+\infty[$:

   $$\dfrac{2}{\dfrac{2}{\pi}+0.01}<\dfrac{2}{F_n}<\dfrac{2}{\dfrac{2}{\pi}-0.01}$$

   **The estimate is between ~3.093~ and ~3.192~, approximately.** Even with ~50000~ throws, we cannot guarantee the first decimal place of $\pi$.

   **The simulation.** We take ~a=d=1~:

   ```python
   from math import pi, sin
   from random import random
   
   def frequency(n):
       contacts = 0
       for i in range(n):
           x = random() / 2
           theta = pi * random()
           if x <= sin(theta) / 2:
               contacts = contacts + 1
       return contacts / n
   ```

   The results change with every run. For example, if we first write `from random import seed`, then `seed(5)`, the call `frequency(50000)` returns ~0.6376~, and $\dfrac{2}{0.6376}\approx3.137$.

   But, to choose the angle $\theta$ at random between ~0~ and $\pi$, **the program already uses the value of $\pi$**: it checks the formula, it does not discover $\pi$.

3. **The value found.** Here $p=\dfrac{2}{\pi}\times\dfrac{5}{6}=\dfrac{5}{3\pi}$, so $\pi=\dfrac{5}{3p}$. Let ~S~ be the number of contacts in ~n~ throws; we replace ~p~ with $\dfrac{S}{n}$: we estimate $\pi$ by $\dfrac{5}{3}\times\dfrac{n}{S}$. Lazzarini obtained:

   $$\begin{align*} \dfrac{5}{3}\times\dfrac{3408}{1808} &= \dfrac{5}{3}\times\dfrac{16\times213}{16\times113} \\ &= \dfrac{5\times71}{113} \\ &= \dfrac{355}{113}\approx3.1415929 \end{align*}$$

   Now $\pi\approx3.1415927$: **the first six decimal places are correct.**

   **One contact more or fewer.** $\dfrac{5}{3}\times\dfrac{3408}{1807}\approx3.1433$ and $\dfrac{5}{3}\times\dfrac{3408}{1809}\approx3.1399$. Both estimates are more than ~0.001~ away from $\pi$. Since the estimate decreases as ~S~ increases, the other values of ~S~ do even worse. **Only one value of ~S~ gives $\pi$ to within ~0.001~: ~1808~.**

   **What should we think of the announcement?** The variable ~S~ follows the distribution $\mathcal{B}\left(3408\,;\dfrac{5}{3\pi}\right)$, and there was only about a ~1.4~% chance of landing exactly on ~1808~. Moreover, the fraction $\dfrac{355}{113}$ had long been known as an excellent approximation of $\pi$, and the estimate can only be equal to it if $S=\dfrac{113}{213}n$. Now $3408=16\times213$ is precisely a multiple of ~213~.

   **The announcement is very suspicious**: the number of throws was probably chosen so as to land on $\dfrac{355}{113}$, or else the experiment was stopped at the right moment. The calculation does not prove it, but such a precise result with so few throws is not credible.
