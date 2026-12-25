The idea: at every moment, the change in the mass of salt is what enters minus what leaves.

1.
   a. In ~h~ minutes, ~20h~ litres of water with ~5~ grams per litre flow in, that is **~100h~ grams of salt**.
   b. As much water flows in as flows out: the volume stays equal to ~1000~ litres. The mixture is uniform, so there are **$\dfrac{Q(t)}{1000}$ grams of salt per litre** at time ~t~. During a short length of time ~h~, this value changes very little. ~20h~ litres flow out, so roughly $20h\times\dfrac{Q(t)}{1000}$ grams of salt leave.
   c. The change in the mass is what enters minus what leaves:

      $$Q(t+h)-Q(t)\approx100h-20h\times\dfrac{Q(t)}{1000}$$

      We divide by ~h~:

      $$\dfrac{Q(t+h)-Q(t)}{h}\approx100-\dfrac{Q(t)}{50}$$

      As ~h~ tends to ~0~, the left-hand side tends to $Q'(t)$, and the error tends to ~0~. So **$Q'(t)=100-\dfrac{Q(t)}{50}$**.

2.
   a. Since $\dfrac{1}{50}=0.02$, ~Q~ is a solution of the equation $y'=-0.02y+100$. It is of the type $y'=ay+b$. A constant function is a solution if ~0=-0.02y+100~, that is ~y=5000~. So the solutions are the functions $t\mapsto Ce^{-0.02t}+5000$, where ~C~ is a real number.

      At the start, the water is pure: ~Q(0)=0~, so ~C+5000=0~ and ~C=-5000~. Hence **$Q(t)=5000\left(1-e^{-0.02t}\right)$**.
   b. For every $t\geqslant0$, $Q'(t)=100e^{-0.02t}>0$: **~Q~ is strictly increasing**. As ~t~ tends to $+\infty$, ~-0.02t~ tends to $-\infty$, so $e^{-0.02t}$ tends to ~0~:

      $$\lim\limits_{t \to +\infty} Q(t)=5000$$

      In the long run, the tank contains almost ~5000~ grams of salt in ~1000~ litres, that is ~5~ grams per litre: **the mixture becomes almost as salty as the water flowing in**.

      ```courbe
      x: 0 ; 250
      y: 0 ; 6000
      grille: 50 ; 1000
      f(x) = 5000*(1-e^(-x/50))   bleu
      asymptotes: y=5000
      points: A(80.47 ; 4000)
      axes: x = t (min) ; y = Q(t) (g)
      taille: moyenne
      description: The curve of Q starts from the origin, climbs more and more slowly and gets closer to the horizontal line at height 5000. The point A marks the time when the mass of salt is 4000 g.
      ```

   c. There are ~4~ grams per litre when the mass is ~4000~ grams:

      $$\begin{align*} 5000(1-e^{-0.02t}) &= 4000 \\ e^{-0.02t} &= \dfrac{1}{5} \\ -0.02t &= -\ln 5 \\ t &= 50\ln 5 \end{align*}$$

      **This happens at time $50\ln 5\approx80.5$ minutes**, the point ~A~ on the curve.

3.
   a. The water flowing in is pure: it brings no salt. The outflow is the same as before: $\dfrac{20\,R(t)}{1000}=\dfrac{R(t)}{50}$ grams leave per minute. So $R'(t)=-\dfrac{R(t)}{50}=-0.02R(t)$.

      The solutions of $y'=-0.02y$ are the functions $t\mapsto Ce^{-0.02t}$, where ~C~ is a real number. At the start, $R(0)=1000\times5=5000$, so ~C=5000~: **$R(t)=5000e^{-0.02t}$**.
   b. We want at most ~0.1~ grams per litre, so at most ~100~ grams of salt in the tank. The function $\ln$ is strictly increasing, so we obtain successively:

      $$\begin{align*} 5000e^{-0.02t} &\leqslant 100 \\ e^{-0.02t} &\leqslant \dfrac{1}{50} \\ -0.02t &\leqslant -\ln 50 \\ t &\geqslant 50\ln 50 \end{align*}$$

      **This holds from time $50\ln 50\approx195.6$ minutes onwards**, that is about ~3~ and a quarter hours. By then we have used $20\times50\ln 50\approx3912$ litres of pure water, **almost four times the volume of the tank**.

4.
   a. Every minute, ~20~ litres flow in and ~10~ flow out: the volume increases by ~10~ litres. It is **~1000+10t~ litres** at time ~t~. The tank is full when ~1000+10t=2000~, that is **at time ~100~ minutes**.
   b. At time ~t~, there are $\dfrac{S(t)}{1000+10t}$ grams of salt per litre. ~10~ litres flow out per minute and no salt enters. For $0\leqslant t\leqslant100$:

      $$\begin{align*} S'(t) &= -10\times\dfrac{S(t)}{1000+10t} \\ &= -\dfrac{S(t)}{100+t} \end{align*}$$

   c. The function ~P~ is a product of differentiable functions. By the previous question, $(100+t)S'(t)=-S(t)$. So:

      $$\begin{align*} P'(t) &= S(t)+(100+t)S'(t) \\ &= S(t)-S(t) \\ &= 0 \end{align*}$$

      On the interval $[0\,;100]$, the derivative of ~P~ is zero, so ~P~ is constant. But $P(0)=100\times5000=500\,000$, so $(100+t)S(t)=500\,000$ and, since ~100+t~ is not zero:

      $$S(t)=\dfrac{500\,000}{100+t}$$

      Conversely, this function is equal to ~5000~ at time ~0~ and $S'(t)=-\dfrac{500\,000}{(100+t)^2}=-\dfrac{S(t)}{100+t}$. **It is indeed the solution.**
   d. At time ~100~, $S(100)=\dfrac{500\,000}{200}=2500$ grams in ~2000~ litres: there are **~1.25~ grams of salt per litre**.

      With the rinsing of question 3), after ~100~ minutes, $R(100)=5000e^{-2}\approx677$ grams in ~1000~ litres: there are about **~0.68~ grams per litre**.

      In both cases, we have used $20\times100=2000$ litres of pure water. **The setting of question 3) rinses better**: the mixture there is almost half as salty. By letting less water out, we keep the salt in the tank for longer.
