In Texas, a **grand jury** of citizens decides whether an accused person should stand trial. In Hidalgo County, ~79.1~% of the inhabitants are Mexican-American; yet, among the ~870~ people summoned for grand juries over ~11~ years, ~339~ were Mexican-American. A defendant, Rodrigo Partida, challenges the composition of the grand jury. In 1977, in the case of Castaneda v. Partida, the Supreme Court of the United States uses the binomial distribution.

The people summoned were not drawn at random. We ask whether the result looks like that of a random draw.

1. The model. We choose ~870~ people at random among the inhabitants of the county. Let ~X~ be the number of Mexican-American people among them.
   a. There are very many inhabitants. Explain why we can accept that ~X~ follows a binomial distribution, and give its parameters.
   b. Calculate $E(X)$ and $\sigma(X)$. Interpret $E(X)$.
   c. What is the observed frequency of Mexican-American people among the people summoned? How many standard deviations away from $E(X)$ is the value ~339~?
2. The decision. Let ~a~ be the smallest integer such that $P(X\leqslant a)>0.025$ and ~b~ the smallest integer such that $P(X\leqslant b)\geqslant0.975$. Then $P(a\leqslant X\leqslant b)\geqslant0.95$. If the observed value is outside $[a\,;b]$, we reject the model, with a risk of at most about ~5~% of being wrong when it is true. If it is inside, we do not reject it, which does not prove that it is true.
   a. With a calculator or software, find ~a~ and ~b~. What do we decide?
   b. We want a risk of at most about ~0.1~%. We replace ~0.025~ with ~0.0005~ and ~0.975~ with ~0.9995~. Does the decision change?
3. A probability that the calculator displays as ~0~.
   a. The calculator displays $P(X\leqslant339)=0$. Is this event impossible? You may calculate $P(X=0)$ without giving an approximate value.
   b. Python calculates with exact integers, as large as we like, and `comb(870, k)` gives the binomial coefficient $\binom{870}{k}$. Explain why, after the `for` loop, we have $P(X\leqslant339)=\dfrac{N}{1000^{870}}$.

      ```python
      from math import comb

      N = 0
      for k in range(340):
          c = comb(870, k)
          N = N + c * 791**k * 209**(870 - k)

      m = 0
      while N * 10**(m + 1) <= 1000**870:
          m = m + 1
      print(m)
      ```

   c. The program displays `144`. What does this number represent? Deduce an upper bound for $P(X\leqslant339)$. The Court wrote that this probability was less than one chance in $10^{140}$: is this correct?
4. Size matters. We now choose at random a single grand jury of ~12~ people. Let ~Y~ be the number of Mexican-American people among them: ~Y~ follows the distribution $\mathcal{B}(12\,;0.791)$.
   a. Calculate $E(Y)$. With a calculator, find the interval given by the rule of question 2), applied to ~Y~.
   b. What do we decide if the jury has ~7~ Mexican-American people? And if it has ~5~?
   c. We keep the same proportion, ~40~%. Calculate the probability of having at most ~2~ Mexican-American people out of ~5~ chosen at random, then at most ~4~ out of ~10~, then at most ~8~ out of ~20~. Comment.
5. What if ~79.1~% was not the right proportion? To be a juror, a person had to meet conditions: citizenship, age, being able to read and write. The proportion ~p~ of Mexican-American people among the eligible people could therefore be lower. We now assume that ~X~ follows the distribution $\mathcal{B}(870\,;p)$.
   a. The Court also considered the case ~p=0.65~. How many standard deviations away from the expected value is ~339~ then? Next, use the rule of question 2) again with ~p=0.5~.
   b. With software, apply the rule for ~p=0.42~, then for ~p=0.43~. To the nearest hundredth, what is the largest value of ~p~ for which chance can explain the value ~339~?
   c. What do these calculations allow us to rule out? What do they not tell us?
