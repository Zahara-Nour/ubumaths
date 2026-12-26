In class, we accept without proof that a random variable that follows the geometric distribution with parameter ~p~ has expected value $\dfrac{1}{p}$. We are going to prove it, then study another wait.

Throughout the exercise, ~p~ is a real number such that ~0<p<1~, and ~q=1-p~. We repeat a trial in an identical and independent way; each time, the probability of success is ~p~. Let ~X~ be the position of the first success: ~X~ follows the geometric distribution with parameter ~p~, written $\mathcal{G}(p)$. So, for every integer $k\geqslant1$, we have $P(X=k)=q^{k-1}p$.

**A mean with infinitely many values.** When a random variable has a finite number of values, its expected value is the sum of the products “value × probability”. But ~X~ can take all the values ~1~, ~2~, ~3~, …: we cannot add infinitely many numbers. So we stop at the value ~n~, then we look at what happens to the sum as ~n~ grows. For every integer $n\geqslant1$, let:

$$S_n=1\times P(X=1)+2\times P(X=2)+\ldots+n\times P(X=n)$$

**Definition.** If the sequence ~(S_n)~ has a finite limit, this limit is the **expected value** of ~X~, written $E(X)$. Otherwise, we say that ~X~ has no finite expected value. The definition is the same for every random variable whose values are strictly positive integers.

This definition extends the one we already know. For example, if the only possible values are ~1~, ~2~ and ~3~, the sums stop changing from ~n=3~ onwards: their limit is the usual expected value.

1. **A formula for ~S_n~.** For every integer $n\geqslant1$, let $U_n=1+2q+3q^2+\ldots+nq^{n-1}$. By comparing ~U_n~ and ~qU_n~, prove that:

   $$S_n=\dfrac{1-q^n}{p}-nq^n$$

   Check this formula by calculating ~S_4~ in two ways for $p=\dfrac{1}{2}$.
2. **The limit of ~(S_n)~.** In the product ~nq^n~, the factor ~n~ tends to $+\infty$ and the factor ~q^n~ tends to ~0~: the rules for limits do not give the answer. Let $r=\sqrt{q}$. Compare ~nr^n~ with the sum $1+r+r^2+\ldots+r^{n-1}$, then deduce the limit of ~nq^n~. Conclude about the expected value of ~X~.
3. **A second idea: looking at the first trial.** Suppose that ~X~ has a finite expected value, called ~m~: it is the mean number of trials needed. The first trial leaves two cases. If it is a success, we stop. If it is a failure, one trial has been made and everything starts again as at the beginning, because the trials are independent. We accept that ~m~ is the average of the mean numbers of trials in these two cases, each multiplied by the probability of the case. Write an equation satisfied by ~m~ and solve it. Is this argument enough, on its own, to prove that ~X~ has an expected value?
4. **Another wait.** An urn contains one red ball and one black ball. We draw a ball at random. If it is red, we stop. If it is black, we put it back in the urn, add another black ball, then start again. Let ~Y~ be the number of draws made.
   a. For every integer $k\geqslant1$, calculate $P(Y>k)$, then $P(Y=k)$. Are we almost certain to draw the red ball in the end?
   b. Does the random variable ~Y~ have a finite expected value? A possible method: for an integer $k\geqslant1$, find a lower bound for the sum $\dfrac{1}{k+1}+\dfrac{1}{k+2}+\ldots+\dfrac{1}{2k}$.
