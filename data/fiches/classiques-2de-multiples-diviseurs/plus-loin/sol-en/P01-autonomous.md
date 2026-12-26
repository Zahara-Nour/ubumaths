Everything relies on one idea: when we replace ~a~ by the remainder of its division by ~b~, we get smaller numbers **without changing the common divisors**.

1. We prove that each common divisor of one pair is also a common divisor of the other.

   **From ~b~ and ~r~ to ~a~ and ~b~.** Let ~d~ be a common divisor of ~b~ and ~r~. There are integers ~k~ and ~p~ such that $b=d\times k$ and $r=d\times p$. Then:

   $$\begin{align*} a &= bq+r \\ &= d\times k\times q+d\times p \\ &= d(kq+p) \end{align*}$$

   So ~d~ divides ~a~. It also divides ~b~: it is a common divisor of ~a~ and ~b~.

   **From ~a~ and ~b~ to ~b~ and ~r~.** Let ~d~ be a common divisor of ~a~ and ~b~. There are integers ~k~ and ~p~ such that $a=d\times k$ and $b=d\times p$. Then:

   $$\begin{align*} r &= a-bq \\ &= d\times k-d\times p\times q \\ &= d(k-pq) \end{align*}$$

   So ~d~ divides ~r~. It also divides ~b~: it is a common divisor of ~b~ and ~r~.

   The two lists of common divisors are the same, so their greatest number is the same too: **the HCF of ~a~ and ~b~ is equal to the HCF of ~b~ and ~r~**.

2. We carry out the divisions one after the other:

   $$\begin{align*} 1071 &= 2\times462+147 \\ 462 &= 3\times147+21 \\ 147 &= 7\times21+0 \end{align*}$$

   The last non-zero remainder is ~21~: **the HCF of ~1071~ and ~462~ is ~21~**.

   **The algorithm always stops.** A remainder is strictly less than the divisor, and the next divisor is precisely this remainder. So the remainders are natural numbers that strictly decrease. They cannot decrease for ever: we end up finding ~0~.

   **The result is the HCF.** By question 1), the HCF does not change from one step to the next. At the end, we have the last divisor and ~0~, whose HCF is this last divisor. It is the last non-zero remainder, or ~b~ if the first remainder is already zero.

3. We have $462=21\times22$ and $1071=21\times51$, so:

   $$\dfrac{462}{1071}=\dfrac{21\times22}{21\times51}=\dfrac{22}{51}$$

   **General case.** Let ~g~ be the HCF of ~a~ and ~b~. There are integers ~m~ and ~n~ such that ~a=gm~ and ~b=gn~. After dividing by ~g~, the fraction $\dfrac{a}{b}$ becomes $\dfrac{m}{n}$.

   Let ~d~ be a common divisor of ~m~ and ~n~. There are integers ~k~ and ~p~ such that $m=d\times k$ and $n=d\times p$. Then ~a=g*d*k~ and ~b=g*d*p~: the number $g\times d$ is a common divisor of ~a~ and ~b~. But the greatest one is ~g~, so $g\times d\leqslant g$. Since ~g>0~, we get $d\leqslant1$, so ~d=1~.

   The only common divisor of ~m~ and ~n~ is ~1~: **the fraction obtained is in its simplest form**.

4. **With ~5~ L and ~3~ L.** The idea is that $2\times3-5=1$. We fill the ~3~ L bucket and pour it into the ~5~ L bucket. We fill the ~3~ L bucket again and pour it into the ~5~ L bucket until the latter is full. Only ~2~ L were missing: **~3-2=1~ L is left in the ~3~ L bucket**.

   **With ~9~ L and ~6~ L, it is impossible.** Let us show that each bucket always contains a multiple of ~3~, in litres.

   At the start, the buckets are empty: ~0~ is a multiple of ~3~. Filling a bucket gives ~9~ or ~6~, which are multiples of ~3~. Emptying a bucket gives ~0~.

   When we pour one bucket into the other, the total amount does not change: it is the sum of two multiples of ~3~, so it is a multiple of ~3~. At the end, one of the buckets is empty or full: it contains ~0~, ~6~ or ~9~ litres. The other one contains the difference between the total and this amount, which is also a multiple of ~3~.

   But ~4~ is not a multiple of ~3~: **we will never get ~4~ L**. What stops us is the HCF of ~9~ and ~6~, which is ~3~.
