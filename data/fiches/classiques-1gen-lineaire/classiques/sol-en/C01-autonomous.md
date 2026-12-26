The idea: instead of adding the numbers one by one, we put them into pairs that all have the same sum. Then a single multiplication is enough.

1. We work out the first pairs: ~1+100=101~, ~2+99=101~, ~3+98=101~. From one pair to the next, the first number goes up by ~1~ and the second goes down by ~1~: the sum is still ~101~. The ~100~ numbers make ~50~ pairs. So:

   $$1+2+3+\ldots+100=50\times101=5\,050$$

   **The sum of the whole numbers from ~1~ to ~100~ is $5\,050$.**

2.
   a. Each staircase of ~n~ rows has ~S(n)~ tiles. The longest row of a staircase has ~n~ tiles, and the other staircase adds ~1~ tile to it. So together the two staircases make a rectangle with ~n~ rows and ~n+1~ columns, with no gaps. We count its tiles in two ways: $2\times S(n)=n(n+1)$. We divide by ~2~:

      $$S(n)=\dfrac{n(n+1)}{2}$$

   b. We replace ~n~ with $1\,000$:

      $$S(1\,000)=\dfrac{1\,000\times1\,001}{2}=500\,500$$

      **The sum of the whole numbers from ~1~ to $1\,000$ is $500\,500$.**

3. After ~n~ weeks, you have paid in $1+2+\ldots+n$ euros: the money box contains ~S(n)~ euros.
   a. We work out ~S(52)~:

      $$S(52)=\dfrac{52\times53}{2}=1\,378$$

      **After one year, the money box contains $1\,378$ €.**

   b. The amount in the money box goes up every week. We try several values of ~n~, until we have one on each side of $1\,000$:

      $$\begin{align*} S(40) &= \dfrac{40\times41}{2}=820 \\ S(44) &= \dfrac{44\times45}{2}=990 \\ S(45) &= \dfrac{45\times46}{2}=1\,035 \end{align*}$$

      After ~44~ weeks, it is still ~10~ € short. **The money box contains at least $1\,000$ € for the first time after ~45~ weeks.**

   c. ~S(1)=1~, ~S(2)=1+2=3~ and ~S(3)=1+2+3=6~. The differences are ~3-1=2~, then ~6-3=3~: they are not equal. **The sequence ~S~ is not arithmetic.** What is arithmetic is the sequence of the amounts paid in, ~1~, ~2~, ~3~, and so on, with common difference ~1~.

4.
   a. Each row has ~2~ more seats than the one before: ~u(n+1)=u(n)+2~. The difference between two consecutive terms is constant, so the sequence ~u~ is arithmetic, with common difference ~2~ and first term ~u(1)=20~. To go from row ~1~ to row ~n~, we add the number ~2~ exactly ~n-1~ times:

      $$\begin{align*} u(n) &= 20+2(n-1) \\ &= 20+2n-2 \\ &= 18+2n \end{align*}$$

      Then ~u(30)=18+2*30=78~. **We have ~u(n)=18+2n~, and the last row has ~78~ seats.**

   b. We look for the whole numbers ~n~ such that ~u(n)>=50~:

      $$\begin{align*} 18+2n &\geqslant 50 \\ 2n &\geqslant 32 \\ n &\geqslant 16 \end{align*}$$

      Check: ~u(16)=18+2*16=50~ and ~u(15)=18+2*15=48~. **The first row with at least ~50~ seats is row ~16~.**

   c. We pair the first row with the last: ~20+78=98~ seats. We pair the second with the last but one: ~22+76=98~ seats.

      To get to the next pair, we move one row up from one end, which gives ~2~ more seats. We move one row back from the other end, which gives ~2~ fewer seats. So the total of each pair is always ~98~: this is why the method works.

      The ~30~ rows make ~15~ pairs, and $15\times98=1\,470$. **The lecture theatre has $1\,470$ seats.**
