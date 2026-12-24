We count the handshakes in two ways: by adding the people one at a time, then directly. The formula obtained is then used to count the diagonals of a polygon.

1.
   a. One person alone shakes no hands: ~p_1=0~. With two people, ~p_2=1~. With three people, ~p_3=3~. With four people ~A~, ~B~, ~C~ and ~D~, we join: ~A~ to ~B~, ~C~ and ~D~; ~B~ to ~C~ and ~D~; ~C~ to ~D~. So ~p_4=3+2+1=6~.
   b. The person who arrives shakes hands with the ~n~ people already there: this adds ~n~ handshakes to the ~p_n~ already exchanged. So ~p_{n+1}=p_n+n~.

2.
   a. We write the relation step by step, for ~n>=2~:

      $$\begin{align*} p_2 &= p_1+1 \\ p_3 &= p_2+2 \\ &\ \,\vdots \\ p_n &= p_{n-1}+(n-1) \end{align*}$$

      We add the left-hand sides and the right-hand sides. The terms ~p_2~, ~p_3~, up to ~p_{n-1}~ appear on both sides and cancel out. We are left with:

      $$p_n=p_1+1+2+\ldots+(n-1)$$

      Now ~p_1=0~ and the sum of the first ~n-1~ positive integers is $\dfrac{(n-1)n}{2}$. So $p_n=\dfrac{n(n-1)}{2}$. For ~n=1~, the formula gives ~0~: it still holds.

   b. Each of the ~n~ people shakes ~n-1~ hands: we count ~n(n-1)~ hands shaken. But each handshake is then counted twice, once by each of the two people. So ~2p_n=n(n-1)~, and we find again $p_n=\dfrac{n(n-1)}{2}$.

3.
   a. $p_{30}=\dfrac{30\times29}{2}=435$: **~435~ handshakes**.
   b. We solve ~p_n=190~, that is ~n(n-1)=380~, or ~n^2-n-380=0~. The discriminant is:

      $$\Delta=(-1)^2-4\times1\times(-380)=1521=39^2$$

      The solutions are $\dfrac{1-39}{2}=-19$ and $\dfrac{1+39}{2}=20$. Since ~n~ is positive, there were **~20~ people**.

4.
   a. Each segment that joins two of the ~n~ vertices corresponds to a handshake between two people: there are $\dfrac{n(n-1)}{2}$ segments. Among them, ~n~ are the sides of the polygon; the others are the diagonals. Their number is:

      $$\begin{align*} \dfrac{n(n-1)}{2}-n &= \dfrac{n(n-1)-2n}{2} \\ &= \dfrac{n(n-1-2)}{2} \\ &= \dfrac{n(n-3)}{2} \end{align*}$$

   b. We solve ~n(n-3)=70~, that is ~n^2-3n-70=0~. The discriminant is:

      $$\Delta=(-3)^2-4\times1\times(-70)=289=17^2$$

      The solutions are $\dfrac{3-17}{2}=-7$ and $\dfrac{3+17}{2}=10$. Since ~n~ is positive, the polygon has **~10~ sides**.

5. There are ~2n~ people. If each of them shook hands with all the others, there would be $p_{2n}=\dfrac{2n(2n-1)}{2}=n(2n-1)$ handshakes. We must take away ~n~, one per couple:

   $$\begin{align*} n(2n-1)-n &= n(2n-1-1) \\ &= n(2n-2) \\ &= 2n(n-1) \end{align*}$$

   So **~2n(n-1)~ handshakes** are indeed exchanged. For example, with ~2~ couples, there are ~4~.
