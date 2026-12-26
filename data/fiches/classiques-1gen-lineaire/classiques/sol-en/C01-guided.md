The idea: instead of adding the numbers one by one, we put them into pairs that all have the same sum. Then a single multiplication is enough.

1.
   a. ~1+100=101~, ~2+99=101~ and ~3+98=101~. **The answer is always ~101~.** This is no surprise: from one pair to the next, the first number goes up by ~1~ and the second goes down by ~1~.
   b. Each pair uses ~2~ numbers, and $100\div2=50$. **There are ~50~ pairs.**
   c. There are ~50~ pairs, and each one has a sum of ~101~. So:

      $$1+2+3+\ldots+100=50\times101=5\,050$$

      **The sum of the whole numbers from ~1~ to ~100~ is $5\,050$.**

2.
   a. The blue staircase has ~1+2+3+4~ tiles, that is ~S(4)~. The orange staircase is the same one, turned around: it also has ~S(4)~ tiles. Together they make a rectangle with ~4~ rows and ~5~ columns, with no gaps. This rectangle has ~4*5~ tiles. **So ~2*S(4)=4*5~.**
   b. With ~n~ rows, the longest row of a staircase has ~n~ tiles. The other staircase adds ~1~ tile to it. So the rectangle has ~n~ rows and ~n+1~ columns: $2\times S(n)=n\times(n+1)$. We divide by ~2~:

      $$S(n)=\dfrac{n(n+1)}{2}$$

   c. We replace ~n~ with ~100~, then with $1\,000$:

      $$\begin{align*} S(100) &= \dfrac{100\times101}{2}=5\,050 \\ S(1\,000) &= \dfrac{1\,000\times1\,001}{2}=500\,500 \end{align*}$$

      **We find $5\,050$ again, and the sum of the whole numbers from ~1~ to $1\,000$ is $500\,500$.**

3.
   a. We work out ~S(52)~:

      $$S(52)=\dfrac{52\times53}{2}=1\,378$$

      **After one year, the money box contains $1\,378$ €.**

   b. We use the formula twice:

      $$\begin{align*} S(44) &= \dfrac{44\times45}{2}=990 \\ S(45) &= \dfrac{45\times46}{2}=1\,035 \end{align*}$$

      The amount in the money box goes up every week. After ~44~ weeks, it is still ~10~ € short. **The money box contains at least $1\,000$ € for the first time after ~45~ weeks.**

   c. ~S(1)=1~, ~S(2)=1+2=3~ and ~S(3)=1+2+3=6~. We look at the differences: ~3-1=2~, then ~6-3=3~. The difference is not constant. **The sequence ~S~ is not arithmetic.**

      The amounts paid in are ~1~, ~2~, ~3~, and so on: each week you pay in ~1~ € more than the week before. The difference is constant. **The sequence of payments is arithmetic, with common difference ~1~.**

4.
   a. Each row has ~2~ more seats than the one before: **~u(n+1)=u(n)+2~**. The difference between two consecutive terms is constant, equal to ~2~. **The sequence ~u~ is arithmetic, with common difference ~2~.** Its first term is ~u(1)=20~.

      To go from row ~1~ to row ~n~, we add the number ~2~ exactly ~n-1~ times:

      $$\begin{align*} u(n) &= 20+2(n-1) \\ &= 20+2n-2 \\ &= 18+2n \end{align*}$$

      Then ~u(30)=18+2*30=78~. **The last row has ~78~ seats.**

   b. We look for the whole numbers ~n~ such that ~u(n)>=50~:

      $$\begin{align*} 18+2n &\geqslant 50 \\ 2n &\geqslant 32 \\ n &\geqslant 16 \end{align*}$$

      Check: ~u(16)=18+2*16=50~ and ~u(15)=18+2*15=48~. **The first row with at least ~50~ seats is row ~16~.**

   c. The first and last rows have ~20+78=98~ seats together. The second row has ~22~ seats and the last but one has ~76~: together, ~22+76=98~ seats.

      To get to the next pair, we move one row up from one end: ~2~ more seats. We move one row back from the other end: ~2~ fewer seats. The total does not change. **Every pair of rows has ~98~ seats.**

   d. The ~30~ rows make ~15~ pairs, and $15\times98=1\,470$. **The lecture theatre has $1\,470$ seats.**
