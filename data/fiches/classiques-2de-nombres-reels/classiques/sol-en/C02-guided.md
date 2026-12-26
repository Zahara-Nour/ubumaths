The distance between $0.999\ldots$ and ~1~ is smaller than all the powers ~0.1~, ~0.01~, ~0.001~, etc.: it can only be zero.

1.
   a. ~3~ goes into ~1~ zero times, remainder ~1~. We bring down a zero: ~3~ goes into ~10~ three times, remainder ~1~. We find the same remainder, so we do the same calculation again: **the remainder is always ~1~ and the next digit is always ~3~**.
   b. We have $3\times\dfrac{1}{3}=1$ and $3\times0.333\ldots=0.999\ldots$ We conjecture that **$0.999\ldots=1$**.

2.
   a. We obtain:

      $$\begin{align*} 1-0.9 &= 0.1=10^{-1} \\ 1-0.99 &= 0.01=10^{-2} \\ 1-0.999 &= 0.001=10^{-3} \end{align*}$$

      With ~n~ digits ~9~, we are ~1~ short in the last digit written, which is in the ~n~th place after the decimal point. **The distance is ~10^{-n}~.**

   b. Since $0.999\ldots\leqslant1$, we have $d\geqslant0$. Since $0.999\ldots\geqslant0.99\ldots9$, we have $d\leqslant1-0.99\ldots9$, that is, $d\leqslant10^{-n}$ according to question 2) a). So **$0\leqslant d\leqslant10^{-n}$** for every integer $n\geqslant1$.
   c. Suppose that ~d>0~. Then the decimal form of ~d~ has at least one digit other than ~0~. Let ~k~ be the place of the first of these digits after the decimal point: we have $d\geqslant10^{-k}$. But, according to question 2) b) with ~n=k+1~, we have $d\leqslant10^{-(k+1)}$, and this number is strictly smaller than ~10^{-k}~. This is a contradiction.

      So ~d=0~, that is, **$0.999\ldots=1$**. These are two ways of writing the same number.

3.
   a. Multiplying by ~100~ moves the decimal point two places: $100x=27.27\;27\;27\ldots$, so **~100x=27+x~**. We deduce:

      $$\begin{align*} 99x &= 27 \\ x &= \dfrac{27}{99}=\dfrac{3}{11} \end{align*}$$

      The fraction **$\dfrac{3}{11}$** is in its lowest terms, because ~3~ and ~11~ are two different prime numbers.

   b. Let $u=0.777\ldots$ Then ~10u=7+u~, so ~9u=7~ and **$u=\dfrac{7}{9}$**. This fraction is in its lowest terms, because ~7~ is prime and ~9~ is not a multiple of ~7~.

      Let $v=0.123\,123\,123\ldots$ The group which repeats has three digits, so we multiply by ~1000~: ~1000v=123+v~. We deduce:

      $$\begin{align*} 999v &= 123 \\ v &= \dfrac{123}{999}=\dfrac{41}{333} \end{align*}$$

      The fraction **$\dfrac{41}{333}$** is in its lowest terms, because ~41~ is prime and ~333~ is not a multiple of ~41~ ($333=8\times41+5$).

   c. Let $w=0.999\ldots$ Then ~10w=9+w~, so ~9w=9~ and **~w=1~**.

4. We have:

   $$\begin{align*} 1000y &= 1234.34\;34\;34\ldots \\ 10y &= 12.34\;34\;34\ldots \end{align*}$$

   The digits after the decimal point are the same, so they disappear in the subtraction:

   $$\begin{align*} 1000y-10y &= 1234-12 \\ 990y &= 1222 \\ y &= \dfrac{1222}{990}=\dfrac{611}{495} \end{align*}$$

   The prime factorisations are $611=13\times47$ and $495=3^2\times5\times11$. They have no common factor, so the fraction is in its lowest terms: **$y=\dfrac{611}{495}$**.

5.
   a. At the start, the remainder is ~3~. At each step, we multiply the remainder by ~10~, then we divide by ~7~:

      | step | digit | remainder |
      | :---: | :---: | :---: |
      | $30=4\times7+2$ | $4$ | $2$ |
      | $20=2\times7+6$ | $2$ | $6$ |
      | $60=8\times7+4$ | $8$ | $4$ |
      | $40=5\times7+5$ | $5$ | $5$ |
      | $50=7\times7+1$ | $7$ | $1$ |
      | $10=1\times7+3$ | $1$ | $3$ |

      We find the remainder ~3~ again: the same calculations start again. The group ~428571~ repeats endlessly: **$\dfrac{3}{7}=0.428571\,428571\ldots$**

   b. A remainder is a natural number smaller than ~7~: **the possible remainders are ~0~, ~1~, ~2~, ~3~, ~4~, ~5~ and ~6~**.

      If we obtain the remainder ~0~, the division stops. Otherwise, we write down the remainders obtained once the decimal point is placed. There are only six possible remainders, from ~1~ to ~6~: after at most seven remainders, one of them appears for the second time. Since we always bring down zeros, we then do exactly the same calculations again and **the digits repeat**.

6. We use a proof by contradiction: suppose that this number is rational. Then, from a certain place onwards, the same group of ~L~ digits repeats endlessly.

   The runs of zeros are longer and longer. So there is one, located after this place, which contains at least ~2L~ zeros. Among these ~2L~ consecutive digits, we find a whole group of ~L~ digits: this group is made only of zeros.

   Since this group repeats endlessly, there are only zeros from then on. But we always write new digits ~1~: this is a contradiction. **The number $0.1\;01\;001\;0001\ldots$ is irrational.**
