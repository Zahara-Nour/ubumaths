Pythagoras' theorem gives the relation between the sides of two consecutive squares: the sequence of side lengths is geometric, so is the sequence of areas, and the sum of the perimeters can be worked out.

1.
   a. In each corner of the square of side ~10~ cm, there is a right-angled triangle whose two shorter sides measure ~5~ cm and whose hypotenuse is a side of the second square. By Pythagoras' theorem, ~c_1^2=5^2+5^2=50~. Since ~c_1>0~, ~c_1=sqrt(50)=5sqrt(2)~.
   b. In the same way, the two shorter sides measure $\dfrac{c_n}{2}$ in square number ~n~:

      $$\begin{align*} c_{n+1}^2 &= \left(\dfrac{c_n}{2}\right)^2+\left(\dfrac{c_n}{2}\right)^2 \\ &= \dfrac{c_n^2}{4}+\dfrac{c_n^2}{4} \\ &= \dfrac{c_n^2}{2} \end{align*}$$

      Lengths are positive, so $c_{n+1}=\dfrac{c_n}{\sqrt{2}}$.

   c. The sequence ~(c_n)~ is **geometric with common ratio $\dfrac{1}{\sqrt{2}}$** and first term ~c_0=10~: $c_n=10\times\left(\dfrac{1}{\sqrt{2}}\right)^n$.

2.
   a. The area of a square is the square of its side length. From the calculation of question 1) b), $a_{n+1}=c_{n+1}^2=\dfrac{c_n^2}{2}=\dfrac{a_n}{2}$. The sequence ~(a_n)~ is geometric with common ratio ~1/2~ and ~a_0=10^2=100~, so $a_n=100\times\left(\dfrac{1}{2}\right)^n=\dfrac{100}{2^n}$.
   b. $\dfrac{100}{2^n}<0.1$ is equivalent to ~2^n>1000~. Now ~2^9=512~ and ~2^{10}=1024~. The first square whose area is less than ~0.1~ $\text{cm}^2$ is **square number ~10~**. Since the numbering starts from ~0~, **~11~ squares** have then been drawn.

3.
   a. The perimeter of square number ~n~ is ~4c_n=40q^n~. The first ~n~ squares are numbered from ~0~ to ~n-1~, so:

      $$\begin{align*} L_n &= 40+40q+\ldots+40q^{n-1} \\ &= 40(1+q+\ldots+q^{n-1}) \\ &= 40\times\dfrac{1-q^n}{1-q} \end{align*}$$

   b. We multiply the numerator and the denominator by ~sqrt(2)~, then by ~sqrt(2)+1~:

      $$\begin{align*} \dfrac{1}{1-\frac{1}{\sqrt{2}}} &= \dfrac{\sqrt{2}}{\sqrt{2}-1} \\ &= \dfrac{\sqrt{2}(\sqrt{2}+1)}{(\sqrt{2}-1)(\sqrt{2}+1)} \\ &= \dfrac{2+\sqrt{2}}{2-1} \\ &= 2+\sqrt{2} \end{align*}$$

   c. From questions a) and b), ~L_n=40(2+sqrt(2))(1-q^n)~. Since ~q>0~, we have ~q^n>0~, so ~1-q^n<1~. Multiplying by the positive number ~40(2+sqrt(2))~, we obtain ~L_n<40(2+sqrt(2))~.

4. $40(2+\sqrt{2})\approx136.6$. So the sum of the perimeters always remains less than ~137~ cm, that is ~1.37~ m: **the ~1.40~ m string is long enough**, however many squares are drawn.
