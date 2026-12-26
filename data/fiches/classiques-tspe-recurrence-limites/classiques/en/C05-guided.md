The Fibonacci sequence is defined by ~F_1=1~, ~F_2=1~ and, for every integer ~n>=1~, ~F_{n+2}=F_{n+1}+F_n~. We study the quotients of two consecutive terms. For every integer ~n>=1~, let:

$$q_n=\dfrac{F_{n+1}}{F_n}$$

1. The quotients.
   a. Calculate ~q_1~, ~q_2~, ~q_3~, ~q_4~ and ~q_5~.
   b. Prove by induction that, for every integer ~n>=1~, the numbers ~F_n~ and ~F_{n+1}~ are strictly positive. This justifies that ~q_n~ exists.
   c. Show that the sequence ~(F_n)~ is increasing. Deduce that, for every integer ~n>=1~, $q_n\geqslant1$.
2. Only one possible limit.
   a. Show that, for every integer ~n>=1~, $q_{n+1}=1+\dfrac{1}{q_n}$.
   b. Suppose that the sequence ~(q_n)~ converges to a real number $\ell$. Show that $\ell\geqslant1$, then that $\ell^2=\ell+1$.
   c. Deduce that $\ell=\dfrac{1+\sqrt{5}}{2}$. This number is called the **golden ratio**; it is denoted by $\Phi$.
   d. Have we proved that the sequence ~(q_n)~ converges?
3. Convergence.
   a. Justify that $\Phi=1+\dfrac{1}{\Phi}$. Deduce that, for every integer ~n>=1~:

      $$q_{n+1}-\Phi=\dfrac{\Phi-q_n}{\Phi\times q_n}$$

   b. Deduce that, for every integer ~n>=1~, $\left|q_{n+1}-\Phi\right|\leqslant\dfrac{1}{\Phi}\times\left|q_n-\Phi\right|$.
   c. Check that $\left|q_1-\Phi\right|=\dfrac{1}{\Phi}$. Prove by induction that, for every integer ~n>=1~:

      $$\left|q_n-\Phi\right|\leqslant\left(\dfrac{1}{\Phi}\right)^n$$

   d. Conclude.
4. On either side.
   a. Using question 3) a), show that $\Phi$ always lies strictly between two consecutive quotients.
   b. Calculate ~q_9~ and ~q_{10}~ as fractions. Deduce bounds for $\Phi$ and the width of the interval obtained.
5. A precision of $10^{-6}$.
   a. Using a calculator and question 3) c), find a rank from which we can be certain that ~q_n~ is an approximate value of $\Phi$ to within $10^{-6}$.
   b. Write a Python program that prints the first integer ~n~ such that $\left|q_n-\Phi\right|\leqslant10^{-6}$. Compare with the previous question.
