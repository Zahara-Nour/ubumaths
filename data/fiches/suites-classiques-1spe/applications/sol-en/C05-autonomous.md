We add the same equality written for all the integers from ~1~ to ~n~: on the left, almost everything cancels out. Let $T_n=1+2+\ldots+n=\dfrac{n(n+1)}{2}$.

1. We expand: ~(k+1)^3=k^3+3k^2+3k+1~, so ~(k+1)^3-k^3=3k^2+3k+1~.

   We add these equalities for ~k~ from ~1~ to ~n~. On the left, the terms cancel out step by step and ~(n+1)^3-1~ is left:

   $$(n+1)^3-1=3S_n+3T_n+n$$

   We isolate ~3S_n~, multiply by ~2~, then factorise by ~n+1~:

   $$\begin{align*} 6S_n &= 2(n+1)^3-2(n+1)-3n(n+1) \\ &= (n+1)\left(2(n+1)^2-2-3n\right) \\ &= (n+1)(2n^2+n) \\ &= n(n+1)(2n+1) \end{align*}$$

   So $S_n=\dfrac{n(n+1)(2n+1)}{6}$.

2. Layer number ~k~, counted from the top, contains ~k^2~ oranges. For ~20~ layers:

   $$S_{20}=\dfrac{20\times21\times41}{6}=2870$$

   **~2870~ oranges** are needed.

3. We expand:

   $$\begin{align*} (k+1)^4 &= (k^2+2k+1)^2 \\ &= k^4+4k^3+6k^2+4k+1 \end{align*}$$

   So ~(k+1)^4-k^4=4k^3+6k^2+4k+1~.

   We add for ~k~ from ~1~ to ~n~. On the left, ~(n+1)^4-1~ is left:

   $$(n+1)^4-1=4C_n+6S_n+4T_n+n$$

   With ~6S_n=n(n+1)(2n+1)~ and ~4T_n=2n(n+1)~, we isolate ~4C_n~ and factorise by ~n+1~:

   $$\begin{align*} 4C_n &= (n+1)\left((n+1)^3-1-n(2n+1)-2n\right) \\ &= (n+1)(n^3+3n^2+3n-2n^2-n-2n) \\ &= (n+1)(n^3+n^2) \\ &= n^2(n+1)^2 \end{align*}$$

   So:

   $$C_n=\left(\dfrac{n(n+1)}{2}\right)^2=T_n^2$$

   **The sum of the first ~n~ cubes is indeed the square of the sum of the first ~n~ positive integers.**
