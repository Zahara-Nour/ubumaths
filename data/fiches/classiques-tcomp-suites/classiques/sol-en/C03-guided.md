The waves of spending form a geometric sequence; the total income is the limit of the sum of its terms.

1.
   a. We multiply by ~0.8~ at each wave: $d_1=0.8\times10=8$ and $d_2=0.8\times8=6.4$. **Waves ~1~ and ~2~ amount to €~8~ billion and €~6.4~ billion.**
   b. For every natural number ~n~, $d_{n+1}=0.8d_n$. **The sequence $(d_n)$ is geometric with common ratio ~0.8~** and first term $d_0=10$, so $d_n=10\times0.8^n$. Since $0<0.8<1$, $\lim\limits_{n \to +\infty} 0.8^n=0$, so **$\lim\limits_{n \to +\infty} d_n=0$**: the waves become negligible.

2.
   a. We add the waves one by one. Since $d_3=0.8\times6.4=5.12$:

      $$\begin{align*} S_1 &= 10+8=18 \\ S_2 &= 18+6.4=24.4 \\ S_3 &= 24.4+5.12=29.52 \end{align*}$$

   b. Multiplying a wave by ~0.8~ gives the next wave:

      $$\begin{align*} S_n &= d_0+d_1+\ldots+d_n \\ 0.8S_n &= d_1+\ldots+d_n+d_{n+1} \end{align*}$$

      We subtract. The terms $d_1$ to $d_n$ cancel out:

      $$\begin{align*} S_n-0.8S_n &= d_0-d_{n+1} \\ 0.2S_n &= 10-10\times0.8^{n+1} \\ S_n &= \dfrac{10}{0.2}\left(1-0.8^{n+1}\right) \\ S_n &= 50\left(1-0.8^{n+1}\right) \end{align*}$$

   c. Since $0<0.8<1$, $0.8^{n+1}$ tends to ~0~. So **$\lim\limits_{n \to +\infty} S_n=50$**: the total income created approaches €~50~ billion. Now $\dfrac{50}{10}=5$. **The government's spending is multiplied by ~5~: the multiplier is ~5~.**

3. We add the waves as long as the total is less than ~45~.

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

   **The program prints `10`**: $S_9\approx44.63$ and $S_{10}\approx45.71$. Ten waves after the government's spending, more than ~90~% of the total income has already been created.

4. Those who receive an amount save ~20~% of it. From waves ~0~ to ~n~, they received $S_n$, so they saved $0.2S_n$ billion euros in total. Since $S_n$ tends to ~50~, **the amount saved tends to $0.2\times50=10$**.

   The government's money has not disappeared: **the whole €~10~ billion ends up as savings**, shared among all those who received some of it. In the meantime, the same money has been used several times.

5.
   a. We again let $S_n$ be the income created by waves ~0~ to ~n~. This time $d_{n+1}=c\times d_n$, so $d_n=10c^n$. The same subtraction gives:

      $$\begin{align*} S_n-c\times S_n &= d_0-d_{n+1} \\ (1-c)S_n &= 10-10c^{n+1} \\ S_n &= \dfrac{10}{1-c}\left(1-c^{n+1}\right) \end{align*}$$

      We were able to divide by ~1-c~ because ~c<1~. Since ~0<c<1~, $c^{n+1}$ tends to ~0~, so $\lim\limits_{n \to +\infty} S_n=\dfrac{10}{1-c}$. Dividing by the initial €~10~ billion, **we obtain the multiplier: $\dfrac{1}{1-c}$**.

   b. If the proportion saved is ~25~%, then ~c=0.75~ and the multiplier is $\dfrac{1}{0.25}=4$. The total income tends to $4\times10=40$ billion euros, instead of ~50~. **Saving five percentage points more means losing €~10~ billion of income.**
   c. The equation $\dfrac{1}{1-c}=2$ is equivalent to $1-c=\dfrac{1}{2}$. **The multiplier is ~2~ for ~c=0.5~**: half of the money received is spent within the country.

6.
   a. Out of €~100~ received, $100-25=75$ euros are left after taxes. The spending is $0.8\times75=60$ euros. One sixth of it, that is $\dfrac{60}{6}=10$ euros, buys foreign products. This leaves $60-10=50$ euros spent within the country. **The required proportion is ~c=0.5~ and the multiplier is ~2~**, by question 5) c). The effect is much weaker than in the first model.
   b. One possible answer: the model assumes that everyone always spends the same proportion of what they receive. It also assumes that companies are able to produce more, and that prices do not rise when demand increases. **If one of these assumptions does not hold, the income actually created may be different.**
