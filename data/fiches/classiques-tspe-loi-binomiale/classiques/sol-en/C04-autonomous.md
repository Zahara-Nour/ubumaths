Two more jurors change the decision only if it depended on a single vote: this is the case we have to study.

1. Let ~X~ be the number of jurors who find the right answer among the first ~2m+1~. We repeat the same trial, "a juror gives an answer", ~2m+1~ times independently, with two outcomes: the right answer (success, with probability ~p~) or the wrong one. ~X~ counts the successes, so ~X~ follows the distribution $\mathcal{B}(2m+1\,;p)$.

   The decision is right if $X\geqslant m+1$. With the two new jurors, at least ~m+2~ right answers are needed altogether.

   **From wrong to right.** Before, $X\leqslant m$. The two new jurors bring at most ~2~ right answers, and ~m+2~ are needed: this happens exactly when ~X=m~ and both new jurors are right. They are independent of the others, so the probability is:

   $$\begin{align*} &\binom{2m+1}{m}p^mq^{m+1}\times p^2 \\ &= \binom{2m+1}{m}p^{m+2}q^{m+1} \end{align*}$$

   **From right to wrong.** Before, $X\geqslant m+1$. Afterwards, there are at most ~m+1~ right answers: this happens exactly when ~X=m+1~ and both new jurors are wrong. The probability is:

   $$\begin{align*} &\binom{2m+1}{m+1}p^{m+1}q^m\times q^2 \\ &= \binom{2m+1}{m+1}p^{m+1}q^{m+2} \end{align*}$$

   By symmetry of the binomial coefficients, $\binom{2m+1}{m+1}=\binom{2m+1}{m}$. The probability of a right decision gains the first probability and loses the second:

   $$\begin{align*} &M_{2m+3}-M_{2m+1} \\ &= \binom{2m+1}{m}p^{m+1}q^{m+1}(p-q) \end{align*}$$

   Finally, $p-q=p-(1-p)=2p-1$. **We obtain the required relation.**

2. The number $\binom{2m+1}{m}p^{m+1}q^{m+1}$ is strictly positive, so the difference has the sign of ~2p-1~.

   **If $p>\dfrac{1}{2}$, each addition of two jurors makes the decision more reliable. If $p<\dfrac{1}{2}$, it makes it less reliable. If $p=\dfrac{1}{2}$, it changes nothing: $M_n=\dfrac{1}{2}$ whatever ~n~ is.**

   We have $M_1=p$. The relation with ~m=0~, then with ~m=1~, gives the following values. In both cases, ~pq=0.24~.

   For ~p=0.6~:

   $$\begin{align*} M_1 &= 0.6 \\ M_3 &= 0.6+1\times0.24\times0.2=0.648 \\ M_5 &= 0.648+3\times0.24^2\times0.2 \\ &= 0.68256 \end{align*}$$

   For ~p=0.4~:

   $$\begin{align*} M_1 &= 0.4 \\ M_3 &= 0.4+1\times0.24\times(-0.2)=0.352 \\ M_5 &= 0.352+3\times0.24^2\times(-0.2) \\ &= 0.31744 \end{align*}$$

3. The majority finds the right answer in two cases: the expert is right and the other two are not both wrong, or the expert is wrong and the other two are right. The answers are independent:

   $$\begin{align*} &0.9\times(1-0.4^2)+0.1\times0.6^2 \\ &= 0.756+0.036 \\ &= 0.792 \end{align*}$$

   Now ~0.792<0.9~. **It is better to follow the expert alone.** This is not a contradiction: question 2) assumes that they all have the **same** probability of finding the right answer, which is not the case here.

4. The decision is right exactly when the first juror is right: **$M_n=p$ whatever ~n~ is**. The answers are no longer **independent**: a jury in which everyone copies is no better than a single juror.
