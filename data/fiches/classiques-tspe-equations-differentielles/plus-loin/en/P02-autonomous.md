We can solve the equation $y'=ay+f$ when a particular solution is given. But how can we find a solution when nobody gives us one? Here we study a method that builds it: **variation of the constant**.

**The starting point.** Let ~a~ be a non-zero real number. The solutions of $y'=ay$ are the functions $x\mapsto Ce^{ax}$, where ~C~ is a real constant.

**The idea.** To solve $y'=ay+f$, where ~f~ is a function that is not zero, keep the same form, but replace the constant ~C~ with a **function** ~C~:

$$y(x)=C(x)e^{ax}$$

The "constant" varies: it is what we are looking for. No function ~y~ is left out by doing this, because we only have to choose $C(x)=y(x)e^{-ax}$.

**The result.** Let ~f~ be a function defined on an interval ~I~ and ~y~ a function differentiable on ~I~. The function ~y~ is a solution of $y'=ay+f$ on ~I~ if, and only if, for every ~x~ in ~I~:

$$C'(x)=f(x)e^{-ax}$$

So we only have to find antiderivatives.

**A worked example.** Let us solve $y'=2y+e^{3x}$ on $\mathbb{R}$. Here ~a=2~ and $f(x)=e^{3x}$, so $C'(x)=e^{3x}e^{-2x}=e^x$. The antiderivatives are $C(x)=e^x+K$, where ~K~ is a real number. Multiplying by $e^{2x}$ gives all the solutions: the functions $x\mapsto e^{3x}+Ke^{2x}$, where ~K~ is a real number.

1. **The method.** Prove the result stated above.
2. **An equation where the natural attempt fails.** Consider on $\mathbb{R}$ the equation $y'=2y+e^{2x}$. Prove that no function of the form $x\mapsto\lambda e^{2x}$, where $\lambda$ is a real number, is a solution. Then solve the equation.
3. **A solution that is hard to guess.** Solve on $\mathbb{R}$ the equation:

   $$y'=-y+\dfrac{1}{1+e^x}$$

   Then prove that all the solutions have the same limit at $+\infty$. You may factor $e^x$ out of $1+e^x$.
4. **A medicine.** A person swallows a tablet. The medicine gradually passes from the stomach into the blood, then it is eliminated. Let $q(t)$ be the quantity of medicine in the blood, in milligrams, ~t~ hours after the tablet is taken. We have $q(0)=0$ and, for every $t\geqslant0$:

   $$q'(t)=-2q(t)+6e^{-t}$$

   The term $6e^{-t}$ is what arrives from the stomach, in mg per hour. The term $-2q(t)$ is what is eliminated.
   a. At what time is the quantity greatest, and what is it then?
   b. Another person eliminates the medicine more slowly. For this person, $q(0)=0$ and $q'(t)=-q(t)+6e^{-t}$. Answer the same question, then compare the two cases.
