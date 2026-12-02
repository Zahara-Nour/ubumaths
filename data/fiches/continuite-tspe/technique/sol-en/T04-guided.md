1. **True.** This is a theorem from the course: a function that is differentiable at ~a~ is continuous at ~a~.
2. **False.** Counterexample: the absolute value function $x\mapsto|x|$ is continuous at ~0~, but it is not differentiable at ~0~ (its difference quotient at ~0~ is ~-1~ on the left and ~1~ on the right: see the exercise "The absolute value function at 0").
3. **True.** It is the contrapositive of statement 1): if ~f~ were differentiable at ~a~, it would be continuous at ~a~.
4. **False.** The square root function is indeed continuous at ~0~: $\lim\limits_{x\to 0^+}\sqrt{x}=0=\sqrt{0}$. But for ~h>0~, its difference quotient at ~0~ is

   $$\dfrac{\sqrt{0+h}-\sqrt{0}}{h}=\dfrac{\sqrt{h}}{h}=\dfrac{1}{\sqrt{h}}$$

   and $\lim\limits_{h\to 0^+}\dfrac{1}{\sqrt{h}}=+\infty$. The difference quotient has no finite limit: the square root function is not differentiable at ~0~.
