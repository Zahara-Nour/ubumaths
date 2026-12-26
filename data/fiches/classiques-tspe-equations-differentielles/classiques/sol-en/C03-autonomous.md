The idea: at every moment, the change in the mass of salt is what enters minus what leaves.

1. During the short length of time ~h~, ~20h~ litres with ~5~ grams per litre flow in, that is ~100h~ grams of salt. The volume stays equal to ~1000~ litres, so there are $\dfrac{Q(t)}{1000}$ grams of salt per litre at time ~t~. This value changes very little during the length of time ~h~: the ~20h~ litres that flow out carry away roughly $20h\times\dfrac{Q(t)}{1000}$ grams of salt. So:

   $$Q(t+h)-Q(t)\approx100h-20h\times\dfrac{Q(t)}{1000}$$

   We divide by ~h~:

   $$\dfrac{Q(t+h)-Q(t)}{h}\approx100-\dfrac{Q(t)}{50}$$

   As ~h~ tends to ~0~, the left-hand side tends to $Q'(t)$, and the error tends to ~0~. So **$Q'(t)=100-\dfrac{Q(t)}{50}$**.

2. Since $\dfrac{1}{50}=0.02$, ~Q~ is a solution of the equation $y'=-0.02y+100$. It is of the type $y'=ay+b$. Its constant solution is ~5000~, because $-0.02\times5000+100=0$. So the solutions are the functions $t\mapsto Ce^{-0.02t}+5000$, where ~C~ is a real number. At the start, the water is pure: ~Q(0)=0~ gives ~C=-5000~. Hence **$Q(t)=5000\left(1-e^{-0.02t}\right)$**.

   For every $t\geqslant0$, $Q'(t)=100e^{-0.02t}>0$: the mass of salt increases. As ~t~ tends to $+\infty$, ~-0.02t~ tends to $-\infty$, so $e^{-0.02t}$ tends to ~0~:

   $$\lim\limits_{t \to +\infty} Q(t)=5000$$

   **The mass of salt increases and gets closer to ~5000~ grams**, that is ~5~ grams per litre: the mixture becomes almost as salty as the water flowing in.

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

   There are ~4~ grams per litre when the mass is ~4000~ grams:

   $$\begin{align*} 5000(1-e^{-0.02t}) &= 4000 \\ e^{-0.02t} &= \dfrac{1}{5} \\ -0.02t &= -\ln 5 \\ t &= 50\ln 5 \end{align*}$$

   **This happens at time $50\ln 5\approx80.5$ minutes**, the point ~A~ on the curve.

3. Let ~R(t)~ be the mass of salt, in grams. The water flowing in brings no salt, and ~20~ litres still flow out per minute, so $R'(t)=-\dfrac{R(t)}{50}=-0.02R(t)$. The solutions of $y'=-0.02y$ are the functions $t\mapsto Ce^{-0.02t}$, where ~C~ is a real number. Since $R(0)=1000\times5=5000$, we have **$R(t)=5000e^{-0.02t}$**.

   We want at most ~0.1~ grams per litre, so at most ~100~ grams of salt. The function $\ln$ is strictly increasing, so we obtain successively:

   $$\begin{align*} 5000e^{-0.02t} &\leqslant 100 \\ e^{-0.02t} &\leqslant \dfrac{1}{50} \\ -0.02t &\leqslant -\ln 50 \\ t &\geqslant 50\ln 50 \end{align*}$$

   **It takes $50\ln 50\approx195.6$ minutes**, that is about ~3~ and a quarter hours, and $20\times50\ln 50\approx3912$ litres of pure water: **almost four times the volume of the tank**.

4. Every minute, ~20~ litres flow in and ~10~ flow out. So the volume is ~1000+10t~ litres, and the tank is full at time ~100~ minutes. For $0\leqslant t\leqslant100$, there are $\dfrac{S(t)}{1000+10t}$ grams of salt per litre, and ~10~ litres flow out per minute:

   $$\begin{align*} S'(t) &= -10\times\dfrac{S(t)}{1000+10t} \\ &= -\dfrac{S(t)}{100+t} \end{align*}$$

   **This is the required equation.** Let ~P(t)=(100+t)S(t)~. It is a product of differentiable functions, and $(100+t)S'(t)=-S(t)$. So:

   $$\begin{align*} P'(t) &= S(t)+(100+t)S'(t) \\ &= S(t)-S(t) \\ &= 0 \end{align*}$$

   On the interval $[0\,;100]$, the derivative of ~P~ is zero: **~(100+t)S(t)~ remains constant**, equal to its starting value $100\times5000=500\,000$. Since ~100+t~ is not zero:

   $$S(t)=\dfrac{500\,000}{100+t}$$

   When the tank is full, $S(100)=\dfrac{500\,000}{200}=2500$ grams in ~2000~ litres: there are **~1.25~ grams of salt per litre**. With the rinsing of question 3), after ~100~ minutes, $R(100)=5000e^{-2}\approx677$ grams in ~1000~ litres: there are about **~0.68~ grams per litre**.

   In both cases, we have used $20\times100=2000$ litres of pure water. **Rinsing with a slow outflow is less effective**: by letting less water out, we keep the salt in the tank for longer.
