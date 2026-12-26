Counting the queues that go through directly is difficult. The idea is to count the stuck queues, by using a reflection to turn them into paths that are easy to count.

1.
   a. For UUDD, the heights are ~1~, ~2~, ~1~, ~0~: they are never negative. For UDDU, the heights are ~1~, ~0~, $-1$, ~0~: the third customer pays with €~10~ when there is no €~5~ note left in the till. **The queue UUDD goes through, the queue UDDU is stuck.**

   b. A queue that goes through begins with U and ends with D.
      - For ~n=1~: UD, so **$c(1)=1$**.
      - For ~n=2~: UUDD and UDUD, so **$c(2)=2$**.
      - For ~n=3~: UUUDDD, UUDUDD, UUDDUD, UDUUDD and UDUDUD, so **$c(3)=5$**.

   c. A queue is a word of ~2n~ letters, determined by the positions of its ~n~ letters U. Choosing these positions means choosing a combination of ~n~ positions from ~2n~. **So there are $\dbinom{2n}{n}$ queues.**

2.
   a. The heights of the blue path are ~1~, ~0~, $-1$, …: it reaches $-1$ **after ~3~ customers**. We keep UDD and swap the letters of the rest, UUUDD, which becomes DDDUU. **The reflected path is UDDDDDUU, and it ends at height $-2$.**

   b. A stuck queue contains as many U as D, so its path ends at height ~0~. After the first visit to $-1$, it goes up by ~1~ overall, from $-1$ to ~0~. Once the letters have been swapped, the rest goes down by ~1~ overall: it goes from $-1$ to $-2$. **The reflected path ends at height $-2$.**

      It has ~2n~ steps. To end at $-2$, it must contain two more D than U. So it contains **~n-1~ letters U and ~n+1~ letters D**, because the sum of these two numbers is ~2n~ and their difference is ~2~.

   c. This path starts at height ~0~ and ends at height ~n-1-(n+1)=-2~. It changes by ~1~ at each step: to go from ~0~ to $-2$, **it must pass through $-1$**.

      We keep the beginning up to the first visit to $-1$ and swap U and D in the rest. The rest went from $-1$ to $-2$; it now goes from $-1$ to ~0~. We obtain a path that ends at ~0~, so a queue with as many U as D. It is stuck, since it passes through $-1$.

      The beginning has not changed, so the first visit to $-1$ is in the same place. Swapping the letters twice gives the original letters again: the reflected path of this queue is indeed the chosen path. It is the only possible queue, because the same swap recovers it from its reflected path. **So each path of this type comes from exactly one stuck queue.**

   d. There are as many stuck queues as words made of ~n-1~ letters U and ~n+1~ letters D. Such a word is determined by the positions of its ~n+1~ letters D among ~2n~. **So there are $\dbinom{2n}{n+1}$ stuck queues.** The queues that go through are all the others:

      $$c(n)=\dbinom{2n}{n}-\dbinom{2n}{n+1}$$

3.
   a. We use $(n+1)!=(n+1)\times n!$ and $(n-1)!=\dfrac{n!}{n}$:

      $$\begin{align*} \dbinom{2n}{n+1} &= \dfrac{(2n)!}{(n+1)!\,(n-1)!} \\ &= \dfrac{n}{n+1}\times\dfrac{(2n)!}{n!\,n!} \\ &= \dfrac{n}{n+1}\dbinom{2n}{n} \end{align*}$$

      We substitute this result and take out the common factor $\dbinom{2n}{n}$:

      $$\begin{align*} c(n) &= \left(1-\dfrac{n}{n+1}\right)\dbinom{2n}{n} \\ &= \dfrac{1}{n+1}\dbinom{2n}{n} \end{align*}$$

   b. For ~n=3~, $\dfrac{1}{4}\dbinom{6}{3}=\dfrac{20}{4}=5$: this is indeed the number of queues in the list. Then:

      $$\begin{align*} c(4) &= \dfrac{1}{5}\dbinom{8}{4}=\dfrac{70}{5}=14 \\ c(5) &= \dfrac{1}{6}\dbinom{10}{5}=\dfrac{252}{6}=42 \\ c(6) &= \dfrac{1}{7}\dbinom{12}{6}=\dfrac{924}{7}=132 \end{align*}$$

   c. The sample space is the set of the $\dbinom{2n}{n}$ queues, which are equally likely; $c(n)$ of them go through. The probability is therefore:

      $$\dfrac{c(n)}{\dbinom{2n}{n}}=\dfrac{1}{n+1}$$

      For ~20~ customers, ~n=10~: $16\,796$ queues go through out of $184\,756$, and **the probability is $\dfrac{1}{11}\approx0.091$**.

      As ~n~ tends to $+\infty$, $\dfrac{1}{n+1}$ tends to ~0~. **The longer the queue, the more likely the cashier is to get stuck.**

4.
   a. The queue goes through, so it begins with U: the path is at height ~1~. It ends at height ~0~, so it returns there at least once; the letter that brings it back to ~0~ for the first time is a D. Let X be the part between this first U and this D, and Y the part after this D.

      The part X starts at height ~1~, ends at height ~1~ and never goes below ~1~, because there is no earlier return to ~0~. Seen from height ~1~, it is the path of a queue that goes through. The part Y starts at ~0~, ends at ~0~ and is never negative: it is also a queue that goes through. **The queue is indeed written U, X, D, Y.**

   b. There are ~2n+2~ customers altogether, including the first U and the D of the first return. So there remain ~2n+2-2-2k=2(n-k)~ customers: **Y has ~2(n-k)~ customers**, and ~k~ can take all the integer values from ~0~ to ~n~.

      Conversely, if X and Y are two queues that go through, the queue U, X, D, Y goes through, and its first return to ~0~ is this D. For a fixed ~k~, we choose X in $c(k)$ ways, then Y in $c(n-k)$ ways: by the multiplication principle, there are $c(k)\times c(n-k)$ queues.

      The cases ~k=0~, ~k=1~, …, ~k=n~ are disjoint. By the addition principle, we add these numbers:

      $$\begin{align*} c(n+1) &= c(0)\times c(n) \\ &+c(1)\times c(n-1) \\ &+\ldots+c(n)\times c(0) \end{align*}$$

   c. With ~n=3~:

      $$\begin{align*} c(4) &= 1\times5+1\times2+2\times1+5\times1 \\ &= 5+2+2+5 \\ &= 14 \end{align*}$$

5.
   a. We replace each opening bracket by U and each closing bracket by D. The height is then the number of opened brackets that have not yet been closed. The expression is correct when this number is never negative and ends at ~0~: this is exactly the condition for a queue that goes through. **So there are $c(n)$ correct expressions.**

      For ~n=3~, we translate the five queues: `((()))`, `(()())`, `(())()`, `()(())` and `()()()`.

   b. A quadrilateral is cut up by drawing one of its two diagonals: **$t(4)=2$**. A pentagon is cut into ~3~ triangles, with ~2~ diagonals that do not cross inside it. Two such diagonals must start from the same vertex, and there are ~5~ vertices: **$t(5)=5$**.

   c. The fixed side has two ends. There remain ~n+1~ vertices, one of which is the third vertex of the triangle. The ~n~ others lie on either side of the triangle: ~k~ on one side, ~n-k~ on the other, with ~k~ from ~0~ to ~n~.

      On the first side, we still have to cut up the polygon formed by these ~k~ vertices and ~2~ vertices of the triangle: it has ~k+2~ sides, so there are $t(k+2)$ ways. (For ~k=0~, it is a line segment, a side of the polygon: the convention $t(2)=1$ is suitable.) On the other side, there are similarly $t(n-k+2)$ ways. By the multiplication principle, there are $t(k+2)\times t(n-k+2)$ ways for a fixed ~k~.

      Each value of ~k~ corresponds to a different third vertex, so these cases are disjoint. We add them, for ~k~ from ~0~ to ~n~:

      $$\begin{align*} t(n+3) &= t(2)\times t(n+2) \\ &+t(3)\times t(n+1) \\ &+\ldots+t(n+2)\times t(2) \end{align*}$$

      Let $s(n)=t(n+2)$. Then $s(0)=1=c(0)$, and the relation is written:

      $$\begin{align*} s(n+1) &= s(0)\times s(n) \\ &+s(1)\times s(n-1) \\ &+\ldots+s(n)\times s(0) \end{align*}$$

      This is the relation of question 4). It calculates each term from all the previous ones: the two sequences have the same first term, so the same second term, then the same third term, and so on. **For every non-negative integer ~n~, $t(n+2)=c(n)$.**

      For a hexagon, $t(6)=c(4)=14$: **there are ~14~ ways to cut it up**.

6. At each step, we add the product $c(k)\times c(n-k)$.

   ```python
   def catalan(m):
       c = [1]
       for n in range(m):
           somme = 0
           for k in range(n + 1):
               somme = somme + c[k] * c[n - k]
           c.append(somme)
       return c

   print(catalan(10))
   ```

   The program displays the numbers ~1~, ~1~, ~2~, ~5~, ~14~, ~42~, ~132~, ~429~, $1\,430$, $4\,862$ and $16\,796$. **We find the values of question 3) again**, including $c(10)=16\,796$.
