The Fibonacci sequence is defined by ~F_1=1~, ~F_2=1~ and, for every integer ~n>=1~, ~F_{n+2}=F_{n+1}+F_n~. The **golden ratio** is the positive solution of the equation ~x^2=x+1~; it is denoted by $\Phi$. We study the quotients of two consecutive terms. For every integer ~n>=1~, let:

$$q_n=\dfrac{F_{n+1}}{F_n}$$

We accept that all the numbers ~F_n~ are strictly positive.

1. Give the exact value of $\Phi$. Show that, for every integer ~n>=1~, $q_n\geqslant1$ and $q_{n+1}=1+\dfrac{1}{q_n}$. Deduce that, if the sequence ~(q_n)~ converges, then its limit is $\Phi$. Is this enough to state that it converges?
2. Show that, for every integer ~n>=1~, $\left|q_{n+1}-\Phi\right|\leqslant\dfrac{1}{\Phi}\times\left|q_n-\Phi\right|$. Deduce that, for every integer ~n>=1~, $\left|q_n-\Phi\right|\leqslant\left(\dfrac{1}{\Phi}\right)^n$, then conclude.
3. Show that $\Phi$ always lies strictly between two consecutive quotients. Find bounds for $\Phi$ using the fractions ~q_9~ and ~q_{10}~.
4. From which rank onwards does question 2) guarantee that ~q_n~ is an approximate value of $\Phi$ to within $10^{-6}$? Use a Python program to find the first rank at which this precision is reached, then compare.
