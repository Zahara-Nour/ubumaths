Two more jurors change the decision only if it depended on a single vote: this is the case we have to study.

1.
   a. We repeat the same trial, "a juror gives an answer", ~3~ times independently. Each trial has two outcomes: the right answer (success, with probability ~0.6~) or the wrong one. $X_3$ counts the successes, so **$X_3$ follows the distribution $\mathcal{B}(3\,;0.6)$**.
   b. A single juror finds the right answer with probability ~0.6~, so $M_1=0.6$. With three jurors, at least ~2~ right answers are needed:

      $$\begin{align*} M_3 &= P(X_3\geqslant 2) \\ &= 3\times0.6^2\times0.4+0.6^3 \\ &= 0.648 \end{align*}$$

      In the same way, $X_5$ follows the distribution $\mathcal{B}(5\,;0.6)$, and at least ~3~ right answers are needed:

      $$\begin{align*} M_5 &= P(X_5\geqslant 3) \\ &= 10\times0.6^3\times0.4^2+5\times0.6^4\times0.4 \\ &+0.6^5 \\ &= 0.68256 \end{align*}$$

      **$M_1=0.6$, $M_3=0.648$ and $M_5=0.68256$. We conjecture that $M_n$ increases with the number of jurors.**

2.
   a. The decision is wrong before they arrive when $X_{2m+1}\leqslant m$. For it to become right, at least ~m+2~ right answers are needed altogether. Now, the two new jurors bring at most ~2~: so there must already be at least ~m~, that is, **exactly ~m~, and both new jurors must find the right answer**. Conversely, in this case, there are ~m+2~ right answers, and the decision is right.
   b. The decision is right before they arrive when $X_{2m+1}\geqslant m+1$. It becomes wrong if there are at most ~m+1~ right answers altogether. **This happens exactly when $X_{2m+1}=m+1$ and both new jurors are wrong.**
   c. As in question 1) a), $X_{2m+1}$ follows the distribution $\mathcal{B}(2m+1\,;p)$. The new jurors are independent of the others. The decision goes from wrong to right with probability:

      $$\begin{align*} &\binom{2m+1}{m}p^mq^{m+1}\times p^2 \\ &= \binom{2m+1}{m}p^{m+2}q^{m+1} \end{align*}$$

      It goes from right to wrong with probability:

      $$\begin{align*} &\binom{2m+1}{m+1}p^{m+1}q^m\times q^2 \\ &= \binom{2m+1}{m+1}p^{m+1}q^{m+2} \end{align*}$$

      By symmetry of the binomial coefficients, $\binom{2m+1}{m+1}=\binom{2m+1}{m}$. When the two jurors arrive, the probability of a right decision gains the first probability and loses the second:

      $$\begin{align*} &M_{2m+3}-M_{2m+1} \\ &= \binom{2m+1}{m}p^{m+1}q^{m+1}(p-q) \end{align*}$$

      Finally, $p-q=p-(1-p)=2p-1$. **We obtain the required relation.**

3.
   a. We take ~m=1~ in the relation, with ~p=0.6~, ~q=0.4~ and ~pq=0.24~:

      $$\begin{align*} M_5 &= M_3+\binom{3}{1}\times0.24^2\times0.2 \\ &= 0.648+0.03456 \\ &= 0.68256 \end{align*}$$

      We do find $M_5$ again. We then take ~m=2~:

      $$\begin{align*} M_7 &= M_5+\binom{5}{2}\times0.24^3\times0.2 \\ &= 0.68256+0.027648 \\ &= 0.710208 \end{align*}$$

      **So $M_7=0.710208$.**
   b. The number $\binom{2m+1}{m}p^{m+1}q^{m+1}$ is strictly positive. So the difference $M_{2m+3}-M_{2m+1}$ has the sign of ~2p-1~.

      **If $p>\dfrac{1}{2}$, adding two jurors always makes the decision more reliable. If $p<\dfrac{1}{2}$, it always makes it less reliable. If $p=\dfrac{1}{2}$, it changes nothing: $M_n=\dfrac{1}{2}$ whatever ~n~ is.**
   c. With ~p=0.4~, we have ~pq=0.24~ and ~2p-1=-0.2~:

      $$\begin{align*} M_3 &= 0.4+1\times0.24\times(-0.2)=0.352 \\ M_5 &= 0.352+3\times0.24^2\times(-0.2) \\ &= 0.31744 \end{align*}$$

      For ~51~ jurors, the calculator gives $M_{51}=P(X_{51}\geqslant 26)\approx 0.0735$, where $X_{51}$ follows the distribution $\mathcal{B}(51\,;0.4)$. **When each juror is wrong more than half the time, a large jury is almost always wrong**: it would be better to ask a single juror.

4.
   a. The relation of question 2) c) gives $d_m$, and $d_{m+1}$ when we replace ~m~ with ~m+1~. Since $p>\dfrac{1}{2}$, $d_m$ is not zero, and we can calculate the quotient:

      $$\dfrac{d_{m+1}}{d_m}=\dfrac{\binom{2m+3}{m+1}}{\binom{2m+1}{m}}\times pq$$

      We write the coefficients with factorials:

      $$\begin{align*} \binom{2m+3}{m+1} &= \dfrac{(2m+3)!}{(m+1)!\,(m+2)!} \\ \binom{2m+1}{m} &= \dfrac{(2m+1)!}{m!\,(m+1)!} \end{align*}$$

      Their quotient is:

      $$\dfrac{(2m+3)(2m+2)}{(m+1)(m+2)}=\dfrac{2(2m+3)}{m+2}$$

      **So $d_{m+1}=\dfrac{2(2m+3)}{m+2}\times pq\times d_m$.**
   b. At the start, ~m=0~: the jury has only one juror, $M_1=p$ and $d_0=pq(2p-1)$. At each step, we add two jurors, then we prepare the next difference. At the end, the jury has ~2m+1~ jurors:

      ```python
      def jury(p, target):
          q = 1 - p
          m = 0
          M = p
          d = p * q * (2*p - 1)
          while M < target:
              M = M + d
              d = d*p*q * 2*(2*m + 3) / (m + 2)
              m = m + 1
          return 2*m + 1
      ```

      Since $p>\dfrac{1}{2}$, the limit of $M_n$ is ~1~: the loop stops in the end if `target` is strictly less than ~1~.
   c. We call the function for the two values of ~p~:

      ```python
      print(jury(0.6, 0.95), jury(0.51, 0.95))
      ```

      The program displays `67 6763`. **We need ~67~ jurors if ~p=0.6~, and $6\,763$ jurors if ~p=0.51~.** For ~p=0.6~, $M_{65}\approx 0.9490$ and $M_{67}\approx 0.9515$. When each person does only slightly better than chance, a crowd is needed to be almost certain of the decision.

5.
   a. The majority finds the right answer in two cases: the expert is right and the other two are not both wrong, or the expert is wrong and the other two are right. The answers are independent:

      $$\begin{align*} &0.9\times(1-0.4^2)+0.1\times0.6^2 \\ &= 0.756+0.036 \\ &= 0.792 \end{align*}$$

      Now ~0.792<0.9~. **It is better to follow the expert alone.** The result of question 3) b) assumes that they all have the same probability of finding the right answer.
   b. The decision is right exactly when the first juror is right: **$M_n=p$ whatever ~n~ is**. The answers are no longer **independent**: a jury in which everyone copies is no better than a single juror.
