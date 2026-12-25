We study the gap between the price and the equilibrium price: it is a geometric sequence, and its common ratio tells us whether the price settles.

1.
   a. In year ~n+1~, the quantity demanded is $120-5p_{n+1}$. The quantity supplied depends on the price in the previous year, year ~n~: it is equal to $4p_n+12$. The price adjusts so that these two quantities are equal, so $120-5p_{n+1}=4p_n+12$. We isolate $p_{n+1}$:

      $$\begin{align*} 5p_{n+1} &= 120-12-4p_n \\ p_{n+1} &= \dfrac{108-4p_n}{5} \\ p_{n+1} &= -0.8p_n+21.6 \end{align*}$$

   b. We apply the relation four times:

      $$\begin{align*} p_1 &= -0.8\times2+21.6=20 \\ p_2 &= -0.8\times20+21.6=5.6 \\ p_3 &= -0.8\times5.6+21.6=17.12 \\ p_4 &= -0.8\times17.12+21.6=7.904 \end{align*}$$

      We have $p_1>p_0$, so the sequence is not decreasing. We have $p_2<p_1$, so it is not increasing. **The sequence ~(p_n)~ is neither increasing nor decreasing**: an expensive year follows a cheap one, and vice versa.

2.
   a. The equation is equivalent to $1.8c=21.6$, so $c=\dfrac{21.6}{1.8}=12$. **The required number is ~c=12~.**
   b. If the price stays equal to €~12~, the quantity demanded is $120-5\times12=60$ and the quantity supplied is $4\times12+12=60$. **Supply and demand are both equal to ~60~ thousand crates.** Nothing then pushes the price to change: if the price is €~12~ one year, it is still €~12~ the following year. This is why it is called the equilibrium price.

3.
   a. We start from ~p_0=2~ on the horizontal axis. We go up to the line with equation $y=-0.8x+21.6$: the ordinate of the point reached is ~p_1~. We move horizontally to the line with equation $y=x$ to carry ~p_1~ over to the horizontal axis, then we start again. The figure shows a few extra steps.

      ```courbe
      x: 0 ; 25
      y: 0 ; 25
      grille: 5 ; 5
      repere: orthonormé
      taille: grande
      p(0) = 2 ; p(n+1) = -0.8*p(n)+21.6 pour n de 0 à 8   orange   escalier   termes
      description: Construction of the terms of the sequence between the lines with equations y = -0.8x + 21.6 and y = x. Starting from p0 = 2, the path winds around the point with coordinates (12, 12) and gets closer to it, like a cobweb.
      ```

   b. The path winds around the point of intersection of the two lines, with coordinates $(12\,;12)$. **We conjecture that the price gets closer and closer to the equilibrium price, €~12~**, sometimes above it and sometimes below it.

4.
   a. For every natural number ~n~, we replace $p_{n+1}$ with its expression:

      $$\begin{align*} v_{n+1} &= p_{n+1}-12 \\ &= -0.8p_n+21.6-12 \\ &= -0.8p_n+9.6 \\ &= -0.8(p_n-12) \\ &= -0.8v_n \end{align*}$$

      **The sequence ~(v_n)~ is geometric, with common ratio ~-0.8~ and first term** $v_0=2-12=-10$.

   b. We deduce that $v_n=-10\times(-0.8)^n$. Since $p_n=v_n+12$, **for every natural number ~n~, $p_n=12-10\times(-0.8)^n$**.
   c. If ~n~ is even, $(-0.8)^n=0.8^n$, so $v_n=-10\times0.8^n$. If ~n~ is odd, $(-0.8)^n=-0.8^n$, so $v_n=10\times0.8^n$. Since $10\times0.8^n$ is positive, both values satisfy the inequalities. For every natural number ~n~:

      $$-10\times0.8^n\leqslant v_n\leqslant10\times0.8^n$$

   d. Since $0<0.8<1$, $\lim\limits_{n \to +\infty} 0.8^n=0$. So the sequences with general terms $-10\times0.8^n$ and $10\times0.8^n$ both tend to ~0~. By the squeeze theorem, $\lim\limits_{n \to +\infty} v_n=0$.

      Since $p_n=v_n+12$, we obtain **$\lim\limits_{n \to +\infty} p_n=12$**: the price settles around the equilibrium price. The conjecture is proved.

5. We calculate the prices as long as the gap from ~12~ is greater than ~0.1~.

   ```python
   n = 0
   p = 2
   while abs(p - 12) > 0.1:
       p = -0.8 * p + 21.6
       n = n + 1
   print(n)
   ```

   The program prints `21`. By question 4) c), the gap between ~p_n~ and ~12~ is exactly $10\times0.8^n$: about €~0.115~ for ~n=20~ and €~0.092~ for ~n=21~. Since $0<0.8<1$, this gap decreases every year. **So from year ~21~ onwards, it always stays below €~0.10~.**

6.
   a. With ~c=12~, we have $p_n=12-(-1.2)^n$. We calculate:

      $$\begin{align*} p_1 &= 12+1.2=13.2 \\ p_2 &= 12-1.44=10.56 \\ p_3 &= 12+1.728=13.728 \\ p_{14} &= 12-1.2^{14}\approx-0.84 \end{align*}$$

      The gap from the equilibrium price is $1.2^n$. Since $1.2>1$, $\lim\limits_{n \to +\infty} 1.2^n=+\infty$: **the gap becomes as large as we like**, even though the first price was very close to equilibrium. In year ~14~, the model gives a negative price, which is absurd. **So the model no longer describes reality over such a long period.**

   b. Setting demand equal to supply gives $120-5p_{n+1}=5p_n$. So $5p_{n+1}=120-5p_n$, and **$p_{n+1}=24-p_n$**. Starting from ~p_0=2~, we obtain $p_1=22$, then $p_2=2$, and so on. **The price alternates endlessly between €~2~ and €~22~**: it does not settle.
   c. We gather the three cases.

      | Supply coefficient | Comparison | Price |
      | --- | --- | --- |
      | $4$ | $4<5$ | settles |
      | $5$ | $5=5$ | alternates endlessly |
      | $6$ | $6>5$ | moves further and further away |

      These coefficients measure the response to a price change of one euro. **In these three cases, the price settles only when supply responds less than demand.**
