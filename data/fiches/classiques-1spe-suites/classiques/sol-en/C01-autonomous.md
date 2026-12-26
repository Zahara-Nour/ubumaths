We follow the number of sides and their length, which form two geometric sequences, then we add up the areas added at each stage.

1. At each stage, every side is replaced by ~4~ segments that are three times shorter. So the number of sides at stage ~n~ is ~3*4^n~ and the length of one side is $\left(\dfrac{1}{3}\right)^n$. Hence:

   $$p_n=3\times4^n\times\left(\dfrac{1}{3}\right)^n=3\times\left(\dfrac{4}{3}\right)^n$$

   The sequence ~(p_n)~ is geometric, with first term ~3>0~ and common ratio ~4/3>1~: it is **strictly increasing**.

2. We multiply the perimeter by ~4/3~ as long as it is not greater than ~100~.

   ```python
   n = 0
   p = 3
   while p <= 100:
       n = n + 1
       p = p * 4 / 3
   print(n)
   ```

   The program displays `13`: the perimeter exceeds ~100~ for the first time at **stage ~13~** ($p_{12}\approx94.7$ and $p_{13}\approx126.3$).

3. At stage ~n+1~, one triangle is added on each of the ~3*4^n~ sides of stage ~n~. Each one is a reduction of the starting triangle, with scale factor $\left(\dfrac{1}{3}\right)^{n+1}$, so its area is $\dfrac{A}{9^{n+1}}$. Hence:

   $$\begin{align*} a_{n+1}-a_n &= 3\times4^n\times\dfrac{A}{9^{n+1}} \\ &= \dfrac{A}{3}\times\left(\dfrac{4}{9}\right)^n \end{align*}$$

   We start from ~a_0=A~ and add the areas of stages ~1~ to ~n~, for ~n>=1~. We recognise the sum of the first ~n~ terms of a geometric sequence with common ratio ~4/9~:

   $$\begin{align*} a_n &= A+\dfrac{A}{3}\left(1+\dfrac{4}{9}+\ldots+\left(\dfrac{4}{9}\right)^{n-1}\right) \\ &= A+\dfrac{A}{3}\times\dfrac{1-\left(\frac{4}{9}\right)^n}{1-\frac{4}{9}} \\ &= A+\dfrac{3A}{5}\left(1-\left(\dfrac{4}{9}\right)^n\right) \\ &= A\left(\dfrac{8}{5}-\dfrac{3}{5}\times\left(\dfrac{4}{9}\right)^n\right) \end{align*}$$

   This formula also gives ~a_0=A~.

4. **The perimeter, yes**: it is multiplied by ~4/3~ at each stage, and it seems to exceed any given number once ~n~ is large enough. **The area, no**: $\dfrac{3}{5}\times\left(\dfrac{4}{9}\right)^n$ is strictly positive, so $a_n<\dfrac{8}{5}A$ for every ~n~. The snowflake has a bounded area and an outline as long as we like.
