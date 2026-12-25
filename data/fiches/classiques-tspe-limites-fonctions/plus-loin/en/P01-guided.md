Very far from the origin, some curves look like a line that is neither horizontal nor vertical. How can we find this line, and how can we tell that there is none?

**Definition.** Let ~a~ and ~b~ be two real numbers. The line with equation ~y=ax+b~ is an **asymptote** to the curve of a function ~u~ at $+\infty$ when:

$$\lim\limits_{x \to +\infty} \left(u(x)-(ax+b)\right)=0$$

An asymptote at $-\infty$ is defined in the same way. If $a\neq0$, the asymptote is called **oblique**; if ~a=0~, it is the usual horizontal asymptote.

The number ~u(x)-(ax+b)~ is the **vertical gap** between the curve and the line at ~x~. If it is positive, the curve is above the line; if it is negative, the curve is below it.

**A worked example.** Let ~p~ be the function defined for $x\neq0$ by $p(x)=x-3+\dfrac{1}{x}$. The gap between the curve of ~p~ and the line with equation ~y=x-3~ is:

$$p(x)-(x-3)=\dfrac{1}{x}$$

It tends to ~0~ at $+\infty$ and at $-\infty$: the line with equation ~y=x-3~ is an oblique asymptote to the curve on both sides. The curve is above the line for ~x>0~ and below it for ~x<0~. When ~x~ is equal to ~100~, the gap is already only ~0.01~.

1. **A function with a quotient.** For $x\neq-1$, let $f(x)=\dfrac{2x^2+3x-1}{x+1}$.
   a. Prove that, for every $x\neq-1$:

      $$f(x)=2x+1-\dfrac{2}{x+1}$$

   b. Deduce that the curve of ~f~ has the same oblique asymptote at $+\infty$ and at $-\infty$. Give its equation.
   c. Study the position of the curve relative to this asymptote.
   d. Find the limits of ~f~ at ~-1~, from the right and then from the left. Interpret them graphically.
2. **Finding the line when it is not known.** Let ~u~ be a function defined on an interval $[c\,;+\infty[$, with ~c>0~, and let ~a~ and ~b~ be two real numbers. Let ~d(x)=u(x)-(ax+b)~.
   a. Suppose that the line with equation ~y=ax+b~ is an asymptote to the curve of ~u~ at $+\infty$. Check that, for every $x\geqslant c$:

      $$\dfrac{u(x)}{x}=a+\dfrac{b}{x}+\dfrac{d(x)}{x}$$

      Deduce the limit of $\dfrac{u(x)}{x}$, then that of ~u(x)-ax~, at $+\infty$.
   b. Conversely, suppose that $\dfrac{u(x)}{x}$ tends to ~a~ and that ~u(x)-ax~ tends to ~b~ at $+\infty$. Prove that the line with equation ~y=ax+b~ is an asymptote to the curve of ~u~ at $+\infty$.

   This proves a **criterion**, which also holds at $-\infty$: first look for the limit ~a~ of $\dfrac{u(x)}{x}$, then for the limit ~b~ of ~u(x)-ax~. If one of these two limits does not exist or is infinite, the curve has no asymptote with equation ~y=ax+b~.

   In the worked example, $\dfrac{p(x)}{x}=1-\dfrac{3}{x}+\dfrac{1}{x^2}$ tends to ~1~, then $p(x)-x=-3+\dfrac{1}{x}$ tends to ~-3~: we find the line with equation ~y=x-3~ again.
3. **A function with a square root.** Let $g(x)=\sqrt{x^2+4x+5}$.
   a. Check that ~x^2+4x+5=(x+2)^2+1~. Deduce that ~g~ is defined on $\mathbb{R}$.
   b. Prove that, for every ~x>0~:

      $$\dfrac{g(x)}{x}=\sqrt{1+\dfrac{4}{x}+\dfrac{5}{x^2}}$$

      Deduce the limit of $\dfrac{g(x)}{x}$ at $+\infty$.
   c. Which indeterminate form appears in the limit of ~g(x)-x~ at $+\infty$? By multiplying and dividing by the conjugate expression ~g(x)+x~, prove that, for every ~x>0~:

      $$g(x)-x=\dfrac{4x+5}{g(x)+x}$$

   d. By dividing the numerator and the denominator by ~x~, find the limit of ~g(x)-x~ at $+\infty$. Give the asymptote to the curve of ~g~ at $+\infty$.
   e. For ~x<0~, we have $\sqrt{x^2}=-x$. Using the same method, this time with ~g(x)+x~, find the asymptote to the curve of ~g~ at $-\infty$.
   f. Work out ~(g(x))^2-(x+2)^2~. Deduce that ~g(x)>|x+2|~ for every real number ~x~, then the position of the curve relative to its two asymptotes.
4. **When there is no asymptote.** Prove that the curves of these three functions have no asymptote at $+\infty$.
   a. The square function.
   b. The function ~h~ defined on $[0\,;+\infty[$ by $h(x)=x+\sqrt{x}$.
   c. The function ~k~ defined on $\mathbb{R}$ by $k(x)=x+\sin(x)$. You may work out ~k(x)-x~ for $x=n\pi$, then for $x=\dfrac{\pi}{2}+2n\pi$, where ~n~ is a natural number.
5. **Summary.** An **infinite branch** of a curve is a part of the curve that moves away from the origin without limit. Write a method for deciding whether a curve has an asymptote at $+\infty$ and for finding its equation. Illustrate each case with a function from this exercise.
