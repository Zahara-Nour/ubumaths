Does a large jury decide better than a small one? In 1785, Condorcet answers with a calculation.

A jury has ~n~ jurors, where ~n~ is **odd**. Only one of the two possible answers, "guilty" or "innocent", is the right one. Each juror finds it with the same probability ~p~ (~0<p<1~), independently of the others, and the jury follows the majority. Let ~q=1-p~, and let $M_n$ be the probability that the jury's decision is right.

1. A jury has ~2m+1~ jurors, where ~m~ is a natural number. Two jurors are added. In which cases does the decision change? Deduce that:

   $$M_{2m+3}-M_{2m+1}=\binom{2m+1}{m}p^{m+1}q^{m+1}(2p-1)$$

2. Depending on the value of ~p~, what happens to the probability of a right decision when jurors are added? Calculate $M_1$, $M_3$ and $M_5$ for ~p=0.6~, then for ~p=0.4~.
3. Three people decide by majority, independently. An expert finds the right answer with probability ~0.9~, the other two with probability ~0.6~. Is it better to follow the majority or the expert alone? Does this contradict question 2)?
4. In a jury of ~n~ jurors, they all copy the first juror's answer. What is $M_n$? Which assumption no longer holds?
