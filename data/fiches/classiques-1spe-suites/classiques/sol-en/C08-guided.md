We follow the number of shaded triangles and their side length separately: they are two geometric sequences, from which we deduce the area and the perimeter.

1. ~t_0=1~, ~t_1=3~ and ~t_2=9~; ~c_0=1~, ~c_1=1/2~ and ~c_2=1/4~.

2. At each stage, every shaded triangle is divided into four and three of them are kept: ~t_{n+1}=3t_n~. We join the midpoints of the sides, so the new sides are half as long: ~c_{n+1}=1/2 c_n~. The sequence ~(t_n)~ is geometric with common ratio ~3~ and ~t_0=1~, and the sequence ~(c_n)~ is geometric with common ratio ~1/2~ and ~c_0=1~. So **~t_n=3^n~** and $c_n=\left(\dfrac{1}{2}\right)^n$.

3.
   a. Every shaded triangle is divided into four triangles of equal area and three of them are kept: $\dfrac{3}{4}$ of the shaded area remains. So $a_{n+1}=\dfrac{3}{4}a_n$: the sequence ~(a_n)~ is geometric with common ratio ~3/4~ and first term ~a_0=A~. Hence $a_n=A\times\left(\dfrac{3}{4}\right)^n$.
   b. ~A>0~ and ~0<3/4<1~: the sequence ~(a_n)~ is **strictly decreasing**.
   c. We look for the first integer ~n~ such that $\left(\dfrac{3}{4}\right)^n<0.01$. With a calculator, $\left(\dfrac{3}{4}\right)^{16}\approx0.01002$ and $\left(\dfrac{3}{4}\right)^{17}\approx0.0075$. Since the sequence is decreasing, the shaded area is less than $1\%$ of ~A~ for the first time at **stage ~17~**.

4.
   a. Every shaded triangle is equilateral: its perimeter is ~3c_n~. There are ~t_n~ of them, so:

      $$\begin{align*} p_n &= t_n\times3c_n \\ &= 3^n\times3\times\left(\dfrac{1}{2}\right)^n \\ &= 3\times\left(\dfrac{3}{2}\right)^n \end{align*}$$

   b. The sequence ~(p_n)~ is geometric, with first term ~3>0~ and common ratio ~3/2>1~: it is **strictly increasing**. We obtain $p_{10}\approx173$ and $p_{20}\approx9976$.

5.
   a. One triangle is removed for each shaded triangle of the previous stage: ~1~ at stage ~1~, ~3~ at stage ~2~ and ~t_{n-1}=3^{n-1}~ at stage ~n~.
   b. We add; this is the sum of the first ~n~ terms of a geometric sequence with common ratio ~3~:

      $$\begin{align*} r_n &= 1+3+\ldots+3^{n-1} \\ &= \dfrac{1-3^n}{1-3} \\ &= \dfrac{3^n-1}{2} \end{align*}$$

6. The shaded area is multiplied by ~3/4~ at each stage: it **seems to get closer and closer to ~0~**. The total perimeter is multiplied by ~3/2~: it **seems to become as large as we like**. As triangles are removed, there is hardly any surface left, but more and more outline.
