Euclid's idea: from any finite list of prime numbers, we build an integer whose prime divisors are not in the list.

1. Let ~d~ be the smallest divisor of ~n~ strictly greater than ~1~. For example, for ~n=15~, ~d=3~.

   Suppose that ~d~ is not prime. Then it has a divisor ~q~ such that ~1<q<d~. There are integers ~s~ and ~t~ such that ~n=d*s~ and ~d=q*t~. So ~n=q*t*s~: ~q~ is a divisor of ~n~.

   Hence ~q~ is a divisor of ~n~ strictly greater than ~1~ and smaller than ~d~. This is impossible, since ~d~ is the smallest one. **So ~d~ is prime.** In particular, every integer greater than or equal to ~2~ has a prime divisor.

2. Suppose that there are only finitely many prime numbers. Let ~P~ be their product and let ~N=P+1~.

   Since ~N>=2~, it has a prime divisor ~p~, by question 1). This number ~p~ is one of the factors of ~P~, since ~P~ is the product of all the prime numbers. So ~p~ divides ~P~ and ~N~.

   Then there are two integers ~a~ and ~b~ such that ~N=p*a~ and ~P=p*b~. So ~1=N-P=p(a-b)~: ~p~ divides ~1~. This is impossible, since ~p>=2~.

   **So there are infinitely many prime numbers.**

3. The number ~2~ is a factor of ~A~, so ~A~ is a multiple of ~2~. Then ~A+2~ is the sum of two multiples of ~2~: it is a multiple of ~2~ greater than ~2~, so it is not prime. In the same way, ~A+3~ is a multiple of ~3~ greater than ~3~: it is not prime.

   More generally, let ~k~ be an integer between ~2~ and ~101~. It is one of the factors of ~A~: there is an integer ~c~ such that ~A=k*c~. So ~A+k=k(c+1)~ is a multiple of ~k~, and ~A+k>k~. Since ~k>=2~, the number ~A+k~ is not prime.

   **The ~100~ integers from ~A+2~ to ~A+101~ are consecutive, and none of them is prime.** Yet there is always a prime number further on, by question 2).

4.
   a. Let ~4m+1~ and ~4r+1~ be two numbers of this form. We expand their product:

      $$\begin{align*} (4m+1)(4r+1) &= 16mr+4m+4r+1 \\ &= 4(4mr+m+r)+1 \end{align*}$$

      Since ~4mr+m+r~ is a natural number, **the product is again a multiple of ~4~, plus ~1~**.

   b. Suppose that there are only finitely many prime numbers of the form ~4m+3~. Let ~B~ be their product and let ~C=4B-1~. Notice that ~C=4(B-1)+3~.

      **~C~ has a prime divisor of the form ~4m+3~.** Indeed, ~C~ is odd, so its prime factors are odd: each of them is of the form ~4m+1~ or ~4m+3~. If they were all of the form ~4m+1~, their product ~C~ would also be of this form, by question a). Its remainder when divided by ~4~ would be ~1~. But this remainder is ~3~: this is impossible.

      **Contradiction.** Let ~p~ be this prime divisor. It is one of the factors of ~B~, so it divides ~4B~. It also divides ~C~, so it divides ~4B-C=1~. This is impossible, since ~p>=2~.

      **So there are infinitely many prime numbers of the form ~4m+3~.**
