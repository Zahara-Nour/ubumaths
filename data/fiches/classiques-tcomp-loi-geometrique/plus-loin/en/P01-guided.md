In class, we accept without proof that a random variable that follows the geometric distribution with parameter ~p~ has expected value $\dfrac{1}{p}$. We are going to prove it, then study another wait.

Throughout the exercise, ~p~ is a real number such that ~0<p<1~, and ~q=1-p~. We repeat a trial in an identical and independent way; each time, the probability of success is ~p~. Let ~X~ be the position of the first success: ~X~ follows the geometric distribution with parameter ~p~, written $\mathcal{G}(p)$. So, for every integer $k\geqslant1$, we have $P(X=k)=q^{k-1}p$.

**A mean with infinitely many values.** When a random variable has a finite number of values, its expected value is the sum of the products “value × probability”. But ~X~ can take all the values ~1~, ~2~, ~3~, …: we cannot add infinitely many numbers. So we stop at the value ~n~, then we look at what happens to the sum as ~n~ grows. For every integer $n\geqslant1$, let:

$$S_n=1\times P(X=1)+2\times P(X=2)+\ldots+n\times P(X=n)$$

**Definition.** If the sequence ~(S_n)~ has a finite limit, this limit is the **expected value** of ~X~, written $E(X)$. Otherwise, we say that ~X~ has no finite expected value. The definition is the same for every random variable whose values are strictly positive integers.

This definition extends the one we already know. For example, if the only possible values are ~1~, ~2~ and ~3~, the sums stop changing from ~n=3~ onwards: their limit is the usual expected value.

1. **Observing.** In this question, $p=\dfrac{1}{2}$.
   a. Calculate ~S_1~, ~S_2~, ~S_3~ and ~S_4~. Give fractions in their simplest form.
   b. Write a Python function `partial_sum(n, p)` that returns the value of ~S_n~.
   c. With this program or a calculator, give an approximate value of ~S_{10}~ and of ~S_{20}~ (round to the nearest $10^{-4}$). What number does the sequence ~(S_n)~ seem to approach? Is this consistent with the result accepted in class?
2. **A formula for ~S_n~.** We return to the general case. For every integer $n\geqslant1$, let:

   $$U_n=1+2q+3q^2+\ldots+nq^{n-1}$$

   a. Explain why ~S_n=pU_n~.
   b. Write down ~U_4~, then ~qU_4~, and calculate ~U_4-qU_4~. Show in the same way that, for every integer $n\geqslant1$:

      $$U_n-qU_n=1+q+q^2+\ldots+q^{n-1}-nq^n$$

   c. Deduce that:

      $$S_n=\dfrac{1-q^n}{p}-nq^n$$

      Check this formula for $p=\dfrac{1}{2}$ and ~n=4~.
3. **The limit of ~(S_n)~.** In the product ~nq^n~, the factor ~n~ tends to $+\infty$ and the factor ~q^n~ tends to ~0~: the rules for limits do not give the answer. Let $r=\sqrt{q}$.
   a. Explain why ~0<r<1~ and why $nq^n=(nr^n)\times r^n$.
   b. Compare ~r^n~ with each of the ~n~ numbers ~1~, ~r~, ~r^2~, …, $r^{n-1}$. Deduce that:

      $$nr^n\leqslant1+r+r^2+\ldots+r^{n-1}$$

      and then that $nr^n\leqslant\dfrac{1}{1-r}$.
   c. Find a lower bound and an upper bound for ~nq^n~, then determine its limit.
   d. Conclude: does ~X~ have an expected value? If so, what is it?
4. **A second idea: looking at the first trial.** Suppose that ~X~ has a finite expected value, called ~m~: it is the mean number of trials needed. The first trial leaves two cases. If it is a success, we stop. If it is a failure, one trial has been made and everything starts again as at the beginning, because the trials are independent. We accept that ~m~ is the average of the mean numbers of trials in these two cases, each multiplied by the probability of the case.
   a. In each case, give the mean number of trials made in total. Deduce that:

      $$m=p\times1+q\times(1+m)$$

   b. Solve this equation for the unknown ~m~.
   c. This argument is very short. Is it enough, on its own, to prove that ~X~ has an expected value?
5. **Another wait.** An urn contains one red ball and one black ball. We draw a ball at random. If it is red, we stop. If it is black, we put it back in the urn, add another black ball, then start again. Let ~Y~ be the number of draws made.
   a. Suppose that the first draws have given only black balls. What does the urn contain just before the second draw? Before the third? Before draw number ~i~?
   b. Show that, for every integer $k\geqslant1$, $P(Y>k)=\dfrac{1}{k+1}$. What happens to this probability as ~k~ tends to $+\infty$? Interpret.
   c. Show that, for every integer $k\geqslant1$, $P(Y=k)=\dfrac{1}{k(k+1)}$.
6. **The mean number of draws.** To apply the definition to ~Y~, for every integer $n\geqslant1$, let:

   $$T_n=1\times P(Y=1)+2\times P(Y=2)+\ldots+n\times P(Y=n)$$

   a. Show that $T_n=\dfrac{1}{2}+\dfrac{1}{3}+\ldots+\dfrac{1}{n+1}$.
   b. Let ~k~ be an integer, $k\geqslant1$. How many terms are there in the sum $\dfrac{1}{k+1}+\dfrac{1}{k+2}+\ldots+\dfrac{1}{2k}$? Show that this sum is greater than or equal to $\dfrac{1}{2}$.
   c. Deduce that $T_3\geqslant1$, then find lower bounds for ~T_7~ and ~T_{15}~ in the same way.
   d. Does the random variable ~Y~ have a finite expected value?
   e. To calculate the mean number of draws, a student begins with: “Let ~m~ be the expected value of ~Y~.” What should we reply?
