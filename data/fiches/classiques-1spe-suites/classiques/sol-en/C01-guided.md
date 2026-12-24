We follow the number of sides and their length separately: they form two geometric sequences, and their product gives the perimeter. For the area, we add up the areas added at each stage.

1.
   a. The triangle has three sides of length ~1~: ~c_0=3~, ~l_0=1~ and ~p_0=3~.
   b. Each side is divided into three; the middle segment is erased and replaced by the other two sides of the small triangle. So one side is replaced by **~4~ segments**, three times shorter. Hence ~c_1=3*4=12~, ~l_1=1/3~ and ~p_1=12*1/3=4~.

2.
   a. From question 1) b), ~c_{n+1}=4c_n~ and ~l_{n+1}=1/3 l_n~. The sequence ~(c_n)~ is geometric with common ratio ~4~ and first term ~c_0=3~; the sequence ~(l_n)~ is geometric with common ratio ~1/3~ and first term ~l_0=1~.
   b. We deduce ~c_n=3*4^n~ and $l_n=\left(\dfrac{1}{3}\right)^n$. The ~c_n~ sides all have length ~l_n~, so:

      $$\begin{align*} p_n &= c_n\times l_n \\ &= 3\times4^n\times\left(\dfrac{1}{3}\right)^n \\ &= 3\times\left(\dfrac{4}{3}\right)^n \end{align*}$$

   c. The sequence ~(p_n)~ is geometric, with first term ~3>0~ and common ratio ~4/3>1~: it is **strictly increasing**.

3.
   a. We carry on as long as the perimeter is not greater than `S`, and we multiply the perimeter by ~4/3~ at each stage.

      ```python
      def seuil(S):
          n = 0
          p = 3
          while p <= S:
              n = n + 1
              p = p * 4 / 3
          return n
      ```

   b. `seuil(100)` returns `13`: $p_{12}\approx94.7$ and $p_{13}\approx126.3$. The perimeter exceeds ~100~ for the first time at stage ~13~. `seuil(1000)` returns `21`. We conjecture that **the perimeter becomes as large as we like** when ~n~ becomes large.

4.
   a. A triangle added at stage ~n+1~ is equilateral, with side $l_{n+1}=\left(\dfrac{1}{3}\right)^{n+1}$. So it is a reduction of the starting triangle, with scale factor $\left(\dfrac{1}{3}\right)^{n+1}$. Areas are multiplied by the square of this scale factor, that is by $\left(\dfrac{1}{9}\right)^{n+1}$: its area is $\dfrac{A}{9^{n+1}}$.
   b. One triangle is added on each side of stage ~n~, that is ~c_n=3*4^n~ triangles. So:

      $$\begin{align*} a_{n+1}-a_n &= 3\times4^n\times\dfrac{A}{9^{n+1}} \\ &= \dfrac{3A}{9}\times\dfrac{4^n}{9^n} \\ &= \dfrac{A}{3}\times\left(\dfrac{4}{9}\right)^n \end{align*}$$

   c. Let ~n>=1~. We start from ~a_0=A~ and add the areas of stages ~1~ to ~n~:

      $$a_n=A+\dfrac{A}{3}\left(1+\dfrac{4}{9}+\ldots+\left(\dfrac{4}{9}\right)^{n-1}\right)$$

      The bracket is the sum of the first ~n~ terms of a geometric sequence with common ratio ~4/9~:

      $$\begin{align*} 1+\dfrac{4}{9}+\ldots+\left(\dfrac{4}{9}\right)^{n-1} &= \dfrac{1-\left(\frac{4}{9}\right)^n}{1-\frac{4}{9}} \\ &= \dfrac{9}{5}\left(1-\left(\dfrac{4}{9}\right)^n\right) \end{align*}$$

      So:

      $$\begin{align*} a_n &= A+\dfrac{3A}{5}\left(1-\left(\dfrac{4}{9}\right)^n\right) \\ &= A\left(\dfrac{8}{5}-\dfrac{3}{5}\times\left(\dfrac{4}{9}\right)^n\right) \end{align*}$$

      For ~n=0~, the formula gives ~8/5-3/5=1~, so ~a_0=A~: it still holds.

   d. The number $\dfrac{3}{5}\times\left(\dfrac{4}{9}\right)^n$ is strictly positive: we subtract a positive number from ~8/5~, so $a_n<\dfrac{8}{5}A$.

5. The perimeter of the snowflake becomes as large as we like, whereas its area never exceeds $\dfrac{8}{5}A$, that is ~1.6~ times the area of the starting triangle. **So a figure with a bounded area can have an outline as long as we like.**
