In tennis, a match is played as the best of three sets (the first player to win ~2~ sets wins the match: this is the short format, with at most ~3~ sets) or as the best of five sets (the long format: three sets to win, with at most ~5~ sets). Which format favours the better player, and by how much?

Two players, A and B, play against each other. A wins each set with probability ~p~, where ~0<p<1~, independently of the other sets. Let ~q=1-p~: this is the probability that B wins a set.

1. The short format. We imagine that the ~3~ sets are always played, even if the match is already over after ~2~ sets. Let ~X~ be the number of sets won by A out of these ~3~ sets.
   a. Explain why A wins the match exactly when $X\geqslant 2$.
   b. Explain why ~X~ follows a binomial distribution and give its parameters.
   c. Let ~f(p)~ be the probability that A wins the match in the short format. Show that ~f(p)=3p^2-2p^3~.
2. The long format. In the same way, we imagine that the ~5~ sets are always played, and we let ~Y~ be the number of sets won by A out of these ~5~ sets.
   a. Let ~g(p)~ be the probability that A wins the match in the long format. Show that ~g(p)=10p^3-15p^4+6p^5~.
   b. Calculate ~f(p)~ and ~g(p)~ for ~p=0.5~, then for ~p=0.6~. Comment.
3. Comparing the two formats. Let ~h(p)=g(p)-f(p)~.
   a. Check that $h(p)=3p^2(1-p)^2(2p-1)$.
   b. Deduce, depending on the value of ~p~, which player the long format favours.
4. The greatest advantage. We study the function ~h~ on $\left[\dfrac{1}{2}\,;1\right]$.
   a. Show that $h'(p)=6p(1-p)(-5p^2+5p-1)$.
   b. Deduce that ~h~ reaches its maximum at a single number $p_0$, which should be found.
   c. Show that $p_0(1-p_0)=\dfrac{1}{5}$, then calculate $h(p_0)$. Conclude.
5. The length of the match. We take ~p=0.6~, and we count only the sets that are really played: ~S~ in the short format, ~T~ in the long format.
   a. Find the probability distribution of ~S~, then calculate $E(S)$.
   b. Show that $P(T=3)=0.28$ and that $P(T=4)=0.3744$. Note that, if the match lasts ~4~ sets, the winner has won the fourth set and two of the first three.
   c. Calculate $P(T=5)$ and $E(T)$. Comment.
6. Even more sets. Let ~m~ be an integer, $m\geqslant 1$. A match in which ~m~ sets are needed to win has at most ~2m-1~ sets. Write a Python program that gives the smallest ~m~ for which A wins the match with a probability of at least ~0.95~. Use it for ~p=0.6~, then for ~p=0.55~. After `from math import comb`, the instruction `comb(n, k)` gives the binomial coefficient $\binom{n}{k}$.
