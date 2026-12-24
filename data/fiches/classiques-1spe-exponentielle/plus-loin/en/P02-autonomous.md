When ~x~ is large, which one wins: $\mathrm{e}^x$ or a power of ~x~, such as $x^{10}$?

**A definition.** We say that a function **tends to $+\infty$** as ~x~ tends to $+\infty$ if, whatever number ~A>0~ we choose, however huge, the function exceeds ~A~ as soon as ~x~ is large enough, and then stays above ~A~.

*Example.* The square function tends to $+\infty$. For ~A=10000~, we have ~x^2>10000~ as soon as ~x>100~. For any ~A>0~, we have ~x^2>A~ as soon as $x>\sqrt{A}$. By contrast, $x\mapsto5-\dfrac{1}{x}$ keeps increasing for ~x>0~, but never exceeds ~5~: it does not tend to $+\infty$.

1. Compare $\mathrm{e}^x$ and $x^{10}$ with a calculator for ~x=10~, ~x=35~ and ~x=36~. What can we conjecture?
2. Prove that, for every ~x>=0~, $\mathrm{e}^x>x$, then $\mathrm{e}^x>\dfrac{x^2}{2}$, then $\mathrm{e}^x>\dfrac{x^3}{6}$. Deduce that $\dfrac{\mathrm{e}^x}{x^2}$ tends to $+\infty$ as ~x~ tends to $+\infty$, giving, for ~A>0~, a value of ~x~ from which we can be sure that the quotient exceeds ~A~.
3. Let ~n>=1~ be an integer. By applying the inequality $\mathrm{e}^t>t$ to $t=\dfrac{x}{n+1}$, prove that $\dfrac{\mathrm{e}^x}{x^n}$ tends to $+\infty$ as ~x~ tends to $+\infty$. What happens to $x^n\,\mathrm{e}^{-x}$ when ~x~ becomes very large?
4. From what value of ~x~ does the proof in question 3) guarantee that $\mathrm{e}^x>x^{10}$? By studying where $x\mapsto\dfrac{\mathrm{e}^x}{x^{10}}$ is increasing or decreasing, prove that ~x>=36~ is enough. Comment.
