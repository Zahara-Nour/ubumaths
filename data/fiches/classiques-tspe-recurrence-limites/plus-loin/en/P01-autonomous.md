Two sequences move towards each other, one going up, the other going down. Must they have a common limit?

**Definition.** Two sequences ~(u_n)~ and ~(v_n)~ are **adjacent** when the sequence ~(u_n)~ is increasing, the sequence ~(v_n)~ is decreasing and $\lim\limits_{n \to +\infty} (v_n-u_n)=0$.

For example, the sequences with general terms $-\dfrac{1}{n}$ and $\dfrac{1}{n}$, for ~n>=1~, are adjacent: the first is increasing, the second is decreasing and their gap $\dfrac{2}{n}$ has limit ~0~.

1. For practice: prove that the sequences with general terms $a_n=1-\dfrac{1}{n}$ and $b_n=1+\dfrac{1}{n^2}$, for ~n>=1~, are adjacent.
2. Let ~(u_n)~ and ~(v_n)~ be two adjacent sequences, defined from ~n=0~ onwards. Prove the **adjacent sequences theorem**: the two sequences converge to the same limit $\ell$ and, for every natural number ~n~:

   $$u_n\leqslant\ell\leqslant v_n$$

   You may start by proving that $u_n\leqslant v_n$ for every ~n~, using proof by contradiction.
3. Let ~(w_n)~ be a decreasing sequence with limit ~0~, whose terms are all strictly positive. For every natural number ~n~, let:

   $$T_n=w_0-w_1+w_2-\ldots+(-1)^nw_n$$

   We **assume** that, if the even-index terms ~T_{2n}~ and the odd-index terms ~T_{2n+1}~ have the same limit, then the whole sequence ~(T_n)~ converges to that limit. Prove that the sequence ~(T_n)~ converges and that its limit ~t~ satisfies, for every natural number ~n~:

   $$|T_n-t|\leqslant w_{n+1}$$

4. We assume that, for $w_n=\dfrac{1}{2n+1}$, the limit is $t=\dfrac{\pi}{4}$:

   $$1-\dfrac{1}{3}+\dfrac{1}{5}-\dfrac{1}{7}+\ldots=\dfrac{\pi}{4}$$

   Find a number of terms that guarantees an approximate value of $\pi$ to within ~0.01~, then work it out with a Python program.
