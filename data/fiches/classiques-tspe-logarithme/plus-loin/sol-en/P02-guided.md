The number in the bracket gets closer to ~1~, but the exponent grows at the same time. The logarithm turns the power into a product, and shows which of the two effects wins: neither, they balance each other.

1.
   a. We obtain:

      | $n$ | $1$ | $10$ | $100$ | $1000$ |
      | --- | --- | --- | --- | --- |
      | $\left(1+\dfrac{1}{n}\right)^n$ | $2$ | $2.5937$ | $2.7048$ | $2.7169$ |

      The values increase and move away from ~1~: **the student's answer seems wrong**.

   b. For each ~n~, the number $1+\dfrac{1}{n}$ is strictly greater than ~1~. **The student replaces the bracket by its limit ~1~, but keeps ~n~ in the exponent**: both ~n~ must tend to $+\infty$ at the same time. The bracket is never equal to ~1~, and it is multiplied by itself more and more times: "$1^{+\infty}$" is an indeterminate form.

2.
   a. As ~h~ tends to ~0~, $\ln(1+h)$ tends to $\ln(1)=0$: this is the indeterminate form **"$\dfrac{0}{0}$"**.

   b. Since $\ln(1)=0$:

      $$\dfrac{\ln(1+h)}{h}=\dfrac{\ln(1+h)-\ln(1)}{h}$$

      This is the rate of change of $\ln$ between ~1~ and ~1+h~. The function $\ln$ is differentiable at ~1~, so this rate tends to its derivative at ~1~, which is $\dfrac{1}{1}=1$. **The limit is ~1~.**

3.
   a. Since ~n>0~, we can divide ~n>-x~ by ~n~: $1>-\dfrac{x}{n}$, so **$1+\dfrac{x}{n}>0$**.

   b. We use $\ln(a^n)=n\ln(a)$. Since $h=\dfrac{x}{n}$ and $h\neq0$, we have $n=\dfrac{x}{h}$. So:

      $$\begin{align*} \ln\left(\left(1+\dfrac{x}{n}\right)^n\right) &= n\ln(1+h) \\ &= \dfrac{x}{h}\times\ln(1+h) \\ &= x\times\dfrac{\ln(1+h)}{h} \end{align*}$$

   c. As ~n~ tends to $+\infty$, $h=\dfrac{x}{n}$ tends to ~0~. By question 2) and by composition, $\dfrac{\ln(1+h)}{h}$ tends to ~1~. So $\ln\left(\left(1+\dfrac{x}{n}\right)^n\right)$ tends to ~x~.

      We return to the number itself with the exponential, because $a=e^{\ln(a)}$ for ~a>0~. The exponential function is continuous at ~x~, so:

      $$\lim\limits_{n \to +\infty} \left(1+\dfrac{x}{n}\right)^n=e^x$$

      For ~x=0~, the sequence is constant, equal to $1^n=1$, and $e^0=1$: **the result is still true**. For ~x=1~, **the limit of $\left(1+\dfrac{1}{n}\right)^n$ is ~e~**, about ~2.718~.

4.
   a. For $h\geqslant0$, both functions are differentiable. First:

      $$f'(h)=1-\dfrac{1}{1+h}=\dfrac{h}{1+h}$$

      This derivative is positive or zero: ~f~ is increasing on $[0\,;+\infty[$. Since ~f(0)=0~, we have $f(h)\geqslant0$, so $\ln(1+h)\leqslant h$.

      Next:

      $$\begin{align*} g'(h) &= \dfrac{1}{1+h}-1+h \\ &= \dfrac{1+(h-1)(h+1)}{1+h} \\ &= \dfrac{h^2}{1+h} \end{align*}$$

      This derivative is positive or zero: ~g~ is increasing on $[0\,;+\infty[$. Since ~g(0)=0~, we have $g(h)\geqslant0$, so $\ln(1+h)\geqslant h-\dfrac{h^2}{2}$. **The double inequality is proved.**

   b. With $h=\dfrac{1}{n}$:

      $$\dfrac{1}{n}-\dfrac{1}{2n^2}\leqslant\ln\left(1+\dfrac{1}{n}\right)\leqslant\dfrac{1}{n}$$

      We multiply by ~n~, which is positive:

      $$1-\dfrac{1}{2n}\leqslant n\ln\left(1+\dfrac{1}{n}\right)\leqslant1$$

      The number in the middle is indeed $\ln\left(\left(1+\dfrac{1}{n}\right)^n\right)$.

   c. Let $a=\left(1+\dfrac{1}{n}\right)^n$. The exponential function is increasing, so:

      $$e^{1-\frac{1}{2n}}\leqslant a\leqslant e$$

      The reminder, with $t=-\dfrac{1}{2n}$, gives $e^{-\frac{1}{2n}}\geqslant1-\dfrac{1}{2n}$. We multiply by ~e~:

      $$a\geqslant e\left(1-\dfrac{1}{2n}\right)=e-\dfrac{e}{2n}$$

      So $e-\dfrac{e}{2n}\leqslant a\leqslant e$, that is **$0\leqslant e-a\leqslant\dfrac{e}{2n}$**.

   d. It is enough that $\dfrac{e}{2n}\leqslant10^{-6}$, that is $n\geqslant\dfrac{e\times10^6}{2}$. Now $\dfrac{e\times10^6}{2}\approx1359140.9$. **The integer ~n=1359141~ works**, and so do all the following ones. The sequence converges slowly: we multiply more than a million factors for this accuracy.

5.
   a. By question 4) c), $\left(1+\dfrac{1}{n}\right)^n\leqslant e$ for every ~n~. But ~e<2.72~, so **this number cannot be about ~3.035~**: the error comes from the machine. The true value is equal to ~e~ to within $2\times10^{-15}$.

   b. The number $1+10^{-16}$ is written ~1~, then a decimal point, ~15~ zeros and a ~1~: this takes ~17~ digits. Python keeps only about ~16~: **it rounds $1+10^{-16}$ to ~1~**, then calculates $1^{10^{16}}=1$. Here, and only here, "~1~ to the power ~n~" is equal to ~1~.

   c. With $n=10^{15}$, Python actually calculates $\left(1+\dfrac{1.11}{n}\right)^n$. By question 3), with ~x=1.11~, this number is close to $e^{1.11}\approx3.03$. **A small rounding error, amplified by an enormous exponent, gives a very wrong result.**

6.
   a. The probability of losing one game is $1-\dfrac{1}{n}$. The ~n~ games are independent, so we multiply the probabilities: **the probability of winning none of them is $\left(1-\dfrac{1}{n}\right)^n$**.

      This is question 3) with ~x=-1~: **the limit is $e^{-1}=\dfrac{1}{e}\approx0.368$**.

   b. The complement of "winning at least once" is "never winning". For ~n=100~:

      $$1-0.99^{100}\approx1-0.366=0.634$$

      The player has **about a ~63~% chance of winning at least once**, not ~100~%. This is very close to $1-\dfrac{1}{e}\approx0.632$.
