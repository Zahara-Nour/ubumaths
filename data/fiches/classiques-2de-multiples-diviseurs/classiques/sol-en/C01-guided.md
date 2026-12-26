The idea is to write each power of ~10~ as a multiple of ~9~, plus ~1~. Everything that is a multiple of ~9~ is set aside, and the sum of the digits is left.

1.
   a. We expand, then we group the multiples of ~9~:

      $$\begin{align*} 4518 &= 4\times999+5\times99+1\times9 \\ &\ \ \ +4+5+1+8 \\ &= 9\times(4\times111+5\times11+1)+18 \\ &= 9\times500+18 \end{align*}$$

      The two missing numbers are **~500~ and ~18~**.

   b. ~9*500~ is a multiple of ~9~, and so is ~18=9*2~. The sum of two multiples of ~9~ is a multiple of ~9~, so **~4518~ is a multiple of ~9~**. More precisely, ~4518=9*502~.

2.
   a. We replace ~1000~ by ~999+1~, ~100~ by ~99+1~ and ~10~ by ~9+1~:

      $$\begin{align*} N &= 1000a+100b+10c+d \\ &= 999a+99b+9c+a+b+c+d \\ &= 9(111a+11b+c)+S \end{align*}$$

   b. Suppose that ~S~ is a multiple of ~9~: there is an integer ~k~ such that ~S=9k~. Then:

      $$\begin{align*} N &= 9(111a+11b+c)+9k \\ &= 9(111a+11b+c+k) \end{align*}$$

      Since ~111a+11b+c+k~ is an integer, ~N~ is a multiple of ~9~.

   c. Suppose that ~N~ is a multiple of ~9~: there is an integer ~k~ such that ~N=9k~. Then:

      $$\begin{align*} S &= N-9(111a+11b+c) \\ &= 9k-9(111a+11b+c) \\ &= 9(k-111a-11b-c) \end{align*}$$

      So ~S~ is a multiple of ~9~. Both directions have been proved: **~N~ is a multiple of ~9~ if and only if ~S~ is a multiple of ~9~.**

      For ~3~, we write ~9(111a+11b+c)=3*3(111a+11b+c)~: this is also a multiple of ~3~. So the same reasoning gives: **~N~ is a multiple of ~3~ if and only if ~S~ is a multiple of ~3~.**

   d. Let ~r~ be the remainder when ~S~ is divided by ~9~: there is an integer ~k~ such that ~S=9k+r~, with ~0<=r<9~. Then:

      $$\begin{align*} N &= 9(111a+11b+c)+9k+r \\ &= 9(111a+11b+c+k)+r \end{align*}$$

      Since ~0<=r<9~, the number ~r~ is also the remainder when ~N~ is divided by ~9~. **The two remainders are equal.**

      For ~7352~, the sum of the digits is ~7+3+5+2=17~, and ~17=9*1+8~. **The remainder of ~7352~ is ~8~.**

   e. One counterexample is enough. The sum of the digits of ~16~ is ~1+6=7~, which is a multiple of ~7~. However, ~16~ is not a multiple of ~7~, since ~16=7*2+2~. **The claim is false.**

3.
   a. ~99=11*9~ and ~1001=11*91~: they are indeed multiples of ~11~.
   b. We replace ~1000~, ~100~ and ~10~:

      $$\begin{align*} N &= (1001-1)a+(99+1)b+(11-1)c+d \\ &= 1001a+99b+11c-a+b-c+d \\ &= 11(91a+9b+c)+T \end{align*}$$

   c. If ~T~ is a multiple of ~11~, then ~N~ is the sum of two multiples of ~11~: it is a multiple of ~11~.

      Conversely, if ~N~ is a multiple of ~11~, then ~T=N-11(91a+9b+c)~ is the difference of two multiples of ~11~: it is a multiple of ~11~.

      So **~N~ is a multiple of ~11~ if and only if ~T~ is a multiple of ~11~.**

   d. For ~9174~, we find ~T=-9+1-7+4=-11~. Now ~-11=11*(-1)~ is a multiple of ~11~, so **~9174~ is a multiple of ~11~**. Indeed, ~9174=11*834~.

      For $\overline{abba}$, we find ~T=-a+b-b+a=0~, which is a multiple of ~11~. **A number of the form $\overline{abba}$ is always a multiple of ~11~.** For example, ~3773=11*343~.

4.
   a. The sum of the digits is ~5+x+y+2=x+y+7~. Since ~x~ and ~y~ are between ~0~ and ~9~, this sum is between ~7~ and ~25~. It is a multiple of ~9~, so it is ~9~ or ~18~. Hence **~x+y=2~ or ~x+y=11~**.
   b. Here ~T=-5+x-y+2=x-y-3~. Since ~x-y~ is between ~-9~ and ~9~, the number ~T~ is between ~-12~ and ~6~. The only possible multiples of ~11~ are ~0~ and ~-11~. If ~x-y-3=0~, then ~x-y=3~. If ~x-y-3=-11~, then ~x-y=-8~. So **~x-y=3~ or ~x-y=-8~**.
   c. We write ~x~ in terms of ~y~, then we substitute into the sum.

      - Case ~x=y+3~ and ~x+y=2~: ~2y+3=2~, so ~2y=-1~. Impossible, since ~y~ is an integer.
      - Case ~x=y+3~ and ~x+y=11~: ~2y+3=11~, so ~y=4~ and ~x=7~.
      - Case ~x=y-8~ and ~x+y=2~: ~2y-8=2~, so ~y=5~ and ~x=-3~. Impossible, since a digit is not negative.
      - Case ~x=y-8~ and ~x+y=11~: ~2y-8=11~, so ~2y=19~. Impossible, since ~y~ is an integer.

      Only one case works: **the number is ~5742~**. We check: ~5742=9*638~ and ~5742=11*522~.

5.
   a. ~7352-2357=4995~, and ~4+9+9+5=27~.
   b. The two numbers are written with the same digits, so they have the same digit sum ~S~. By question 2), each of them is the sum of a multiple of ~9~ and ~S~. So there are two integers ~k~ and ~m~ such that the two numbers are ~9k+S~ and ~9m+S~. Their difference is:

      $$(9k+S)-(9m+S)=9(k-m)$$

      **So the difference is always a multiple of ~9~.**

   c. The difference is a multiple of ~9~, so the sum of all its digits is too. The magician looks for the non-zero digit that must be added to the announced number to get a multiple of ~9~. With ~13~, the next multiple of ~9~ is ~18~, and ~18-13=5~: **the hidden digit is ~5~**. The one after that, ~27~, would mean adding ~14~, which is not a digit.
   d. If the announced sum is a multiple of ~9~, the hidden digit could be ~0~ or ~9~: adding either of them gives a multiple of ~9~ again. The magician could not choose. Since ~0~ is not allowed, the magician knows that it is ~9~.

6.
   a. ~4518=10*451+8~, so `4518 % 10` is `8` (the units digit) and `4518 // 10` is `451` (the number without its last digit).
   b. Each time round the loop, we add the units digit, then we remove it from the number.

      ```python
      def somme(n):
          s = 0
          while n > 0:
              s = s + n % 10
              n = n // 10
          return s
      ```

   c. By the divisibility test, `n` is a multiple of `9` when the sum of its digits is. The condition is **`somme(n) % 9 == 0`**: the remainder in the division by ~9~ must be zero.
