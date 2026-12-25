We read the “proof” again for small values of ~n~: the argument of the inductive step relies on pencils that belong to both groups, and we must check that these pencils exist.

1.
   a. **Yes.** A group of just one pencil contains only one colour: $P(1)$ is true.
   b. A red pencil and a blue pencil form a group of ~2~ pencils that are not the same colour. This counterexample shows that **$P(2)$ is false**.

2.
   a. Without the last pencil, the group consists of $c_1$, $c_2$ and $c_3$. Without the first one, it consists of $c_2$, $c_3$ and $c_4$. The two groups have **the pencils $c_2$ and $c_3$** in common.
   b. If $P(3)$ is true, then $c_1$, $c_2$, $c_3$ are the same colour, and so are $c_2$, $c_3$, $c_4$. Pencil $c_2$ belongs to both groups: the colour of the first group and the colour of the second are both the colour of $c_2$. So the four pencils all have the colour of $c_2$. The common pencils are used to link the two groups.

      **The implication is properly proved.** This does not say that $P(3)$ is true: it only says that, if it were, $P(4)$ would be true too.

3.
   a. The common pencils are those that are neither the first nor the last: $c_2$, $c_3$, …, $c_n$. There are ~(n+1)-2~ of them, that is **~n-1~**.
   b. To link the two groups, we need at least one common pencil: ~n-1>=1~, so **~n>=2~**.

4. The mistake is in the inductive step, **when going from ~1~ to ~2~ pencils**, that is, for ~n=1~. The two groups then consist of $c_1$ alone and $c_2$ alone. Each one is indeed of a single colour, but they have no pencil in common: nothing forces $c_1$ and $c_2$ to be the same colour. The “so” in the sentence “so the ~n+1~ pencils are all the same colour” is wrong for ~n=1~, and only for ~n=1~.

   An induction moves forward one rank at a time: $P(1)$ was supposed to give $P(2)$, which was supposed to give $P(3)$, and so on. Since the first step is missing, we never reach $P(2)$, nor any of the following ranks. **The inductive step must be proved for all the ranks from the base case onwards, without exception.**

5.
   a. We compare the two numbers.

      | $n$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $2^n$ | $1$ | $2$ | $4$ | $8$ | $16$ |
      | $n^2$ | $0$ | $1$ | $4$ | $9$ | $16$ |

      So **$Q(0)$, $Q(1)$, $Q(2)$ and $Q(4)$ are true, and $Q(3)$ is false**, because ~8<9~.

   b. We expand both sides:

      $$\begin{align*} 2n^2-(n+1)^2 &= 2n^2-n^2-2n-1 \\ &= n^2-2n-1 \end{align*}$$

      $$\begin{align*} (n-1)^2-2 &= n^2-2n+1-2 \\ &= n^2-2n-1 \end{align*}$$

      The two results are equal, so ~2n^2-(n+1)^2=(n-1)^2-2~.

      If ~n>=3~, then ~n-1>=2~, so ~(n-1)^2>=4~ and ~(n-1)^2-2>=2~. The difference ~2n^2-(n+1)^2~ is therefore positive: ~2n^2>=(n+1)^2~.

   c. We know that ~2^n>=n^2~. We multiply both sides by ~2~, which is positive: ~2^{n+1}>=2n^2~. Since ~n>=3~, question 5) b) gives ~2n^2>=(n+1)^2~. So ~2^{n+1}>=(n+1)^2~: **$Q(n+1)$ is true**.

   d. The inductive step is proved from rank ~3~ onwards, but $Q(3)$ is false. So we start **at rank ~4~**.

      **Base case.** ~2^4=16~ and ~4^2=16~, so $Q(4)$ is true.

      **Inductive step.** Let ~n>=4~ be an integer such that $Q(n)$ is true. Since ~n>=3~, question 5) c) shows that $Q(n+1)$ is true.

      **Conclusion.** By induction, ~2^n>=n^2~ for every integer ~n>=4~.

      With the results of question 5) a), the inequality ~2^n>=n^2~ is true **for all the natural numbers except ~3~**. The fact that $Q(0)$, $Q(1)$ and $Q(2)$ are true was not enough to conclude.
