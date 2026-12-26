A quantity increases by ~1~% at each step. Does it eventually exceed any number? An inequality named after Jacob Bernoulli gives the answer, and yields the limit of all the sequences $(q^n)$.

1. Bernoulli's inequality. Let ~x~ be a real number such that ~x> -1~. We want to prove by induction that, for every natural number ~n~, ~(1+x)^n>=1+n x~.
   a. Check the inequality for ~n=0~.
   b. Let ~n~ be a natural number such that ~(1+x)^n>=1+n x~. Show that ~(1+x)^{n+1}>=(1+n x)(1+x)~. Where is the assumption ~x> -1~ used?
   c. Expand ~(1+n x)(1+x)~, then conclude.
2. The case ~q>1~. Let ~x=q-1~.
   a. Show that, for every natural number ~n~, ~q^n>=1+n x~.
   b. Deduce the limit of the sequence $(q^n)$.
3. The case ~-1<q<=1~.
   a. Suppose that ~0<q<1~. By applying question 2) to the number $\dfrac{1}{q}$, find the limit of $(q^n)$.
   b. Suppose that ~-1<q<0~. Justify that, for every natural number ~n~, $-\left|q\right|^n\leqslant q^n\leqslant\left|q\right|^n$. Deduce the limit of $(q^n)$.
   c. What can be said about the sequence $(q^n)$ if ~q=0~? if ~q=1~?
4. The case ~q<=-1~.
   a. Suppose that ~q=-1~. What are the terms of even rank equal to? those of odd rank? Does the sequence $(q^n)$ have a limit?
   b. Suppose that ~q< -1~. For every natural number ~p~, we have $q^{2p}=\left(q^2\right)^p$ and $q^{2p+1}=q\times\left(q^2\right)^p$. Deduce the limits of the sequences $\left(q^{2p}\right)$ and $\left(q^{2p+1}\right)$. Does the sequence $(q^n)$ have a limit?
5. Summarise in a table the behaviour of the sequence $(q^n)$ according to the value of the real number ~q~.
6. A quantity is equal to ~1~ at the start and increases by ~1~% at each step: after ~n~ steps, it is equal to $1.01^n$.
   a. According to Bernoulli's inequality, from which rank onwards can we be certain that $1.01^n>1000$?
   b. Write a Python program that prints the first integer ~n~ such that $1.01^n>1000$.
   c. Compare the two results. What is Bernoulli's inequality useful for, and what does it not tell us?
