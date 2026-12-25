We count the stuck queues rather than those that go through: the reflection turns them into paths that are easy to count.

1. **The list.** For ~n=3~, the queues that go through are UUUDDD, UUDUDD, UUDDUD, UDUUDD and UDUDUD: **there are ~5~ of them**.

   **From a stuck queue to a path that ends at $-2$.** A stuck queue contains as many U as D: its path ends at height ~0~. After the first visit to $-1$, it goes up by ~1~ overall. Once the letters have been swapped, this part goes down by ~1~ overall: **the new path ends at $-2$**.

   **The way back.** Take a path of ~2n~ steps that ends at $-2$. It starts at ~0~ and changes by ~1~ at each step, so it passes through $-1$. We keep the beginning up to the first visit to $-1$ and swap the letters of the rest, which now goes from $-1$ to ~0~. We obtain a queue with as many U as D, which is stuck because it passes through $-1$. The first visit to $-1$ has not moved, and swapping the letters twice gives the original letters again. So the reflection of this queue is indeed the chosen path, and it is the only possible queue. **The stuck queues correspond exactly to the paths that end at $-2$.**

   **The numbers.** A path of ~2n~ steps that ends at $-2$ contains two more D than U: ~n+1~ letters D and ~n-1~ letters U. It is determined by the positions of its D, so there are $\dbinom{2n}{n+1}$ stuck queues. Altogether, a queue is determined by the positions of its ~n~ letters U: there are $\dbinom{2n}{n}$ of them. So:

   $$c(n)=\dbinom{2n}{n}-\dbinom{2n}{n+1}$$

   With $(n+1)!=(n+1)\times n!$ and $(n-1)!=\dfrac{n!}{n}$:

   $$\begin{align*} \dbinom{2n}{n+1} &= \dfrac{(2n)!}{(n+1)!\,(n-1)!} \\ &= \dfrac{n}{n+1}\dbinom{2n}{n} \end{align*}$$

   We take out the common factor $\dbinom{2n}{n}$:

   $$\begin{align*} c(n) &= \left(1-\dfrac{n}{n+1}\right)\dbinom{2n}{n} \\ &= \dfrac{1}{n+1}\dbinom{2n}{n} \end{align*}$$

   For ~n=3~, we find $\dfrac{20}{4}=5$ again.

2. The sample space is the set of the $\dbinom{2n}{n}$ queues, which are equally likely, and $c(n)$ of them go through. **So the probability that the queue goes through is $\dfrac{1}{n+1}$.**

   For ~20~ customers, ~n=10~: **the probability is $\dfrac{1}{11}\approx0.091$** ($16\,796$ queues out of $184\,756$). As ~n~ tends to $+\infty$, it **tends to ~0~**: a long queue almost always gets stuck.

3. A queue of ~2n+2~ customers that goes through begins with U and returns to height ~0~ at least once, at the end. The letter of the first return is a D. Let X be the part between this first U and this D, and Y the part after this D.

   The part X goes from height ~1~ to height ~1~ without going below ~1~, otherwise there would be an earlier return: seen from height ~1~, it is a queue that goes through. The part Y goes from ~0~ to ~0~ without being negative: it is also a queue that goes through. Conversely, if X and Y are two queues that go through, the queue U, X, D, Y goes through, and its first return to ~0~ is this D.

   If X has ~2k~ customers, Y has ~2n+2-2-2k=2(n-k)~, with ~k~ from ~0~ to ~n~. By the multiplication principle, there are $c(k)\times c(n-k)$ queues for a fixed ~k~. These cases are disjoint. By the addition principle:

   $$\begin{align*} c(n+1) &= c(0)\times c(n) \\ &+c(1)\times c(n-1) \\ &+\ldots+c(n)\times c(0) \end{align*}$$

4. Take a polygon with ~n+3~ sides and fix one side. When the polygon is cut up, this side belongs to only one triangle, whose third vertex is one of the ~n+1~ other vertices. There remain ~n~ vertices, lying on either side of the triangle: ~k~ on one side, ~n-k~ on the other, with ~k~ from ~0~ to ~n~.

   On the first side, we still have to cut up a polygon formed by these ~k~ vertices and ~2~ vertices of the triangle: it has ~k+2~ sides. (For ~k=0~, it is a line segment, and $t(2)=1$ is suitable.) On the other side, there remains a polygon with ~n-k+2~ sides. So there are $t(k+2)\times t(n-k+2)$ ways for a fixed ~k~. Each value of ~k~ corresponds to a different third vertex: the cases are disjoint, so we add them.

   $$\begin{align*} t(n+3) &= t(2)\times t(n+2) \\ &+t(3)\times t(n+1) \\ &+\ldots+t(n+2)\times t(2) \end{align*}$$

   Let $s(n)=t(n+2)$. Then $s(0)=1=c(0)$, and the relation is written:

   $$\begin{align*} s(n+1) &= s(0)\times s(n) \\ &+s(1)\times s(n-1) \\ &+\ldots+s(n)\times s(0) \end{align*}$$

   This is the relation of question 3). It calculates each term from all the previous ones, and the two sequences have the same first term: so they are equal. **For every non-negative integer ~n~, $t(n+2)=c(n)$.**

   For a hexagon:

   $$t(6)=c(4)=\dfrac{1}{5}\dbinom{8}{4}=\dfrac{70}{5}=14$$

   **There are ~14~ ways to cut up a hexagon.**
