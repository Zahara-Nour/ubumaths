We can solve the equation $y'=ay+f$ when a particular solution is given. But how can we find a solution when nobody gives us one? Here we study a method that builds it: **variation of the constant**.

**The starting point.** Let ~a~ be a non-zero real number. The solutions of $y'=ay$ are the functions $x\mapsto Ce^{ax}$, where ~C~ is a real constant.

**The idea.** To solve $y'=ay+f$, where ~f~ is a function that is not zero, keep the same form, but replace the constant ~C~ with a **function** ~C~:

$$y(x)=C(x)e^{ax}$$

The "constant" varies: it is what we are looking for. No function ~y~ is left out by doing this, because we only have to choose $C(x)=y(x)e^{-ax}$. We shall see that $C'$ is easy to calculate; then we only have to find its antiderivatives.

1. **The method, proved.** Let ~a~ be a non-zero real number, ~f~ a function defined on an interval ~I~ and ~y~ a function differentiable on ~I~. For every ~x~ in ~I~, let $C(x)=y(x)e^{-ax}$.
   a. Justify that ~C~ is differentiable on ~I~ and that $y(x)=C(x)e^{ax}$ for every ~x~ in ~I~.
   b. Prove that, for every ~x~ in ~I~:

      $$y'(x)-ay(x)=C'(x)e^{ax}$$

   c. Deduce that ~y~ is a solution of $y'=ay+f$ on ~I~ if, and only if, for every ~x~ in ~I~:

      $$C'(x)=f(x)e^{-ax}$$

2. **Two equations on $\mathbb{R}$.**
   a. Consider the equation $y'=2y+e^{3x}$. Calculate $C'(x)$, find all the possible functions ~C~, then all the solutions of the equation.
   b. Now consider the equation $y'=2y+e^{2x}$. Prove that no function of the form $x\mapsto\lambda e^{2x}$, where $\lambda$ is a real number, is a solution.
   c. Solve the equation $y'=2y+e^{2x}$ using the method of question 1.
3. **A solution that is hard to guess.** Consider on $\mathbb{R}$ the equation:

   $$y'=-y+\dfrac{1}{1+e^x}$$

   a. Prove that $C'(x)=\dfrac{e^x}{1+e^x}$. Recognise a known form and deduce all the solutions.
   b. Prove that $\ln(1+e^x)=x+\ln(1+e^{-x})$ for every real number ~x~.
   c. Deduce that all the solutions have the same limit at $+\infty$, and give it.
4. **A medicine.** A person swallows a tablet. The medicine gradually passes from the stomach into the blood, then it is eliminated. Let $q(t)$ be the quantity of medicine in the blood, in milligrams, ~t~ hours after the tablet is taken. We have $q(0)=0$ and, for every $t\geqslant0$:

   $$q'(t)=-2q(t)+6e^{-t}$$

   The term $6e^{-t}$ is what arrives from the stomach, in mg per hour. The term $-2q(t)$ is what is eliminated.
   a. Find $q(t)$ using the method of question 1. The variable is called ~t~ here instead of ~x~.
   b. Study the variations of ~q~ on $[0\,;+\infty[$. At what time is the quantity greatest? What is it then?
   c. Another person eliminates the medicine more slowly. For this person, $q(0)=0$ and $q'(t)=-q(t)+6e^{-t}$. Answer the same questions, then compare the two cases.
5. **When ~a~ is no longer a fixed number.** On the interval $]0\,;+\infty[$, consider the equation:

   $$y'=-\dfrac{1}{x}\,y+4x^2$$

   The number ~a~ is replaced with $-\dfrac{1}{x}$, which depends on ~x~. The same idea still works.
   a. Let ~K~ be a real number. Check that the function $x\mapsto\dfrac{K}{x}$ is a solution of $y'=-\dfrac{1}{x}\,y$ on $]0\,;+\infty[$.
   b. Let ~y~ be a function differentiable on $]0\,;+\infty[$. Write $y(x)=\dfrac{C(x)}{x}$, with $C(x)=x\,y(x)$. Prove that ~y~ is a solution of the equation if, and only if, $C'(x)=4x^3$ for every ~x>0~. Deduce all the solutions.
   c. Among these solutions, which ones have a finite limit at ~0~?
