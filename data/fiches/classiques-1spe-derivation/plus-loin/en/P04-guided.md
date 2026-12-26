**L'Hôpital's rule** is named after the Marquis de L'Hôpital, author of the first textbook on differential calculus (1696), who owed it to Johann Bernoulli. It uses derivatives to study certain quotients.

Sources: G. de L'Hôpital, Analyse des infiniment petits pour l'intelligence des lignes courbes, 1696; correspondence of Johann Bernoulli, published in 1955.

**Limit at a number.** Let ~a~ be a number and ~q~ a function defined near ~a~, but not necessarily at ~a~. If $q(x)$ gets as close as we like to a number ~L~ as ~x~ gets close to ~a~ without being equal to ~a~, we say that ~L~ is the **limit** of ~q~ at ~a~, and we write:

$$\lim_{x\to a}q(x)=L$$

For example, $\lim_{x\to3}(x^2+1)=10$. The derivative at a point is a limit: by setting ~x=a+h~ in the rate of change, we obtain:

$$f'(a)=\lim_{x\to a}\dfrac{f(x)-f(a)}{x-a}$$

**Limit of a quotient.** We assume the following property: if $f(x)$ gets close to ~L~ and if $g(x)$ gets close to a number ~M~ **other than ~0~**, then $\dfrac{f(x)}{g(x)}$ gets close to $\dfrac{L}{M}$.

**The form $\dfrac{0}{0}$.** If $f(x)$ and $g(x)$ both get close to ~0~, this property no longer applies and anything can happen. As ~x~ gets close to ~0~, the quotients $\dfrac{5x}{x}$ and $\dfrac{x^2}{x}$ are both of this form; yet the first always equals ~5~, and the second, equal to ~x~, gets close to ~0~. We say that $\dfrac{0}{0}$ is an **indeterminate form**.

1. The simple rule. Let ~f~ and ~g~ be two differentiable functions on an interval containing ~a~, such that ~f(a)=g(a)=0~ and $g'(a)\neq0$. We assume that ~g(x)~ is not zero when ~x~ is close enough to ~a~ and different from ~a~.
   a. By dividing the numerator and the denominator by ~x-a~, prove that, for these numbers ~x~:

      $$\dfrac{f(x)}{g(x)}=\dfrac{f(x)-f(a)}{x-a}\div\dfrac{g(x)-g(a)}{x-a}$$

   b. Deduce the rule: $\lim_{x\to a}\dfrac{f(x)}{g(x)}=\dfrac{f'(a)}{g'(a)}$.
2. First examples.
   a. Check that $\dfrac{x^2+x-6}{x^2-4}$ is of the form $\dfrac{0}{0}$ at ~2~, then find its limit at ~2~ using the rule.
   b. Check this result without the rule, by taking out the factor ~x-2~ in the numerator and in the denominator.
   c. Find $\lim_{x\to1}\dfrac{\sqrt{x}-1}{x^3-1}$.
   d. Let ~n~ and ~m~ be two strictly positive integers. Find $\lim_{x\to1}\dfrac{x^n-1}{x^m-1}$.
3. A trap. Find the limit at ~1~ of $\dfrac{x+1}{x+2}$. What number do we get if we replace the numerator and the denominator by their derivatives? Why does the rule not apply?
4. The general rule. When $g'(a)=0$, the simple rule says nothing. Let ~f~ and ~g~ be two differentiable functions on an interval containing ~a~, such that ~f(a)=g(a)=0~. We suppose that ~g~ and ~g'~ are not zero near ~a~, except perhaps at ~a~.

   We assume **Rolle's theorem**: if a differentiable function takes the same value at two numbers, then its derivative is zero for at least one number strictly between them. (Between two points at the same height, the curve has a horizontal tangent.)

   We choose a number ~x~ close to ~a~ and different from ~a~. This number is **fixed**: ~f(x)~ and ~g(x)~ are therefore constants. Consider the function ~k~ of the variable ~t~ defined by:

   $$k(t)=f(t)\times g(x)-g(t)\times f(x)$$

   a. Work out $k(a)$ and $k(x)$.
   b. Work out $k'(t)$. Deduce that there is a number ~c~ strictly between ~a~ and ~x~ such that:

      $$\dfrac{f(x)}{g(x)}=\dfrac{f'(c)}{g'(c)}$$

   c. Suppose that $\dfrac{f'(t)}{g'(t)}$ has limit ~L~ as ~t~ gets close to ~a~. What number does ~c~ get close to as ~x~ gets close to ~a~? Deduce that $\lim_{x\to a}\dfrac{f(x)}{g(x)}=L$.
5. The general rule in action.
   a. Let ~f(x)=x^3-3x+2~ and ~g(x)=x^2-2x+1~. Check that ~f(1)=g(1)=0~ and that ~f'(1)=g'(1)=0~. Simplify $\dfrac{f'(x)}{g'(x)}$ for $x\neq1$, then deduce $\lim_{x\to1}\dfrac{f(x)}{g(x)}$.
   b. Expand ~(x-1)^2*(x+2)~, then check this result without the rule.
   c. Let $f(x)=2\sqrt{x}-x-1$ and ~g(x)=(x-1)^2~, for ~x>0~. Using the equality $x-1=(\sqrt{x}-1)(\sqrt{x}+1)$, prove that, for $x\neq1$:

      $$\dfrac{f'(x)}{g'(x)}=-\dfrac{1}{2\sqrt{x}(1+\sqrt{x})}$$

   d. Deduce $\lim_{x\to1}\dfrac{2\sqrt{x}-x-1}{(x-1)^2}$.
