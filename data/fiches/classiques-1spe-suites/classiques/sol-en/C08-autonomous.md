We follow the number of shaded triangles and their side length: they are two geometric sequences.

1. Every shaded triangle is divided into four triangles of equal area and three of them are kept: $a_{n+1}=\dfrac{3}{4}a_n$, with ~a_0=A~. The sequence ~(a_n)~ is geometric, so:

   $$a_n=A\times\left(\dfrac{3}{4}\right)^n$$

   With a calculator, $\left(\dfrac{3}{4}\right)^{16}\approx0.01002$ and $\left(\dfrac{3}{4}\right)^{17}\approx0.0075$. The sequence ~(a_n)~ is decreasing, because ~A>0~ and ~0<3/4<1~. So the area is less than $1\%$ of ~A~ from **stage ~17~** onwards.

2. At stage ~n~, there are ~3^n~ shaded triangles, because their number is multiplied by ~3~ at each stage. Their side length is $\left(\dfrac{1}{2}\right)^n$, because it is divided by ~2~ at each stage. So:

   $$\begin{align*} p_n &= 3^n\times3\times\left(\dfrac{1}{2}\right)^n \\ &= 3\times\left(\dfrac{3}{2}\right)^n \end{align*}$$

   The sequence ~(p_n)~ is geometric, with first term ~3>0~ and common ratio ~3/2>1~: it is increasing. **The area seems to get closer and closer to ~0~, whereas the total perimeter seems to become as large as we like.**

3. At each stage, one triangle is removed for each shaded triangle of the previous stage: ~1~, then ~3~, up to ~3^{n-1}~ at stage ~n~. In all, for ~n>=1~:

   $$\begin{align*} 1+3+\ldots+3^{n-1} &= \dfrac{1-3^n}{1-3} \\ &= \dfrac{3^n-1}{2} \end{align*}$$

   $\dfrac{3^n-1}{2}$ triangles have been removed.
