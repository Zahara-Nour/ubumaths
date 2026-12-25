Very far from the origin, some curves look like a line that is neither horizontal nor vertical. How can we find this line, and how can we tell that there is none?

**Definition.** Let ~a~ and ~b~ be two real numbers. The line with equation ~y=ax+b~ is an **asymptote** to the curve of a function ~u~ at $+\infty$ when the vertical gap between the curve and the line tends to ~0~:

$$\lim\limits_{x \to +\infty} \left(u(x)-(ax+b)\right)=0$$

An asymptote at $-\infty$ is defined in the same way. If $a\neq0$, the asymptote is called **oblique**. The curve is above the line when the gap is positive, and below it when the gap is negative.

**Criterion (assumed).** The line with equation ~y=ax+b~ is an asymptote to the curve of ~u~ at $+\infty$ if and only if both of these conditions hold:

- $\dfrac{u(x)}{x}$ tends to ~a~ at $+\infty$;
- ~u(x)-ax~ tends to ~b~ at $+\infty$.

The criterion is the same at $-\infty$. So first look for ~a~, then for ~b~. If one of the two limits does not exist or is infinite, the curve has no asymptote with equation ~y=ax+b~.

**A worked example.** Let ~p~ be the function defined for $x\neq0$ by $p(x)=x-3+\dfrac{1}{x}$.

- The quotient $\dfrac{p(x)}{x}=1-\dfrac{3}{x}+\dfrac{1}{x^2}$ tends to ~1~ at $+\infty$: take ~a=1~.
- The difference $p(x)-x=-3+\dfrac{1}{x}$ tends to ~-3~: take ~b=-3~.

So the line with equation ~y=x-3~ is an asymptote to the curve of ~p~ at $+\infty$. The gap is $p(x)-(x-3)=\dfrac{1}{x}$: for ~x>0~, the curve is above the line.

1. For $x\neq-1$, let $f(x)=\dfrac{2x^2+3x-1}{x+1}$. Find three real numbers ~a~, ~b~ and ~c~ such that, for every $x\neq-1$:

   $$f(x)=ax+b+\dfrac{c}{x+1}$$

   Deduce all the asymptotes of the curve of ~f~, then the position of the curve relative to its oblique asymptote.
2. Let $g(x)=\sqrt{x^2+4x+5}$. Prove that ~g~ is defined on $\mathbb{R}$. Find the asymptote to its curve at $+\infty$, then at $-\infty$, and the position of the curve relative to each of them.

   You may use a conjugate expression, and remember that $\sqrt{x^2}=-x$ when ~x<0~.
3. For $x\geqslant0$, let $h(x)=x+\sqrt{x}$. Does the curve of ~h~ have an asymptote at $+\infty$? What does this example show about the criterion?
