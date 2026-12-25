We study the gap between the price and the equilibrium price: it is a geometric sequence, and its common ratio tells us whether the price settles.

1. In year ~n+1~, the demand $120-5p_{n+1}$ is equal to the supply $4p_n+12$, which depends on the price in year ~n~. So:

   $$\begin{align*} 5p_{n+1} &= 108-4p_n \\ p_{n+1} &= -0.8p_n+21.6 \end{align*}$$

   We start from ~p_0=2~ on the horizontal axis. We move vertically to the line with equation $y=-0.8x+21.6$, then horizontally to the line with equation $y=x$, and we start again.

   ```courbe
   x: 0 ; 25
   y: 0 ; 25
   grille: 5 ; 5
   repere: orthonormé
   taille: grande
   p(0) = 2 ; p(n+1) = -0.8*p(n)+21.6 pour n de 0 à 8   orange   escalier   termes
   description: Construction of the terms of the sequence between the lines with equations y = -0.8x + 21.6 and y = x. Starting from p0 = 2, the path winds around the point with coordinates (12, 12) and gets closer to it, like a cobweb.
   ```

   The price is sometimes above and sometimes below the abscissa of the point of intersection, which is close to ~12~. **We conjecture that it gets closer and closer to this value.**

2. The equilibrium price satisfies $c=-0.8c+21.6$, so $1.8c=21.6$ and **~c=12~**. At this price, demand and supply are both equal to ~60~ thousand crates.

   For every natural number ~n~:

   $$\begin{align*} v_{n+1} &= -0.8p_n+21.6-12 \\ &= -0.8p_n+9.6 \\ &= -0.8(p_n-12) \\ &= -0.8v_n \end{align*}$$

   The sequence ~(v_n)~ is geometric, with common ratio ~-0.8~ and first term $v_0=2-12=-10$. So $v_n=-10\times(-0.8)^n$ and **$p_n=12-10\times(-0.8)^n$**.

   If ~n~ is even, $v_n=-10\times0.8^n$. If ~n~ is odd, $v_n=10\times0.8^n$. In both cases:

   $$-10\times0.8^n\leqslant v_n\leqslant10\times0.8^n$$

   Since $0<0.8<1$, $\lim\limits_{n \to +\infty} 0.8^n=0$, so both bounds tend to ~0~. By the squeeze theorem, $\lim\limits_{n \to +\infty} v_n=0$. Hence **$\lim\limits_{n \to +\infty} p_n=12$**: the price settles around the equilibrium price, which proves the conjecture.

3. The gap between ~p_n~ and ~12~ is $10\times0.8^n$. It decreases every year, because $0<0.8<1$: we only need to find the first year in which it is at most ~0.1~.

   ```python
   n = 0
   p = 2
   while abs(p - 12) > 0.1:
       p = -0.8 * p + 21.6
       n = n + 1
   print(n)
   ```

   The program prints `21`: the gap is about €~0.115~ for ~n=20~ and €~0.092~ for ~n=21~. **The gap stays below €~0.10~ from year ~21~ onwards.**

4. **Supply $6p_{n-1}-12$.** The equation $120-5p_{n+1}=6p_n-12$ gives $p_{n+1}=-1.2p_n+26.4$. The constant sequence equal to ~c~ works if $2.2c=26.4$: the equilibrium price is still €~12~. Let $w_n=p_n-12$:

   $$\begin{align*} w_{n+1} &= -1.2p_n+26.4-12 \\ &= -1.2(p_n-12) \\ &= -1.2w_n \end{align*}$$

   The sequence ~(w_n)~ is geometric, with common ratio ~-1.2~ and first term $w_0=11-12=-1$. So $p_n=12-(-1.2)^n$. The first prices are $p_1=13.2$, $p_2=10.56$ and $p_3=13.728$.

   The gap from ~12~ is $1.2^n$. Since $1.2>1$, $\lim\limits_{n \to +\infty} 1.2^n=+\infty$: **the price moves further and further away from the equilibrium price**, even though it started very close to it. Moreover, $p_{14}=12-1.2^{14}\approx-0.84$. A negative price is absurd: **the model no longer makes sense over such a long period.**

   **Supply $5p_{n-1}$.** The equation $120-5p_{n+1}=5p_n$ gives $p_{n+1}=24-p_n$. Starting from ~p_0=2~, we obtain ~22~, then ~2~, then ~22~, etc. **The price alternates endlessly between €~2~ and €~22~.**

   **Conclusion.** When the price changes by one euro, demand changes by ~5~ thousand crates and the following year's supply by ~4~, ~5~ or ~6~ thousand. **In these three cases, the price settles only when supply responds less than demand** ($4<5$).
