We write that the debt is zero after the last instalment. There is no formula for the solution of this equation: we prove that it has only one solution, then we approximate it by bisection.

1.
   a. Just after instalment number ~n~, the debt is $D_n$. During the next month, it increases by $tD_n$: it becomes $D_n+tD_n=(1+t)D_n=qD_n$. Then €~110~ is paid. **So $D_{n+1}=qD_n-110$.**
   b. We apply this relation three times, starting from $D_0=1200$:

      $$\begin{align*} D_1 &= 1200q-110 \\ D_2 &= q(1200q-110)-110 \\ &= 1200q^2-110q-110 \\ D_3 &= q(1200q^2-110q-110)-110 \\ &= 1200q^3-110q^2-110q-110 \end{align*}$$

   c. The equality $D_{12}=0$ can be written:

      $$1200q^{12}=110(q^{11}+q^{10}+\ldots+q+1)$$

      Since $q\neq0$, dividing by $q^{12}$ gives an equivalent equality. Now $\dfrac{q^{11}}{q^{12}}=\dfrac{1}{q}=v$, $\dfrac{q^{10}}{q^{12}}=v^2$, and so on until $\dfrac{1}{q^{12}}=v^{12}$. So:

      $$1200=110(v+v^2+\ldots+v^{12})$$

      We divide by ~110~: **$D_{12}=0$ is equivalent to $S(v)=\dfrac{1200}{110}=\dfrac{120}{11}$**.

   d. Each month, the sum is multiplied by ~q~. After ~n~ months, it is worth $v^nq^n=\left(\dfrac{1}{q}\right)^nq^n=1$: **it is worth €~1~**.

      So receiving €~1~ in ~n~ months is equivalent to receiving $v^n$ euros today. The equality $1200=110(v+v^2+\ldots+v^{12})$ says that the twelve instalments, brought back to their value today, are worth exactly the €~1200~ lent.

2.
   a. The function ~S~ is a polynomial, so it is differentiable on $[0\,;1]$, and:

      $$S'(v)=1+2v+3v^2+\ldots+12v^{11}$$

      For every ~v~ in $[0\,;1]$, all the terms are positive or zero and the first one is ~1~, so $S'(v)>0$. **The function ~S~ is strictly increasing on $[0\,;1]$.**

   b. The function ~S~ is differentiable, so it is continuous on $[0\,;1]$. It is strictly increasing on this interval. Moreover, ~S(0)=0~ and ~S(1)=12~, and $\dfrac{120}{11}\approx10.91$ lies between ~0~ and ~12~. By the intermediate value theorem, in the strictly monotonic case, the equation has a unique solution $\alpha$ in $[0\,;1]$. Since ~S(0)~ and ~S(1)~ are different from $\dfrac{120}{11}$, **this solution is in $]0\,;1[$**.
   c. We have $q=\dfrac{1}{v}$ and ~t=q-1~, so **$t=\dfrac{1}{v}-1$**. When ~v~ decreases in $]0\,;1]$, its reciprocal increases: **the rate ~t~ increases**.

      So the solution $\alpha$ corresponds to only one monthly rate. It is strictly positive, because $\alpha<1$.

3.
   a. The calculator gives $S(0.9)\approx6.458$. So $S(0.9)<S(\alpha)<S(1)$. Since ~S~ is strictly increasing, **$0.9<\alpha<1$**.
   b. The variable `c` is the midpoint of the interval. If $S(c)<\dfrac{120}{11}$, then $c<\alpha$: the solution is in the right half, and `c` replaces `a`. Otherwise, it is in the left half, and `c` replaces `b`.

      ```python
      def S(v):
          somme = 0
          for k in range(1, 13):
              somme = somme + v**k
          return somme

      a = 0.9
      b = 1
      i = 0
      while b - a > 10**(-6):
          c = (a + b) / 2
          if S(c) < 120/11:
              a = c
          else:
              b = c
          i = i + 1
      print(i, a, b)
      ```

   c. The variable `i` counts the steps. The initial width is ~0.1~, and it is divided by ~2~ at each step. The loop stops as soon as the width is less than or equal to $10^{-6}$. Now:

      $$\begin{align*} \dfrac{0.1}{2^{16}} &\approx 1.5\times10^{-6} \\ \dfrac{0.1}{2^{17}} &\approx 7.6\times10^{-7} \end{align*}$$

      After ~16~ steps, the width is still too large; after ~17~ steps, it is small enough. **The program displays `i` equal to ~17~.**

   d. The program gives $a\approx0.98524399$ and $b\approx0.98524475$. So $0.98524<\alpha<0.98525$. Now $t=\dfrac{1}{\alpha}-1$, and ~t~ increases when ~v~ decreases:

      $$\dfrac{1}{0.98525}-1<t<\dfrac{1}{0.98524}-1$$

      So ~0.01497<t<0.01499~. **The monthly rate is about ~1.50~%.**

4.
   a. A debt on which nothing is paid is multiplied by ~q~ each month, so it is multiplied by $q^{12}$ in ~12~ months. Its rate of increase is **$T=q^{12}-1$**.
   b. We keep the precision of the program. Since $T=\dfrac{1}{v^{12}}-1$, the values displayed for `a` and `b` both give $T\approx0.1953$. **The annual rate is about ~19.5~%**: this is almost twice the ~10~% given by the seller.
   c. During the month which follows instalment number ~n~, the interest is $tD_n$. The total interest over the ~12~ months is:

      $$\begin{align*} &tD_0+tD_1+\ldots+tD_{11} \\ &=t(D_0+D_1+\ldots+D_{11}) \end{align*}$$

      This total is ~1320-1200=120~ euros. We divide by ~t~: **$D_0+D_1+\ldots+D_{11}=\dfrac{120}{t}$**.

   d. The average debt over the ~12~ months is:

      $$\dfrac{D_0+D_1+\ldots+D_{11}}{12}=\dfrac{120}{12t}=\dfrac{10}{t}$$

      With $t\approx0.014977$, **the average debt is about €~668~**.

      The seller compares the €~120~ of interest with €~1200~, as if €~1200~ were owed during the whole year. **But part of the debt is paid back each month: it decreases, and on average it is only €~668~.** Paying €~120~ for an average debt of €~668~ is much more than ~10~%.

5.
   a. The purchase costs €~400~ and €~108~ is paid straight away: ~400-108=292~ euros is left. **So the initial debt is €~292~.**

      Then €~100~ is paid three times. As in question 1), the debt after the last payment is zero when:

      $$292q^3-100(q^2+q+1)=0$$

      We divide by $q^3$, which is not zero: ~292=100(v+v^2+v^3)~. So **~v+v^2+v^3=2.92~**.

   b. For every ~v~ in $[0\,;1]$, let ~f(v)=v+v^2+v^3~. The function ~f~ is a polynomial, so it is differentiable, and $f'(v)=1+2v+3v^2>0$ on $[0\,;1]$. So it is continuous and strictly increasing on $[0\,;1]$. Moreover, ~f(0)=0~ and ~f(1)=3~, and ~2.92~ lies strictly between ~0~ and ~3~. By the intermediate value theorem, in the strictly monotonic case, **the equation ~f(v)=2.92~ has a unique solution in $]0\,;1[$**.
   c. We search step by step, with smaller and smaller steps:

      - $f(0.98)\approx2.8816$ and $f(0.99)\approx2.9404$;
      - $f(0.986)\approx2.9168$ and $f(0.987)\approx2.9227$;
      - $f(0.9865)\approx2.91973$ and $f(0.9866)\approx2.92032$.

      **The solution lies between ~0.9865~ and ~0.9866~.**

   d. We have $t=\dfrac{1}{v}-1$, and ~t~ increases when ~v~ decreases. So:

      $$\dfrac{1}{0.9866}-1<t<\dfrac{1}{0.9865}-1$$

      We calculate $\dfrac{1}{0.9866}-1\approx0.01358$ and $\dfrac{1}{0.9865}-1\approx0.01368$. **The monthly rate is between ~1.35~% and ~1.37~%.**

      Similarly, $T=q^{12}-1=\dfrac{1}{v^{12}}-1$. We calculate $\dfrac{1}{0.9866^{12}}-1\approx0.1757$ and $\dfrac{1}{0.9865^{12}}-1\approx0.1772$. **The annual rate is between ~17.5~% and ~17.8~%.**

      The fee is indeed ~2~% of the price, but it is paid for a debt of €~292~, paid back in only three months. **The argument is misleading: this loan is almost as expensive as the one for the computer.**
