A mass is attached to a spring, moved away from its equilibrium position, then released: it oscillates. We want to predict this motion by calculation.

**The model.** At time ~t~, in seconds, let $y(t)$ be the displacement of the mass from its equilibrium position, in centimetres: it is positive on one side, negative on the other. The number $y'(t)$ is then the velocity, in cm/s, and $y''(t)$ is the acceleration. The further the mass is moved, the more strongly the spring pulls it back towards equilibrium. If friction is neglected, the laws of physics give:

$$m\,y''=-k\,y$$

where ~m~ is the mass, in kilograms, and ~k~ is the stiffness of the spring, in newtons per metre (N/m). Let $\omega=\sqrt{\dfrac{k}{m}}$ (the Greek letter "omega"). Since $\omega^2=\dfrac{k}{m}$, the equation becomes:

$$y''+\omega^2y=0$$

**A second-order equation.** This equation contains a second derivative: it is called a **second-order** equation. A solution is a function ~y~, twice differentiable on $\mathbb{R}$, such that $y''(t)+\omega^2y(t)=0$ for every real number ~t~.

For an equation such as $y'=2y$, a single initial value, $y(0)$, is enough to determine the solution. Here, two are needed: the position $y(0)$ **and** the velocity $y'(0)$. Indeed, a mass moved ~3~ cm away can be released with no velocity, or it can be launched: the motion is not the same.

**Reminders.** Throughout the exercise, $\omega$ is a strictly positive real number.

- The derivative of the function $t\mapsto\cos(\omega t)$ is $t\mapsto-\omega\sin(\omega t)$.
- The derivative of the function $t\mapsto\sin(\omega t)$ is $t\mapsto\omega\cos(\omega t)$.
- For all real numbers ~a~ and ~b~, $\cos(a-b)=\cos(a)\cos(b)+\sin(a)\sin(b)$.

1. **Some solutions.**
   a. Prove that the functions $t\mapsto\cos(\omega t)$ and $t\mapsto\sin(\omega t)$ are solutions of the equation $y''+\omega^2y=0$.
   b. Let ~A~ and ~B~ be two real numbers. Prove that the function $t\mapsto A\cos(\omega t)+B\sin(\omega t)$ is a solution of the same equation.
2. **A quantity that does not change.** Let ~y~ be a solution. For every real number ~t~, let:

   $$E(t)=\left(y'(t)\right)^2+\omega^2\left(y(t)\right)^2$$

   Up to a factor, this is the energy of the mass and the spring.
   a. Calculate the derivative of ~E~. Deduce that the function ~E~ is constant.
   b. Suppose in addition that $y(0)=0$ and $y'(0)=0$. Prove that ~y~ is the zero function. Interpret this result for the spring.
3. **All the solutions.** Let ~y~ be any solution. For every real number ~t~, let:

   $$u(t)=y(t)-y(0)\cos(\omega t)-\dfrac{y'(0)}{\omega}\sin(\omega t)$$

   a. Prove that ~u~ is a solution of the equation $y''+\omega^2y=0$. Calculate $u(0)$ and $u'(0)$.
   b. Deduce an expression for $y(t)$, then all the solutions of the equation. Why do the initial position and the initial velocity determine a single solution?
4. **A launched spring.** The mass is ~0.2~ kg and the stiffness is ~20~ N/m. At time ~0~, the displacement is ~3~ cm and the velocity is ~40~ cm/s.
   a. Calculate $\omega$, then find $y(t)$.
   b. Using the function ~E~, prove that $-5\leqslant y(t)\leqslant5$ for every real number ~t~.
   c. Justify that there is a real number ~c~ such that $\cos(c)=\dfrac{3}{5}$ and $\sin(c)=\dfrac{4}{5}$. We choose the one between ~0~ and $\dfrac{\pi}{2}$: a calculator gives $c\approx0.9273$. Prove that, for every real number ~t~:

      $$y(t)=5\cos(\omega t-c)$$

   d. Starting from time ~0~, when does the displacement first reach ~5~ cm?
5. **The period.** Let $T=\dfrac{2\pi}{\omega}$.
   a. Prove that every solution ~y~ satisfies $y(t+T)=y(t)$ for every real number ~t~. The number ~T~ is the **period** of the motion, that is, the time taken by one complete oscillation.
   b. Calculate the period of the spring in question 4. Does it change if the mass is launched differently?
   c. The mass is replaced by a mass four times as large, with the same spring. What happens to the period?
