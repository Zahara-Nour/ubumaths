We write the same equality for all the integers from ~1~ to ~n~ and add: almost all the terms on the left cancel out, and the sum we want appears on the right.

1.
   a. We expand:

      $$\begin{align*} (k+1)^3 &= (k+1)(k^2+2k+1) \\ &= k^3+2k^2+k+k^2+2k+1 \\ &= k^3+3k^2+3k+1 \end{align*}$$

      So ~(k+1)^3-k^3=3k^2+3k+1~.

   b. We obtain:

      $$\begin{align*} 2^3-1^3 &= 3\times1^2+3\times1+1 \\ 3^3-2^3 &= 3\times2^2+3\times2+1 \\ 4^3-3^3 &= 3\times3^2+3\times3+1 \end{align*}$$

      When we add, ~2^3~ and ~-2^3~ cancel out, and so do ~3^3~ and ~-3^3~. The left-hand side becomes ~4^3-1^3~.

   c. We write the equality for ~k~ from ~1~ to ~n~ and add.

      On the left, the terms cancel out step by step: ~(n+1)^3-1^3~ is left.

      On the right, we group: the ~3k^2~ terms give ~3S_n~, the ~3k~ terms give ~3T_n~ and the ~n~ numbers ~1~ give ~n~.

      So ~(n+1)^3-1=3S_n+3T_n+n~.

2.
   a. $T_n=\dfrac{n(n+1)}{2}$.
   b. We isolate ~3S_n~, then multiply by ~2~ to avoid fractions:

      $$\begin{align*} 3S_n &= (n+1)^3-1-n-\dfrac{3n(n+1)}{2} \\ 6S_n &= 2(n+1)^3-2(n+1)-3n(n+1) \end{align*}$$

      We factorise by ~n+1~:

      $$\begin{align*} 6S_n &= (n+1)\left(2(n+1)^2-2-3n\right) \\ &= (n+1)(2n^2+4n+2-2-3n) \\ &= (n+1)(2n^2+n) \\ &= n(n+1)(2n+1) \end{align*}$$

      So $S_n=\dfrac{n(n+1)(2n+1)}{6}$.

   c. ~S_3=1+4+9=14~, and the formula gives $\dfrac{3\times4\times7}{6}=\dfrac{84}{6}=14$. This agrees.

3. Layer number ~k~, counted from the top, contains ~k^2~ oranges. For ~20~ layers, we need:

   $$S_{20}=\dfrac{20\times21\times41}{6}=2870$$

   **~2870~ oranges** are needed.

4.
   a. We expand the square of ~k^2+2k+1~:

      $$\begin{align*} (k+1)^4 &= (k^2+2k+1)(k^2+2k+1) \\ &= k^4+2k^3+k^2 \\ &\ \ \ +2k^3+4k^2+2k \\ &\ \ \ +k^2+2k+1 \\ &= k^4+4k^3+6k^2+4k+1 \end{align*}$$

      So ~(k+1)^4-k^4=4k^3+6k^2+4k+1~.

   b. We add these equalities for ~k~ from ~1~ to ~n~. On the left, the terms cancel out step by step: ~(n+1)^4-1~ is left. On the right, we obtain ~4C_n+6S_n+4T_n+n~. Hence the equality.

   c. We know that ~6S_n=n(n+1)(2n+1)~ and ~4T_n=2n(n+1)~. So:

      $$\begin{align*} 4C_n &= (n+1)^4-1-n-6S_n-4T_n \\ &= (n+1)^4-(n+1) \\ &\ \ \ -n(n+1)(2n+1)-2n(n+1) \end{align*}$$

      We factorise by ~n+1~, with ~(n+1)^3=n^3+3n^2+3n+1~:

      $$\begin{align*} 4C_n &= (n+1)\left((n+1)^3-1-n(2n+1)-2n\right) \\ &= (n+1)(n^3+3n^2+3n-2n^2-n-2n) \\ &= (n+1)(n^3+n^2) \\ &= n^2(n+1)^2 \end{align*}$$

      So $C_n=\dfrac{n^2(n+1)^2}{4}=\left(\dfrac{n(n+1)}{2}\right)^2$.

5. Since $T_n=\dfrac{n(n+1)}{2}$, we have **~C_n=T_n^2~**: the sum of the first ~n~ cubes is the square of the sum of the first ~n~ positive integers. For ~n=4~: ~1+8+27+64=100~ and ~(1+2+3+4)^2=10^2=100~.
