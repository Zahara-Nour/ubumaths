Does a large jury decide better than a small one? In 1785, Condorcet answers with a calculation.

A jury has ~n~ jurors, where ~n~ is **odd**. Only one of the two possible answers, "guilty" or "innocent", is the right one. Each juror finds it with the same probability ~p~ (~0<p<1~), independently of the others, and the jury follows the majority. Let ~q=1-p~. Let $X_n$ be the number of jurors who find the right answer, and $M_n$ the probability that the jury's decision is right.

1. First calculations. We take ~p=0.6~.
   a. Explain why $X_3$ follows a binomial distribution and give its parameters.
   b. Calculate $M_1$, $M_3$ and $M_5$. What can we conjecture?
2. Adding two jurors. Let ~m~ be a natural number. A jury has ~2m+1~ jurors: at least ~m+1~ votes are needed for a majority. Two new jurors arrive: at least ~m+2~ votes are now needed.
   a. Show that the decision, wrong before the new jurors arrive, becomes right exactly when $X_{2m+1}=m$ and both new jurors find the right answer.
   b. In which case does the decision, right before they arrive, become wrong?
   c. Calculate the probabilities of these two events. Deduce that:

      $$M_{2m+3}-M_{2m+1}=\binom{2m+1}{m}p^{m+1}q^{m+1}(2p-1)$$

3. Consequences.
   a. For ~p=0.6~, find $M_5$ again from $M_3$, then calculate $M_7$.
   b. Depending on the value of ~p~, does the decision become more reliable or less reliable when two jurors are added?
   c. We take ~p=0.4~. Calculate $M_3$ and $M_5$, then $M_{51}$ with a calculator. Comment.
4. How large a jury? We now assume that $p>\dfrac{1}{2}$. We accept without proof that the limit of $M_n$ is then ~1~ as ~n~ tends to $+\infty$. For every natural number ~m~, let $d_m=M_{2m+3}-M_{2m+1}$.
   a. Show that $d_{m+1}=\dfrac{2(2m+3)}{m+2}\times pq\times d_m$.
   b. Complete the following function, which returns the smallest odd number of jurors for which $M_n$ reaches `target`.

      ```python
      def jury(p, target):
          q = 1 - p
          m = 0
          M = p
          d = p * q * (2*p - 1)
          while M < target:
              M = .........
              d = .........
              m = m + 1
          return .........
      ```

   c. How many jurors are needed for the decision to be right with a probability of at least ~0.95~ if ~p=0.6~? And if ~p=0.51~?
5. The limits of the model.
   a. Three people decide by majority, independently. An expert finds the right answer with probability ~0.9~, the other two with probability ~0.6~. Is it better to follow the majority or the expert alone?
   b. In a jury of ~n~ jurors, they all copy the first juror's answer. What is $M_n$? Which assumption no longer holds?
