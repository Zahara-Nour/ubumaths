In 1710, John Arbuthnot, physician to Queen Anne of England, studies the christening records of London from 1629 to 1710. During these ~82~ years, more boys than girls are recorded every year. Is this due to chance? We treat christenings as births.

1. The "heads or tails" model. We assume that each birth gives a boy with probability $\dfrac{1}{2}$, independently of the others. A year is called **male** if strictly more boys than girls are born. We write ~r~ for the probability that a year is male.
   a. Explain why "more boys than girls" and "more girls than boys" have the same probability. Deduce that $r\leqslant\dfrac{1}{2}$.
   b. We assume that ~r~ is the same every year and that the years are independent. Let ~S~ be the number of male years among the ~82~. Justify that ~S~ follows a binomial distribution, then show that $P(S=82)\leqslant\left(\dfrac{1}{2}\right)^{82}$. Give an approximate value of this number.
   c. We toss a fair coin ~82~ times per second, for $10^{18}$ seconds. This is more than the age of the Universe, about $4\times10^{17}$ seconds. How many of these seconds, on average, give ~82~ heads? Comment.
2. The decision rule. We take $r=\dfrac{1}{2}$, the value most favourable to the model: ~S~ follows the distribution $\mathcal{B}\left(82\,;\dfrac{1}{2}\right)$. Let ~a~ be the smallest integer such that $P(S\leqslant a)>0.025$ and ~b~ the smallest integer such that $P(S\leqslant b)\geqslant0.975$. Then $P(a\leqslant S\leqslant b)\geqslant0.95$. If the observed value is outside $[a\,;b]$, we reject the model, with a risk of at most about ~5~% of being wrong when it is true. If it is inside, we do not reject it, which does not prove that it is true.
   a. Calculate $E(S)$ and $\sigma(S)$. How many standard deviations away from $E(S)$ is the observed value, ~82~?
   b. With a calculator, find ~a~ and ~b~. What do we decide?
   c. Is a single year enough? In 1629, $5\,218$ boys and $4\,683$ girls are recorded. Let ~G~ be the number of boys among the births of that year, in the "heads or tails" model. Give the distribution of ~G~, calculate $E(G)$ and $\sigma(G)$, then apply the same rule to ~G~ using software.
3. What should replace this model? Arbuthnot concludes that Providence watches over the balance of the sexes. In the 18th century, an image was put forward against him, reported by Abraham de Moivre: each birth is the roll of a fair die with ~35~ faces, ~18~ white (boy) and ~17~ black (girl). We assume that there are $14\,000$ independent births per year, and we write ~X~ for the number of boys in a year.
   a. Give the distribution of ~X~. Calculate $E(X)$ and $\sigma(X)$.
   b. Software gives $P(X\leqslant7\,000)\approx0.00037$. With this model, calculate the probability ~r~ that a year is male, then the probability that all ~82~ years are. Comment.
   c. Does rejecting the "heads or tails" model prove Arbuthnot's conclusion?
4. In a maternity hospital. Today, the proportion of boys at birth is close to ~0.512~. Let ~Y~ be the number of boys among ~n~ independent births, where ~n~ is **even**: ~Y~ follows the distribution $\mathcal{B}(n\,;0.512)$.
   a. A maternity hospital has ~20~ births in a week. With a calculator, find the probability that more boys than girls are born there, as many boys as girls, then more girls than boys. Comment.
   b. Complete the following function: it returns the probability that more boys than girls are born, when each birth gives a boy with probability `p`. The instruction `comb(n, k)` gives the binomial coefficient $\binom{n}{k}$, and `n // 2` gives half of the even integer `n`. Run it for ~n=20~, then for ~n=200~.

      ```python
      from math import comb

      def majority(n, p):
          s = 0
          for k in range(........., n + 1):
              c = comb(n, k)
              s = s + c * p**k * (1 - p)**(n - k)
          return .........
      ```

   c. For very large values of ~n~, this program no longer works: its numbers become too large. Software gives about ~0.853~ for $n=2\,000$ and ~0.998~ for $n=14\,000$. Gather the four results in a table. Why do we notice nothing in a maternity hospital?
5. How many boys are born for every ~100~ girls when the proportion of boys is ~0.512~? Same question for London, where a total of $484\,382$ boys and $453\,841$ girls were recorded from 1629 to 1710.
