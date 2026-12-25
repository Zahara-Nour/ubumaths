We draw balls from an urn without putting them back, we fish in a lake: how many objects of a certain kind do we get? We will find the distribution of this number, then use it to estimate how many trout live in a lake.

**The model.** An urn contains ~N~ balls, of which ~R~ are red, with $1\leqslant R\leqslant N$. We draw ~n~ balls without replacement, with $1\leqslant n\leqslant N$, and let ~X~ be the number of red balls obtained. We can draw the ~n~ balls all at once, or one by one without putting them back: it comes to the same thing. Indeed, one by one, each set of ~n~ balls can come out in ~n!~ orders, all equally likely. In both cases, all the sets of ~n~ balls therefore have the same probability.

**A convention.** For natural numbers ~a~ and ~b~ such that ~b>a~, we let $\binom{a}{b}=0$: we cannot choose ~b~ objects from ~a~.

1. **The distribution.** Prove that, for every integer ~k~ from ~0~ to ~n~:

   $$P(X=k)=\dfrac{\binom{R}{k}\times\binom{N-R}{n-k}}{\binom{N}{n}}$$

   We say that ~X~ follows the **hypergeometric distribution** with parameters ~N~, ~R~ and ~n~. Give this distribution for ~N=10~, ~R=4~ and ~n=3~. Compare it with the distribution of the number ~Y~ of red balls when we draw ~3~ balls **with** replacement from the same urn, and explain why ~X~ does not follow a binomial distribution. What happens for ~N=1000~, ~R=400~ and ~n=3~?
2. **The expected value.** Suppose that $N\geqslant2$. Prove that, for integers ~a~ and ~b~ greater than or equal to ~1~:

   $$b\times\binom{a}{b}=a\times\binom{a-1}{b-1}$$

   Deduce that $E(X)=\dfrac{nR}{N}$. You may transform $k\times P(X=k)$ for $k\geqslant1$, and recognise in it a probability for a second urn: the one from which one red ball has been removed and from which we draw ~n-1~ balls without replacement.
3. **The lake.** A lake contains ~N~ trout, and ~N~ is unknown. We catch ~50~ of them, mark them and release them. A few days later, we catch ~40~: ~7~ of them are marked. We assume that the population has not changed and that all the sets of ~40~ trout had the same probability of being caught. For $N\geqslant83$, let $L(N)$ be the probability of getting exactly ~7~ marked trout out of ~40~ when the lake contains ~N~ trout. To estimate ~N~, we choose the value that makes this result most likely, that is the one for which $L(N)$ is greatest. Find this value by comparing the quotient $\dfrac{L(N)}{L(N-1)}$ with ~1~ for $N\geqslant84$. Is it consistent with the proportion of marked trout in the second catch? Calculate $L(200)$, $L(285)$ and $L(400)$ with a calculator, and say whether the estimate is precise.
