The **proper divisors** of a natural number are its positive divisors other than itself. A number is **perfect** if it is equal to the sum of its proper divisors. For example, the proper divisors of ~6~ are ~1~, ~2~ and ~3~, and ~1+2+3=6~: ~6~ is perfect. The mathematicians of ancient Greece were already interested in these numbers.

1. First trials.
   a. Show that ~28~ is perfect.
   b. A number is **abundant** if the sum of its proper divisors is greater than the number, and **deficient** if it is smaller. Classify ~8~ and ~12~.
   c. Can a prime number be perfect?
2. Adding powers of ~2~. Recall that $2^0=1$. For a natural number ~k~, let $S=1+2+4+\ldots+2^k$ be the sum of the powers of ~2~ from ~1~ to ~2^k~.
   a. Work out ~S~ for ~k=3~, then for ~k=4~.
   b. Write ~2S~ as a sum of powers of ~2~. By working out ~2S-S~, show that ~S=2^{k+1}-1~.
   c. We assume that the divisors of ~2^k~ are ~1~, ~2~, ~4~, and so on up to ~2^k~. Show that a power of ~2~ is never perfect.
3. Euclid's rule. Let ~k~ be an integer with ~k>=1~, and let ~p=2^{k+1}-1~. Euclid proved the following: **if ~p~ is prime, then ~n=2^k*p~ is perfect**.
   a. Work out ~p~ and ~n~ for ~k=1~, ~k=2~ and ~k=4~.
   b. Suppose that ~p~ is prime. We assume that the divisors of ~n~ are, on the one hand, ~1~, ~2~, ~4~, …, ~2^k~ and, on the other hand, ~p~, ~2p~, ~4p~, …, ~2^k*p~. Show that the sum of all these divisors is $(1+2+\ldots+2^k)(1+p)$.
   c. Deduce that this sum is equal to ~2n~, then that ~n~ is perfect.
   d. For ~k=3~, does the rule apply? Is the number ~2^k*p~ perfect in this case?
   e. Study the cases ~k=5~, ~k=6~ and ~k=12~. We assume that ~8191~ is prime. Which new perfect numbers are found?
4. Another way of writing them. Notice that ~6=1+2+3~ and that ~28=1+2+3+4+5+6+7~.
   a. Let $T=1+2+3+\ldots+p$ be the sum of the integers from ~1~ to ~p~. By writing this sum forwards, then backwards, show that $T=\dfrac{p(p+1)}{2}$.
   b. Deduce that every number ~n~ given by Euclid's rule is the sum of the integers from ~1~ to ~p~.
5. In Python, `range(1, n)` goes through the integers from `1` to `n - 1`, and `n % d` gives the remainder when `n` is divided by `d`. The following program must print all the perfect numbers up to `1000`.

   ```python
   def somme_diviseurs(n):
       s = 0
       for d in range(1, n):
           if ...... :
               s = ......
       return s


   for n in range(2, 1001):
       if ...... :
           print(n)
   ```

   a. Fill in the dots.
   b. Run this program on a computer. What does it print?
6. Two different numbers are **amicable** if each of them is equal to the sum of the proper divisors of the other. Show that ~220~ and ~284~ are amicable.
