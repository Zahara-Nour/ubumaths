The idea is to write each power of ~10~ as a multiple of ~9~ (or of ~11~), plus or minus ~1~, then to set aside everything that is a multiple.

1. Let ~N~ be the number $\overline{abcd}$ and let ~S=a+b+c+d~ be the sum of its digits. Since ~1000=999+1~, ~100=99+1~ and ~10=9+1~:

   $$\begin{align*} N &= 1000a+100b+10c+d \\ &= 999a+99b+9c+a+b+c+d \\ &= 9(111a+11b+c)+S \end{align*}$$

   Let ~A=111a+11b+c~. It is an integer, and ~N=9A+S~.

   **First direction.** If ~S~ is a multiple of ~9~, there is an integer ~k~ such that ~S=9k~. Then ~N=9A+9k=9(A+k)~: ~N~ is a multiple of ~9~.

   **Second direction.** If ~N~ is a multiple of ~9~, there is an integer ~k~ such that ~N=9k~. Then ~S=9k-9A=9(k-A)~: ~S~ is a multiple of ~9~.

   So **~N~ is a multiple of ~9~ if and only if ~S~ is a multiple of ~9~**.

2.
   a. This time, we write ~1000=1001-1~, ~100=99+1~ and ~10=11-1~, with ~1001=11*91~ and ~99=11*9~:

      $$\begin{align*} N &= (1001-1)a+(99+1)b+(11-1)c+d \\ &= 1001a+99b+11c-a+b-c+d \\ &= 11(91a+9b+c)+T \end{align*}$$

      If ~T~ is a multiple of ~11~, then ~N~ is the sum of two multiples of ~11~, so it is a multiple of ~11~.

      If ~N~ is a multiple of ~11~, then ~T=N-11(91a+9b+c)~ is the difference of two multiples of ~11~, so it is a multiple of ~11~.

      So **~N~ is a multiple of ~11~ if and only if ~T~ is a multiple of ~11~**.

   b. For ~9174~, we find ~T=-9+1-7+4=-11~. Now ~-11=11*(-1)~, so **~9174~ is a multiple of ~11~**. Indeed, ~9174=11*834~.

3. **Test for ~9~.** The sum of the digits is ~x+y+7~, which is between ~7~ and ~25~. It is ~9~ or ~18~, so ~x+y=2~ or ~x+y=11~.

   **Test for ~11~.** Here ~T=-5+x-y+2=x-y-3~, which is between ~-12~ and ~6~. It is ~0~ or ~-11~, so ~x-y=3~ or ~x-y=-8~.

   We study the four cases, replacing ~x~ by ~y+3~ or by ~y-8~:

   - ~x=y+3~ and ~x+y=2~: ~2y+3=2~, impossible since ~y~ is an integer;
   - ~x=y+3~ and ~x+y=11~: ~2y+3=11~, so ~y=4~ and ~x=7~;
   - ~x=y-8~ and ~x+y=2~: ~2y-8=2~, so ~y=5~ and ~x=-3~, impossible for a digit;
   - ~x=y-8~ and ~x+y=11~: ~2y-8=11~, impossible since ~y~ is an integer.

   Only one case works: **the number is ~5742~**. We check: ~5742=9*638~ and ~5742=11*522~.

4.
   a. ~7352-2357=4995~, and ~4+9+9+5=27~. The sum of all the digits of the difference is a multiple of ~9~. If the ~4~ is hidden, for example, ~23~ is announced, and ~27-23=4~.
   b. **Method.** The magician looks for the non-zero digit that must be added to the announced number to get a multiple of ~9~.

      **Proof.** The two numbers have the same digits, so they have the same digit sum ~S~. By the calculation of question 1), there are two integers ~k~ and ~m~ such that the two numbers are ~9k+S~ and ~9m+S~. Their difference is:

      $$(9k+S)-(9m+S)=9(k-m)$$

      It is a multiple of ~9~. By the test, the sum of its digits is also a multiple of ~9~. So the announced number and the hidden digit add up to a multiple of ~9~. Two different multiples of ~9~ are at least ~9~ apart, and the hidden digit is between ~1~ and ~9~: only one value works.

   c. If the announced sum is a multiple of ~9~, the hidden digit could be ~0~ or ~9~, and the magician could not choose. Since ~0~ is not allowed, the magician knows that it is ~9~.
