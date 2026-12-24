When ~x~ is large, which one wins: $\mathrm{e}^x$ or $x^{10}$? A table of values gives an idea; only a proof can settle the matter for every power.

1. First duel.
   a. Complete the table with a calculator (two digits after the point, in standard form).

      | $x$ | $x^{10}$ | $\mathrm{e}^x$ |
      | --- | --- | --- |
      | $2$ | $\ldots$ | $\ldots$ |
      | $10$ | $\ldots$ | $\ldots$ |
      | $35$ | $\ldots$ | $\ldots$ |
      | $36$ | $\ldots$ | $\ldots$ |
      | $50$ | $\ldots$ | $\ldots$ |

   b. What would we think if we stopped at ~x=10~? What does the rest of the table suggest?
2. Against ~x^2~. In this question, ~x>=0~.
   a. Study where $f(x)=\mathrm{e}^x-x$ is increasing or decreasing on $[0\,;+\infty[$. Deduce that $\mathrm{e}^x>x$.
   b. By differentiating $g(x)=\mathrm{e}^x-\dfrac{x^2}{2}$, prove that $\mathrm{e}^x>\dfrac{x^2}{2}$.
   c. Prove in the same way that $\mathrm{e}^x>\dfrac{x^3}{6}$. Deduce that, for every ~x>0~:

      $$\dfrac{\mathrm{e}^x}{x^2}>\dfrac{x}{6}$$

   d. **A definition.** We say that a function **tends to $+\infty$** as ~x~ tends to $+\infty$ if, whatever number ~A>0~ we choose, however huge, the function exceeds ~A~ as soon as ~x~ is large enough, and then stays above ~A~.

      *Example.* The square function tends to $+\infty$. For ~A=10000~, we have ~x^2>10000~ as soon as ~x>100~. For any ~A>0~, we have ~x^2>A~ as soon as $x>\sqrt{A}$. By contrast, $x\mapsto5-\dfrac{1}{x}$ keeps increasing for ~x>0~, but never exceeds ~5~: it does not tend to $+\infty$.

      Let ~A>0~. Prove that $\dfrac{\mathrm{e}^x}{x^2}>A$ as soon as ~x>=6A~. Conclude.
3. Against every power. Let ~n>=1~ be an integer and ~x>0~.
   a. In the inequality $\mathrm{e}^t>t$, true for ~t>=0~, we take $t=\dfrac{x}{n+1}$. By raising both sides to the power ~n+1~, prove that:

      $$\mathrm{e}^x>\dfrac{x^{n+1}}{(n+1)^{n+1}}$$

   b. Deduce that:

      $$\dfrac{\mathrm{e}^x}{x^n}>\dfrac{x}{(n+1)^{n+1}}$$

      Let ~A>0~. From what value of ~x~ can we be sure that $\dfrac{\mathrm{e}^x}{x^n}>A$? Conclude.
   c. Prove that $0<x^n\,\mathrm{e}^{-x}<\dfrac{(n+1)^{n+1}}{x}$. What happens to $x^n\,\mathrm{e}^{-x}$ when ~x~ becomes very large?
4. Back to ~x^{10}~.
   a. From what value of ~x~ does question 3) guarantee that $\mathrm{e}^x>x^{10}$?
   b. Let $h(x)=\dfrac{\mathrm{e}^x}{x^{10}}$ for ~x>0~. Prove that $h'(x)=\dfrac{(x-10)\,\mathrm{e}^x}{x^{11}}$. Deduce that $\mathrm{e}^x>x^{10}$ as soon as ~x>=36~. Compare with question a).
