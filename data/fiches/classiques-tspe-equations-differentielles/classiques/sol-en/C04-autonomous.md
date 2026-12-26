The idea: with air, the velocity gets closer to a limiting value, the one for which the braking balances gravity.

1. The function ~v~ is an antiderivative of the constant function ~9.8~ and ~v(0)=0~, so ~v(t)=9.8t~. In the same way, ~d~ is an antiderivative of ~v~ and ~d(0)=0~, so ~d(t)=4.9t^2~. The drop hits the ground when ~4.9t^2=1000~, that is, since $t\geqslant0$, at time $t=\dfrac{100}{7}\approx14.3$ seconds. Its velocity is then $9.8\times\dfrac{100}{7}=140$ m/s, that is **~504~ km/h**.

   This is ~20~ times the measured velocity. **The air cannot be neglected.**

2. The equation $y'=-1.4y+9.8$ is of the type $y'=ay+b$. Its constant solution is ~7~, because $-1.4\times7+9.8=0$. So the solutions are the functions $t\mapsto Ce^{-1.4t}+7$, where ~C~ is a real number. The condition ~v(0)=0~ gives ~C=-7~: **$v(t)=7(1-e^{-1.4t})$**.

   As ~t~ tends to $+\infty$, ~-1.4t~ tends to $-\infty$, so $e^{-1.4t}$ tends to ~0~:

   $$\lim\limits_{t \to +\infty} v(t)=7$$

   **The terminal velocity is ~7~ m/s**, the measured velocity. We then look for ~t~ such that $v(t)=0.99\times7=6.93$:

   $$\begin{align*} 7(1-e^{-1.4t}) &= 6.93 \\ e^{-1.4t} &= 0.01 \\ -1.4t &= -\ln 100 \\ t &= \dfrac{\ln 100}{1.4} \end{align*}$$

   **This happens at time $\dfrac{\ln 100}{1.4}\approx3.3$ seconds.**

   For the distance, we look for an antiderivative of $v(t)=7-7e^{-1.4t}$. Since $\dfrac{7}{1.4}=5$, there is a real number ~K~ such that $d(t)=7t+5e^{-1.4t}+K$. The condition ~d(0)=0~ gives ~K=-5~, so $d(t)=7t-5(1-e^{-1.4t})$. At the time found, $e^{-1.4t}=0.01$:

   $$d(t)=7\times\dfrac{\ln 100}{1.4}-5\times0.99\approx18.1$$

   **By then, the drop has travelled about ~18.1~ metres.**

3. Since $v(t)\geqslant0$, the number ~7+v(t)~ is not zero: ~u~ is defined and differentiable on $[0\,;+\infty[$. We differentiate the quotient:

   $$\begin{align*} u'(t) &= \dfrac{-v'(t)(7+v(t))-(7-v(t))v'(t)}{(7+v(t))^2} \\ &= -\dfrac{14v'(t)}{(7+v(t))^2} \end{align*}$$

   But, by the equation of the model:

   $$\begin{align*} v'(t) &= 0.2\left(49-v(t)^2\right) \\ &= 0.2(7-v(t))(7+v(t)) \end{align*}$$

   We substitute, then simplify by ~7+v(t)~:

   $$\begin{align*} u'(t) &= -\dfrac{14\times0.2(7-v(t))(7+v(t))}{(7+v(t))^2} \\ &= -2.8\times\dfrac{7-v(t)}{7+v(t)} \\ &= -2.8u(t) \end{align*}$$

   The solutions of $y'=-2.8y$ are the functions $t\mapsto Ce^{-2.8t}$, where ~C~ is a real number. But $u(0)=\dfrac{7-0}{7+0}=1$, so $u(t)=e^{-2.8t}$. We go back to ~v(t)~; since ~u(t)>0~, the number ~1+u(t)~ is not zero:

   $$\begin{align*} (7+v(t))u(t) &= 7-v(t) \\ v(t)(1+u(t)) &= 7(1-u(t)) \\ v(t) &= \dfrac{7(1-u(t))}{1+u(t)} \end{align*}$$

   Hence:

   $$v(t)=\dfrac{7(1-e^{-2.8t})}{1+e^{-2.8t}}$$

   Check: this function is equal to ~0~ at time ~0~. Moreover, $u'(t)=-2.8u(t)$. Writing ~u~ and ~v~ for ~u(t)~ and ~v(t)~:

   $$\begin{align*} v' &= -\dfrac{14u'}{(1+u)^2} \\ &= \dfrac{39.2u}{(1+u)^2} \\ 9.8-0.2v^2 &= 9.8\times\dfrac{(1+u)^2-(1-u)^2}{(1+u)^2} \\ &= \dfrac{39.2u}{(1+u)^2} \end{align*}$$

   The two expressions are equal, and $0\leqslant v(t)<7$ because $0<u(t)\leqslant1$. It is indeed the solution.

   As ~t~ tends to $+\infty$, $e^{-2.8t}$ tends to ~0~, so ~v(t)~ tends to ~7~: **the terminal velocity is again ~7~ m/s**. We look for ~t~ such that ~v(t)=6.93~, using $u(t)=\dfrac{7-v(t)}{7+v(t)}$:

   $$\begin{align*} e^{-2.8t} &= \dfrac{7-6.93}{7+6.93} \\ e^{-2.8t} &= \dfrac{0.07}{13.93} \\ e^{-2.8t} &= \dfrac{1}{199} \\ t &= \dfrac{\ln 199}{2.8} \end{align*}$$

   **This happens at time $\dfrac{\ln 199}{2.8}\approx1.9$ seconds.**

   For the distance, we first check the suggested equality: $1-\dfrac{2X}{1+X}=\dfrac{1+X-2X}{1+X}=\dfrac{1-X}{1+X}$. With $X=e^{-2.8t}$:

   $$v(t)=7-\dfrac{14e^{-2.8t}}{1+e^{-2.8t}}$$

   Let $w(t)=1+e^{-2.8t}$. Then $w'(t)=-2.8e^{-2.8t}$ and $-14e^{-2.8t}=5w'(t)$, so $v(t)=7+5\times\dfrac{w'(t)}{w(t)}$. The function ~w~ is strictly positive, so an antiderivative of $\dfrac{w'}{w}$ is ~ln(w)~. With ~d(0)=0~, we obtain:

   $$d(t)=7t+5\ln(1+e^{-2.8t})-5\ln 2$$

   At the time found, $e^{-2.8t}=\dfrac{1}{199}$, so:

   $$d(t)=7\times\dfrac{\ln 199}{2.8}+5\ln\dfrac{200}{199}-5\ln 2\approx9.8$$

   **By then, the drop has travelled about ~9.8~ metres.**

4. Without air, the velocity increases without limit. With air, both models give the same terminal velocity, ~7~ m/s, the one that is measured. The second model approaches it faster.

   ```courbe
   x: 0 ; 4
   y: 0 ; 9
   grille: 1 ; 1
   f(x) = 9.8*x   orange pointillé
   g(x) = 7*(1-e^(-1.4*x))   bleu
   h(x) = 7*(1-e^(-2.8*x))/(1+e^(-2.8*x))   vert
   asymptotes: y=7
   axes: x = t (s) ; y = v(t) (m/s)
   taille: moyenne
   description: Three curves starting from the origin with the same gradient. Without air, in dotted orange, the line soon leaves the frame. With air, the first model, in blue, and the second one, in green, get closer to the horizontal line at height 7; the second one gets closer faster.
   ```

   In dotted orange, the velocity without air; in blue, the first model; in green, the second one.

   If the cloud were twice as high, the answer would be yes without air: the drop would hit the ground when ~4.9t^2=2000~, at a velocity of $140\sqrt{2}\approx198$ m/s.

   **With air, the answer is no.** The drop reaches ~99~ % of the terminal velocity after ten or twenty metres or so. It then falls at an almost constant velocity, always less than ~7~ m/s. **The height of the cloud makes almost no difference to the velocity on arrival.**
