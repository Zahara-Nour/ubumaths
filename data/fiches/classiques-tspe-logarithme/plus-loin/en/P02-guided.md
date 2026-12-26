What happens to $\left(1+\dfrac{1}{n}\right)^n$ when the integer ~n~ becomes very large? A student answers: "$\dfrac{1}{n}$ tends to ~0~, so the bracket tends to ~1~. But $1^n=1$, so the limit is ~1~." We will see why this is wrong, then find the true limit.

Throughout the exercise, ~n~ is an integer, $n\geqslant1$.

1. **The trap.**
   a. Using a calculator, complete the table (round to within $10^{-4}$). Does the student's answer seem right?

      | $n$ | $1$ | $10$ | $100$ | $1000$ |
      | --- | --- | --- | --- | --- |
      | $\left(1+\dfrac{1}{n}\right)^n$ | | | | |

   b. For a fixed ~n~, compare $1+\dfrac{1}{n}$ and ~1~. Where is the mistake in the student's reasoning?
2. **A useful limit.** For ~h>-1~ and $h\neq0$, consider the quotient $\dfrac{\ln(1+h)}{h}$.
   a. Which indeterminate form do we meet as ~h~ tends to ~0~?
   b. Write this quotient as a rate of change of the function $\ln$ at ~1~, that is in the form $\dfrac{\ln(1+h)-\ln(1)}{h}$. Deduce that:

      $$\lim\limits_{h \to 0} \dfrac{\ln(1+h)}{h}=1$$

3. **The limit we want.** Let ~x~ be a fixed real number, $x\neq0$. Take ~n>-x~ and let $h=\dfrac{x}{n}$.
   a. Explain why $1+\dfrac{x}{n}>0$: we can therefore take its logarithm.
   b. Show that:

      $$\ln\left(\left(1+\dfrac{x}{n}\right)^n\right)=x\times\dfrac{\ln(1+h)}{h}$$

   c. Deduce that:

      $$\lim\limits_{n \to +\infty} \left(1+\dfrac{x}{n}\right)^n=e^x$$

      Check that this result is still true for ~x=0~. What is the limit of $\left(1+\dfrac{1}{n}\right)^n$?
4. **How fast?** We return to the case ~x=1~.
   a. By studying two functions on $[0\,;+\infty[$, show that, for every $h\geqslant0$:

      $$h-\dfrac{h^2}{2}\leqslant\ln(1+h)\leqslant h$$

      You may use $f(h)=h-\ln(1+h)$ and $g(h)=\ln(1+h)-h+\dfrac{h^2}{2}$.
   b. By choosing $h=\dfrac{1}{n}$, show that:

      $$1-\dfrac{1}{2n}\leqslant\ln\left(\left(1+\dfrac{1}{n}\right)^n\right)\leqslant1$$

   c. Reminder: $e^t\geqslant1+t$ for every real number ~t~, because the graph of the exponential function lies above its tangent line at ~0~. Deduce that:

      $$0\leqslant e-\left(1+\dfrac{1}{n}\right)^n\leqslant\dfrac{e}{2n}$$

   d. Find an integer ~n~ for which $\left(1+\dfrac{1}{n}\right)^n$ is equal to ~e~ to within $10^{-6}$.
5. **The machine gets it wrong.** To obtain ~e~ with many decimal places, we choose enormous values of ~n~ in Python, $10^{15}$ then $10^{16}$. The first result displayed is about ~3.035~, the second is `1.0`.

   ```python
   print((1 + 10**-15) ** (10**15))
   print((1 + 10**-16) ** (10**16))
   ```

   a. According to question 4) c), can the number $\left(1+10^{-15}\right)^{10^{15}}$ be about ~3.035~?
   b. Python calculates with about ~16~ significant figures. How many digits are needed to write $1+10^{-16}$ exactly? Explain the second result.
   c. Python stores $1+10^{-15}$ as approximately $1+1.11\times10^{-15}$. Explain the first result, using question 3).
6. **One chance in ~n~.** In a game, the probability of winning is $\dfrac{1}{n}$, with $n\geqslant2$. We play ~n~ independent games.
   a. Show that the probability of winning no game at all is $\left(1-\dfrac{1}{n}\right)^n$. What is its limit as ~n~ tends to $+\infty$?
   b. A player claims: "I have one chance in ~100~ of winning and I play ~100~ times, so I am certain to win at least once." Calculate the probability that this player wins at least once. Compare it with $1-\dfrac{1}{e}$.
