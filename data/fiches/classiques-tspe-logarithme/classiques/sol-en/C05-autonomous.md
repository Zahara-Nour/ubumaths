The logarithm turns the quotient $\dfrac{d+1}{d}$ into a difference: the sum of the probabilities simplifies, and the times can be calculated.

1. For ~d~ from ~1~ to ~9~, $1+\dfrac{1}{d}>1$. The function $\ln$ is strictly increasing, so $\ln\left(1+\dfrac{1}{d}\right)>\ln(1)=0$. Since $\ln(10)>0$, we have ~p(d)>0~.

   Moreover, $\ln\left(\dfrac{d+1}{d}\right)=\ln(d+1)-\ln(d)$, so $p(d)=\log(d+1)-\log(d)$. The sum ~S~ of the nine probabilities is:

   $$\begin{align*} S &= (\log(2)-\log(1))+(\log(3)-\log(2)) \\ &+\ldots+(\log(10)-\log(9)) \end{align*}$$

   The terms from $\log(2)$ to $\log(9)$ cancel in pairs. What remains is $\log(10)-\log(1)=1$. **The nine numbers are positive and their sum is ~1~: this is a probability distribution.** We find **$p(1)\approx0.301$ and $p(9)\approx0.046$**.

2. We have $C'(t)=1\,000\ln(1.05)\,\mathrm{e}^{t\ln(1.05)}$ and $\ln(1.05)>0$, because ~1.05>1~. So $C'(t)>0$: the function ~C~ is strictly increasing. For ~d~ an integer from ~1~ to ~10~:

   $$\begin{align*} C(t)=1\,000d &\iff t\ln(1.05)=\ln(d) \\ &\iff t=\dfrac{\ln(d)}{\ln(1.05)} \end{align*}$$

   The leading digit is ~d~ when $1\,000d\leqslant C(t)<1\,000(d+1)$. So this lasts:

   $$\dfrac{\ln(d+1)-\ln(d)}{\ln(1.05)}=\dfrac{\ln\left(1+\frac{1}{d}\right)}{\ln(1.05)}$$

   The total time is the time at which $C(t)=10\,000$, that is $\dfrac{\ln(10)}{\ln(1.05)}\approx47.2$ years. The proportion of the time is the quotient of the two:

   $$\dfrac{\ln\left(1+\frac{1}{d}\right)}{\ln(1.05)}\times\dfrac{\ln(1.05)}{\ln(10)}=\dfrac{\ln\left(1+\frac{1}{d}\right)}{\ln(10)}$$

   **This is ~p(d)~.** The number $\ln(1.05)$ has disappeared: **the rate does not matter**, provided that the capital always grows at the same pace. For example, the leading digit is ~1~ for about ~14.2~ years, and ~9~ for about ~2.2~ years.

3.
   a. **For ~n=1~**, the powers with a single digit are ~1~, ~2~, ~4~ and ~8~. Only ~1~ starts with ~1~.

      **For $n\geqslant2$**, we look for the powers greater than or equal to $10^{n-1}$ and strictly less than $2\times10^{n-1}$. Since ~2^k~ tends to $+\infty$ as ~k~ tends to $+\infty$, there is a first power of ~2~ greater than or equal to $10^{n-1}$. We call it ~2^k~.

      The previous one satisfies $2^{k-1}<10^{n-1}$, so $2^k<2\times10^{n-1}$: ~2^k~ is suitable. The next one satisfies $2^{k+1}\geqslant2\times10^{n-1}$: it is not suitable, nor are those after it. Those before it are too small. **So there is exactly one.**
   b. For each ~n~ from ~1~ to ~301~, the power found is the first one with ~n~ digits: it does not exceed $2^{999}$, which has ~301~ digits. **So there are ~301~ powers that start with ~1~, that is ~30.1~%.** This is almost exactly $p(1)\approx0.301$.
