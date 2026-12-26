The number in the bracket gets closer to ~1~, but the exponent grows at the same time. The logarithm turns the power into a product, which allows us to find the limit.

1. **The mistake.** The student replaces the bracket by its limit ~1~, but keeps ~n~ in the exponent. But both ~n~ tend to $+\infty$ at the same time. The bracket is always strictly greater than ~1~, and it is multiplied by itself more and more times: "$1^{+\infty}$" is an **indeterminate form**.

   **A useful limit.** For ~h>-1~ and $h\neq0$, since $\ln(1)=0$:

   $$\dfrac{\ln(1+h)}{h}=\dfrac{\ln(1+h)-\ln(1)}{h}$$

   This is the rate of change of $\ln$ between ~1~ and ~1+h~. The function $\ln$ is differentiable at ~1~, with derivative $\dfrac{1}{1}=1$. So **$\dfrac{\ln(1+h)}{h}$ tends to ~1~ as ~h~ tends to ~0~**.

   **The limit we want.** Let $x\neq0$ and ~n>-x~. Then $\dfrac{x}{n}>-1$, so $1+\dfrac{x}{n}>0$. We let $h=\dfrac{x}{n}$, so that $n=\dfrac{x}{h}$:

   $$\begin{align*} \ln\left(\left(1+\dfrac{x}{n}\right)^n\right) &= n\ln(1+h) \\ &= x\times\dfrac{\ln(1+h)}{h} \end{align*}$$

   As ~n~ tends to $+\infty$, ~h~ tends to ~0~. By composition, this logarithm tends to ~x~. The exponential function is continuous at ~x~, so:

   $$\lim\limits_{n \to +\infty} \left(1+\dfrac{x}{n}\right)^n=e^x$$

   For ~x=0~, the sequence is constant, equal to ~1~, and $e^0=1$: the result is still true. In particular, **$\left(1+\dfrac{1}{n}\right)^n$ tends to ~e~**.

2. **The double inequality for $\ln(1+h)$.** On $[0\,;+\infty[$, let $f(h)=h-\ln(1+h)$ and $g(h)=\ln(1+h)-h+\dfrac{h^2}{2}$. Then:

   $$\begin{align*} f'(h) &= 1-\dfrac{1}{1+h}=\dfrac{h}{1+h} \\ g'(h) &= \dfrac{1}{1+h}-1+h=\dfrac{h^2}{1+h} \end{align*}$$

   These derivatives are positive or zero: ~f~ and ~g~ are increasing. Since ~f(0)=0~ and ~g(0)=0~, both are positive or zero on $[0\,;+\infty[$. **The double inequality is proved.**

   **The gap with ~e~.** Let $a=\left(1+\dfrac{1}{n}\right)^n$, so $\ln(a)=n\ln\left(1+\dfrac{1}{n}\right)$. We take $h=\dfrac{1}{n}$ in the double inequality and multiply by ~n~, which is positive:

   $$1-\dfrac{1}{2n}\leqslant\ln(a)\leqslant1$$

   The exponential function is increasing:

   $$e\times e^{-\frac{1}{2n}}\leqslant a\leqslant e$$

   The reminder, with $t=-\dfrac{1}{2n}$, gives $e^{-\frac{1}{2n}}\geqslant1-\dfrac{1}{2n}$. So $e-\dfrac{e}{2n}\leqslant a\leqslant e$, that is:

   $$0\leqslant e-a\leqslant\dfrac{e}{2n}$$

   **To within $10^{-6}$.** It is enough that $\dfrac{e}{2n}\leqslant10^{-6}$, that is $n\geqslant\dfrac{e\times10^6}{2}\approx1359140.9$. **The integer ~n=1359141~ works.**

3. The complement of "winning at least once" is "never winning". The probability of losing one game is ~0.99~, and the games are independent. The probability of winning at least once is therefore:

   $$1-0.99^{100}\approx1-0.366=0.634$$

   **The player has about a ~63~% chance of winning at least once**: winning is not certain.

   With one chance in ~n~ and ~n~ games, this probability is $1-\left(1-\dfrac{1}{n}\right)^n$. By question 1), with ~x=-1~, **it tends to $1-e^{-1}=1-\dfrac{1}{e}\approx0.632$**: it stays close to ~63~%, even for very large values of ~n~.
