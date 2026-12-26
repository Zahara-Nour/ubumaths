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

1. **Some solutions.** Let ~A~ and ~B~ be two real numbers. Prove that the function $t\mapsto A\cos(\omega t)+B\sin(\omega t)$ is a solution of the equation $y''+\omega^2y=0$.
2. **There are no others.** Let ~y~ be a solution. You may use the following two functions, defined for every real number ~t~:

   $$E(t)=\left(y'(t)\right)^2+\omega^2\left(y(t)\right)^2$$

   $$u(t)=y(t)-y(0)\cos(\omega t)-\dfrac{y'(0)}{\omega}\sin(\omega t)$$

   a. Prove that the function ~E~ is constant. Deduce that, if $y(0)=0$ and $y'(0)=0$, then ~y~ is the zero function.
   b. By applying this result to the function ~u~, find all the solutions of the equation.
3. **A launched spring.** The mass is ~0.2~ kg and the stiffness is ~20~ N/m. At time ~0~, the displacement is ~3~ cm and the velocity is ~40~ cm/s.
   a. Find $y(t)$.
   b. Find a real number ~R>0~ and a real number ~c~ such that $y(t)=R\cos(\omega t-c)$ for every real number ~t~. Give the exact values of ~R~, $\cos(c)$ and $\sin(c)$, then an approximate value of ~c~.
   c. What is the maximum displacement? Starting from time ~0~, when is it first reached?
4. **The time taken by one oscillation.** Prove that all the solutions take the same values again after a time $\dfrac{2\pi}{\omega}$, called the **period**. Calculate it for this spring. Does it depend on the way the mass is launched? What happens to it if the mass is four times as large?
