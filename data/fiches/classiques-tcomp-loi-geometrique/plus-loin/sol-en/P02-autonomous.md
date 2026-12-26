Everything is decided after the first head. The two patterns then have the same chance of arriving on the next toss, but a failure does not cost each of them the same.

1. Both patterns begin with a head: neither can be complete before the toss that follows the first head. This first head comes in the end, because the probability of having no head in ~n~ tosses is $\left(\dfrac{1}{2}\right)^n$, which tends to ~0~.

   The next toss decides everything. If it is a tail, heads-tails is complete and Ana wins; if it is a head, heads-heads is complete and Bilal wins. This toss is independent of the previous ones, so **each player wins with probability $\dfrac{1}{2}$**.

   **Prediction.** Any answer supported by a reason is acceptable. As the race is fair, people often think that the two waits are equal on average. Question 2) allows us to check.

2. **The first head.** Let ~X~ be the number of the toss that gives the first head. The tosses are identical and independent, and the success “getting heads” has probability $\dfrac{1}{2}$: ~X~ follows the geometric distribution with parameter $\dfrac{1}{2}$, so $E(X)=2$.

   **Waiting for heads-tails.** After the first head, let ~Y~ be the number of tosses needed until the first tail. In the same way, ~Y~ follows the geometric distribution with parameter $\dfrac{1}{2}$ and $E(Y)=2$. Before the first head, there are only tails; after it, there are only heads until this tail. So the pattern is complete for the first time on this toss, and ~A=X+Y~:

   $$E(A)=E(X)+E(Y)=2+2=4$$

   **Waiting for heads-heads.** Let ~b~ be the expected value of ~B~. We wait for the first head (~2~ tosses on average), then we make ~1~ extra toss, which makes ~3~ tosses on average. With probability $\dfrac{1}{2}$, this toss gives heads and it is over. With probability $\dfrac{1}{2}$, it gives tails and everything starts again as at the beginning: another ~b~ tosses are needed on average. So:

   $$\begin{align*} b &= 3+\dfrac{1}{2}\times0+\dfrac{1}{2}\times b \\ \dfrac{1}{2}b &= 3 \\ b &= 6 \end{align*}$$

   **On average, ~4~ tosses are needed to see heads-tails, and ~6~ to see heads-heads.** So a prediction that they are equal is wrong, even though the race is fair.

   **The explanation.** When the toss that follows the first head is a head, the pattern heads-tails is not complete, but this new head can still be used: we only have to wait for a tail, ~2~ tosses on average. When this toss is a tail, the pattern heads-heads is not complete and this tail is of no use: we must start again from nothing, for ~6~ tosses on average. Both patterns succeed equally often on this toss, but **failure costs heads-heads more**. Indeed, we find the two means again:

   $$\begin{align*} E(A) &= 3+\dfrac{1}{2}\times0+\dfrac{1}{2}\times2=4 \\ E(B) &= 3+\dfrac{1}{2}\times0+\dfrac{1}{2}\times6=6 \end{align*}$$

3.
   a. The event $\{A=n\}$ means that the series ends with heads-tails and that this pattern does not appear earlier. So, once the first head has been obtained, there are only heads until the last toss, which is a tail. The series is made up of tails (perhaps none), then one or more heads, then one tail. For example, for ~n=4~: TTHT, THHT and HHHT.

      Such a series is determined by the number of tails at the start, which goes from ~0~ to ~n-2~: there are ~n-1~ series. There are ~2^n~ series of ~n~ tosses, all equally likely. So **$P(A=n)=\dfrac{n-1}{2^n}$**.

   b. **The relation.** Let ~n~ be an integer, $n\geqslant3$. If the last toss is a tail, the first ~n-1~ form any series without heads-heads: there are $c_{n-1}$ of them. If the last toss is a head, the one before it is a tail, and the first ~n-2~ form any series without heads-heads: there are $c_{n-2}$ of them. So:

      $$c_n=c_{n-1}+c_{n-2}$$

      Each term is the sum of the two previous ones, as in the Fibonacci sequence.

      **The comparison.** For one toss, H and T are both suitable: ~c_1=2~. For two tosses, all the series are suitable except HH: ~c_2=3~. So ~c_3=3+2=5~ and ~c_4=5+3=8~. The event $\{B>4\}$ means that the first ~4~ tosses do not contain heads-heads. There are ~16~ series of ~4~ tosses, all equally likely:

      $$P(B>4)=\dfrac{8}{16}=\dfrac{1}{2}$$

      By question 3) a), using the complementary event:

      $$\begin{align*} P(A>4) &= 1-\left(\dfrac{1}{4}+\dfrac{2}{8}+\dfrac{3}{16}\right) \\ &= 1-\dfrac{11}{16}=\dfrac{5}{16} \end{align*}$$

      **After ~4~ tosses, we are still waiting for heads-heads one time in two, but for heads-tails less than one time in three.** This is consistent with the mean waiting times ~4~ and ~6~.

4.
   a. **Tails-heads against heads-heads.** If the first two tosses give heads, Bilal wins on toss ~2~. Otherwise, let us look at the first heads-heads in the series, if it comes later. The toss just before these two heads is a tail: if it were a head, a heads-heads would be complete one toss earlier. This tail and the first of the two heads form tails-heads: Ana has already won. So Bilal wins only if the first two tosses give heads.

      Moreover, the game is almost certain to end. We group the tosses in pairs: each pair gives TH with probability $\dfrac{1}{4}$, and ~k~ pairs in a row do not give TH with probability $\left(\dfrac{3}{4}\right)^k$, which tends to ~0~. So Ana wins whenever Bilal does not win.

      ```probtree
      H:1/2
        H:1/2
        T:1/2
      T:1/2
        H:1/2
        T:1/2
      ```

      On this tree of the first two tosses, only the path heads, heads makes Bilal win. **Bilal wins with probability $\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4}$, Ana with probability $\dfrac{3}{4}$.**

      **Tails-heads-heads against heads-heads-heads.** If the first three tosses give heads, Bilal wins on toss ~3~. Otherwise, the first heads-heads-heads in the series, if it comes, is preceded by a tail, for the same reason. This tail and the two heads that follow it form tails-heads-heads, complete one toss earlier: Ana has already won. The game is almost certain to end, because ~k~ groups of three tosses are all different from THH with probability $\left(\dfrac{7}{8}\right)^k$, which tends to ~0~. So **Bilal wins with probability $\left(\dfrac{1}{2}\right)^3=\dfrac{1}{8}$, and Ana with probability $\dfrac{7}{8}$.**

   b. We add up the values ~1~ returned by `duel`, which counts the wins of `s1`, then we divide by the number of games:

      ```python
      def frequency(s1, s2):
          v = 0
          for i in range(10000):
              v = v + duel(s1, s2)
          return v / 10000

      print(frequency("TH", "HH"))
      print(frequency("THH", "HHH"))
      ```

      The first number displayed should be close to $\dfrac{3}{4}=0.75$, and the second to $\dfrac{7}{8}=0.875$. They change each time the program is run, but, with ~10000~ games, they rarely differ from the probability by more than ~0.01~. **A simulation proves nothing, but it confirms both calculations.**
