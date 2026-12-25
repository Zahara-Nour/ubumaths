The waves of spending form a geometric sequence; the total income is the limit of the sum of its terms.

1. For every natural number ~n~, $d_{n+1}=0.8d_n$: the sequence $(d_n)$ is geometric with common ratio ~0.8~, and $d_n=10\times0.8^n$. Multiplying a wave by ~0.8~ gives the next wave:

   $$\begin{align*} S_n &= d_0+d_1+\ldots+d_n \\ 0.8S_n &= d_1+\ldots+d_n+d_{n+1} \end{align*}$$

   We subtract. The terms $d_1$ to $d_n$ cancel out:

   $$\begin{align*} 0.2S_n &= d_0-d_{n+1} \\ 0.2S_n &= 10-10\times0.8^{n+1} \\ S_n &= 50\left(1-0.8^{n+1}\right) \end{align*}$$

   Since $0<0.8<1$, $0.8^{n+1}$ tends to ~0~, so $\lim\limits_{n \to +\infty} S_n=50$. Now $\dfrac{50}{10}=5$: **the multiplier is ~5~**. The government's spending creates a total income of €~50~ billion.

   For the threshold, we add the waves as long as the total is less than ~45~.

   ```python
   n = 0
   d = 10
   S = 10
   while S < 45:
       n = n + 1
       d = 0.8 * d
       S = S + d
   print(n)
   ```

   The program prints `10`: $S_9\approx44.63$ and $S_{10}\approx45.71$. **The first integer is ~n=10~.**

2. Those who receive an amount save ~20~% of it. From waves ~0~ to ~n~, they received $S_n$, so they saved $0.2S_n$ billion euros in total. Since $S_n$ tends to ~50~, **the amount saved tends to $0.2\times50=10$**.

   **The government's whole €~10~ billion ends up as savings**, shared among all those who received some of it. In the meantime, the same money has been used several times.

3. The same subtraction, with $d_{n+1}=c\times d_n$ and $d_n=10c^n$, gives:

   $$\begin{align*} (1-c)S_n &= 10-10c^{n+1} \\ S_n &= \dfrac{10}{1-c}\left(1-c^{n+1}\right) \end{align*}$$

   We were able to divide by ~1-c~ because ~c<1~. Since ~0<c<1~, $c^{n+1}$ tends to ~0~, so $\lim\limits_{n \to +\infty} S_n=\dfrac{10}{1-c}$. We divide by ~10~: **the multiplier is $\dfrac{1}{1-c}$**.

   If the proportion saved rises to ~25~%, then ~c=0.75~ and the multiplier is $\dfrac{1}{0.25}=4$. The total income falls from €~50~ billion to €~40~ billion. **Saving five percentage points more means losing €~10~ billion of income.**

   Finally, $\dfrac{1}{1-c}=2$ is equivalent to $1-c=\dfrac{1}{2}$. **The multiplier is ~2~ for ~c=0.5~.**

4. After taxes, $100-25=75$ euros are left. The spending is $0.8\times75=60$ euros, one sixth of which, that is €~10~, goes on foreign products. This leaves €~50~ spent within the country, so ~c=0.5~. By question 3), **the new multiplier is ~2~**: the effect is much weaker than in the first model.

   **Limits of the model.** The model assumes that everyone always spends the same proportion of what they receive, that companies are able to produce more, and that prices do not rise when demand increases. If one of these assumptions does not hold, the income actually created may be different.
