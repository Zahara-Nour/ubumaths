What happens to $\left(1+\dfrac{1}{n}\right)^n$ when the integer ~n~ becomes very large? A student answers: "$\dfrac{1}{n}$ tends to ~0~, so the bracket tends to ~1~. But $1^n=1$, so the limit is ~1~." And yet, for ~n=1000~, the calculator displays about ~2.7169~.

Throughout the exercise, ~n~ is an integer, $n\geqslant1$.

1. **The limit.** Explain the student's mistake. Using a rate of change of the function $\ln$ at ~1~, find the limit of $\dfrac{\ln(1+h)}{h}$ as ~h~ tends to ~0~. Then prove that, for every real number ~x~:

   $$\lim\limits_{n \to +\infty} \left(1+\dfrac{x}{n}\right)^n=e^x$$

   You may calculate the logarithm of $\left(1+\dfrac{x}{n}\right)^n$ for ~n>-x~, and let $h=\dfrac{x}{n}$.
2. **The speed.** Prove that, for every $h\geqslant0$:

   $$h-\dfrac{h^2}{2}\leqslant\ln(1+h)\leqslant h$$

   Reminder: $e^t\geqslant1+t$ for every real number ~t~, because the graph of the exponential function lies above its tangent line at ~0~. Deduce that:

   $$0\leqslant e-\left(1+\dfrac{1}{n}\right)^n\leqslant\dfrac{e}{2n}$$

   Find an integer ~n~ for which $\left(1+\dfrac{1}{n}\right)^n$ is equal to ~e~ to within $10^{-6}$.
3. **The game.** A player claims: "I have one chance in ~100~ of winning and I play ~100~ independent games, so I am certain to win at least once." Calculate the probability that this player wins at least once. What happens to this probability if ~100~ is replaced by a larger and larger integer ~n~?
