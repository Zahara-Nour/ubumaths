We test the argument of the inductive step for small values of ~n~: it relies on pencils that belong to both groups, and we must check that these pencils exist.

1. The base case is correct. In the inductive step, the two groups of ~n~ pencils are:

   - without the last one: $c_1$, $c_2$, …, $c_n$;
   - without the first one: $c_2$, $c_3$, …, $c_{n+1}$.

   Each group is of a single colour if $P(n)$ is true. To deduce that the two colours are the same, we need a pencil that belongs to both groups. The common pencils are $c_2$, …, $c_n$: there are ~n-1~ of them. So the argument requires ~n-1>=1~, that is ~n>=2~.

   For ~n=1~, the two groups consist of $c_1$ alone and $c_2$ alone. They have no pencil in common, and $c_1$ may be red and $c_2$ blue. **The sentence “so the ~n+1~ pencils are all the same colour” is wrong for ~n=1~, and only for ~n=1~.**

2. **Yes.** For ~n=3~, the groups $c_1$, $c_2$, $c_3$ and $c_2$, $c_3$, $c_4$ have two pencils in common. If $P(3)$ is true, each group is of a single colour, which is that of $c_2$: so the four pencils are the same colour. The implication “if $P(3)$ is true, then $P(4)$ is true” is properly proved.

   But an induction moves forward one rank at a time. The step from $P(1)$ to $P(2)$ is missing: we never reach $P(2)$, nor $P(3)$, nor any of the following ranks. **An inductive step that fails at a single rank is enough to bring down the whole proof.**

3. For every natural number ~n~, let $Q(n)$ be the statement: “~2^n>=n^2~”. We test the first ranks.

   | $n$ | $0$ | $1$ | $2$ | $3$ | $4$ |
   | --- | --- | --- | --- | --- | --- |
   | $2^n$ | $1$ | $2$ | $4$ | $8$ | $16$ |
   | $n^2$ | $0$ | $1$ | $4$ | $9$ | $16$ |

   $Q(0)$, $Q(1)$, $Q(2)$ are true, $Q(3)$ is false and $Q(4)$ is true. We prove by induction that $Q(n)$ is true for every integer ~n>=4~.

   **Base case.** ~2^4=16~ and ~4^2=16~, so $Q(4)$ is true.

   **Inductive step.** Let ~n>=4~ be an integer such that ~2^n>=n^2~. Multiplying by ~2~, we obtain ~2^{n+1}>=2n^2~. We compare ~2n^2~ and ~(n+1)^2~:

   $$\begin{align*} 2n^2-(n+1)^2 &= n^2-2n-1 \\ &= (n-1)^2-2 \end{align*}$$

   Since ~n>=4~, we have ~(n-1)^2>=9~, so this difference is positive and ~2n^2>=(n+1)^2~. Hence ~2^{n+1}>=(n+1)^2~: $Q(n+1)$ is true.

   **Conclusion.** By induction, ~2^n>=n^2~ for every integer ~n>=4~.

   So the inequality is true **for all the natural numbers except ~3~**. We could not start at ~0~: the statement is true at ranks ~0~, ~1~ and ~2~, but the step from ~2~ to ~3~ is impossible.
