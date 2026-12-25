Everything relies on one idea: when we replace ~a~ by the remainder of its division by ~b~, we get smaller numbers **without changing the common divisors**.

1.
   a. The divisors of ~84~ are ~1~, ~2~, ~3~, ~4~, ~6~, ~7~, ~12~, ~14~, ~21~, ~28~, ~42~ and ~84~. Those of ~60~ are ~1~, ~2~, ~3~, ~4~, ~5~, ~6~, ~10~, ~12~, ~15~, ~20~, ~30~ and ~60~.

   b. Without cutting, a whole number of tiles fits exactly along the length ~84~, and a whole number of tiles fits exactly along the width ~60~. So the side of the tile divides both ~84~ and ~60~.

      The common divisors are ~1~, ~2~, ~3~, ~4~, ~6~ and ~12~. The greatest is ~12~: **the largest possible tiles have a side of ~12~ cm**.

      Since $84=7\times12$ and $60=5\times12$, we need $7\times5=35$ tiles.

2.
   a. The side of the large square is the width of the rectangle: **~60~ cm**. A rectangle measuring ~84-60=24~ cm by ~60~ cm is left.

      So the medium squares have a side of **~24~ cm**. Two of them fit, and a rectangle measuring ~24~ cm by $60-2\times24=12$ cm is left.

      The small squares have a side of **~12~ cm**. Exactly two of them fit, because $24=2\times12$.

   b. The three divisions are:

      $$\begin{align*} 84 &= 1\times60+24 \\ 60 &= 2\times24+12 \\ 24 &= 2\times12+0 \end{align*}$$

      The quotients ~1~, ~2~ and ~2~ are **the numbers of squares of each size**: one large, two medium, two small. The HCF, ~12~, is **the side of the smallest squares**.

3.
   a. The divisors of ~24~ are ~1~, ~2~, ~3~, ~4~, ~6~, ~8~, ~12~ and ~24~. So the common divisors of ~60~ and ~24~ are ~1~, ~2~, ~3~, ~4~, ~6~ and ~12~. These are indeed the common divisors of ~84~ and ~60~ found in question 1) b).

   b. The number ~d~ divides ~b~ and ~r~: there are integers ~k~ and ~p~ such that $b=d\times k$ and $r=d\times p$. Then:

      $$\begin{align*} a &= bq+r \\ &= d\times k\times q+d\times p \\ &= d(kq+p) \end{align*}$$

      Since ~kq+p~ is an integer, **~d~ divides ~a~**.

   c. The number ~d~ divides ~a~ and ~b~: there are integers ~k~ and ~p~ such that $a=d\times k$ and $b=d\times p$. Then:

      $$\begin{align*} r &= a-bq \\ &= d\times k-d\times p\times q \\ &= d(k-pq) \end{align*}$$

      Since ~k-pq~ is an integer, **~d~ divides ~r~**.

   d. By question 3) b), every common divisor of ~b~ and ~r~ is a common divisor of ~a~ and ~b~. By question 3) c), every common divisor of ~a~ and ~b~ is a common divisor of ~b~ and ~r~. So the two lists of common divisors are the same, and so is their greatest number: **the HCF of ~a~ and ~b~ is equal to the HCF of ~b~ and ~r~**.

4.
   a. We carry out the divisions one after the other:

      $$\begin{align*} 1071 &= 2\times462+147 \\ 462 &= 3\times147+21 \\ 147 &= 7\times21+0 \end{align*}$$

      The last non-zero remainder is ~21~: **the HCF of ~1071~ and ~462~ is ~21~**.

   b. In a division, the remainder is strictly less than the divisor. At the next step, we divide by this remainder, so the new remainder is strictly less than the previous one. The remainders are natural numbers that strictly decrease. They cannot decrease for ever: **we end up reaching ~0~**.

   c. We carry on as long as ~b~ is not zero. Each time, ~a~ takes the value of ~b~, and ~b~ takes the value of the remainder:

      ```python
      def pgcd(a, b):
          while b != 0:
              r = a % b
              a = b
              b = r
          return a
      ```

      At the end, ~b=0~ and the HCF of ~a~ and ~0~ is ~a~, so ~a~ is indeed the number to return. `pgcd(87654321, 12345678)` returns **~9~**.

   d. We get:

      $$\begin{align*} 34 &= 1\times21+13 \\ 21 &= 1\times13+8 \\ 13 &= 1\times8+5 \\ 8 &= 1\times5+3 \\ 5 &= 1\times3+2 \\ 3 &= 1\times2+1 \\ 2 &= 2\times1+0 \end{align*}$$

      **~7~ divisions** are needed, and the HCF is ~1~. All the quotients are ~1~, except the last one: the remainders decrease as slowly as possible. Seven divisions at most for all numbers up to ~34~: the algorithm is very fast.

5.
   a. We have $462=21\times22$ and $1071=21\times51$, so:

      $$\dfrac{462}{1071}=\dfrac{21\times22}{21\times51}=\dfrac{22}{51}$$

   b. The number ~d~ divides ~m~ and ~n~: there are integers ~k~ and ~p~ such that $m=d\times k$ and $n=d\times p$. Then ~a=gm=g*d*k~ and ~b=gn=g*d*p~: **$g\times d$ is a common divisor of ~a~ and ~b~**.

   c. The greatest common divisor of ~a~ and ~b~ is ~g~, so $g\times d\leqslant g$. Since ~g>0~, we deduce $d\leqslant1$, so **~d=1~**.

      The only common divisor of ~m~ and ~n~ is ~1~: **the fraction $\dfrac{m}{n}$ is in its simplest form**. So dividing by the HCF simplifies a fraction completely, in one go. For instance, $\dfrac{22}{51}$ is in its simplest form.

6.
   a. The first remainder is $147=1071-2\times462$ and the second one is $21=462-3\times147$. We replace ~147~ by its first expression:

      $$\begin{align*} 21 &= 462-3\times(1071-2\times462) \\ &= 462-3\times1071+6\times462 \\ &= 7\times462-3\times1071 \end{align*}$$

      Check: $7\times462=3234$, $3\times1071=3213$ and ~3234-3213=21~.

   b. We have $2\times3-5=1$: we pour in the ~3~ L bucket twice, and take away ~5~ L once.

      We fill the ~3~ L bucket and pour it into the ~5~ L bucket. We fill the ~3~ L bucket again and pour it into the ~5~ L bucket until the latter is full. Only ~2~ L were missing: **~3-2=1~ L is left in the ~3~ L bucket**.

   c. **No, it is impossible.** Let us show that each bucket always contains a multiple of ~3~, in litres.

      At the start, the buckets are empty: ~0~ is a multiple of ~3~. Let us check that every move keeps this property. Filling a bucket gives ~9~ or ~6~, which are multiples of ~3~. Emptying a bucket gives ~0~.

      When we pour one bucket into the other, the total amount does not change: it is the sum of two multiples of ~3~, so it is a multiple of ~3~. At the end, one of the buckets is empty or full: it contains ~0~, ~6~ or ~9~ litres, a multiple of ~3~. The other one contains the difference between the total and this amount: this is also a multiple of ~3~.

      But ~4~ is not a multiple of ~3~: we will never get ~4~ L. What stops us is the HCF of ~9~ and ~6~, which is ~3~.
