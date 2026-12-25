Euclid's idea: from any finite list of prime numbers, we build an integer whose prime divisors are not in the list.

1.
   a. ~2*3+1=7~, ~2*3*5+1=31~ and ~2*3*5*7+1=211~.

      ~7~ is prime. ~31~ is not a multiple of ~2~, ~3~ or ~5~, and ~7^2=49>31~: it is prime. ~211~ is not a multiple of ~2~, ~3~, ~5~, ~7~, ~11~ or ~13~, and ~17^2=289>211~: it is prime.

   b. We find $2\times3\times5\times7\times11\times13+1=30\,031$. Now $30\,031=59\times509$: this number is not prime. It is a counterexample: **the claim is false**.

2.
   a. For ~n=15~, ~d=3~. For ~n=49~, ~d=7~. For ~n=13~, ~d=13~.
   b. Since ~d~ divides ~n~, there is an integer ~s~ such that ~n=d*s~. Since ~q~ divides ~d~, there is an integer ~t~ such that ~d=q*t~. Then ~n=q*t*s~, and ~t*s~ is an integer: ~q~ is a divisor of ~n~.
   c. ~q~ would be a divisor of ~n~ strictly greater than ~1~ and smaller than ~d~. But ~d~ is the smallest one: this is impossible. So ~d~ is prime.

      We have proved that **every integer greater than or equal to ~2~ has at least one prime divisor**.

3.
   a. ~N=P+1~ is greater than or equal to ~2~. By question 2), it has a prime divisor ~p~. The list contains all the prime numbers, so ~p~ is in the list. Since ~P~ is the product of the numbers in the list, ~p~ is one of its factors: ~p~ divides ~P~.
   b. There are two integers ~a~ and ~b~ such that ~N=p*a~ and ~P=p*b~. So ~N-P=p*a-p*b=p(a-b)~: ~p~ divides ~N-P~. But ~N-P=1~, and the only positive divisor of ~1~ is ~1~. Since ~p>=2~, this is impossible.
   c. By supposing that there are finitely many prime numbers, we reach a contradiction. **So there are infinitely many prime numbers.**

4.
   a. We work step by step:

      - ~2+1=3~, which is prime;
      - ~2*3+1=7~, which is prime;
      - ~2*3*7+1=43~, which is prime.

   b. **First number.** ~2*3*7*43+1=1807~. It is not a multiple of ~2~, ~3~, ~5~, ~7~ or ~11~, and ~1807=13*139~. We keep **~13~**.

      **Second number.** $2\times3\times7\times43\times13+1=23\,479$. We search from ~53~, the first prime number after ~50~: $23\,479=53\times443$. We keep **~53~**.

   c. At each step, the numbers already found all divide their product. If one of them also divided this product plus ~1~, it would divide their difference, which is ~1~: this is impossible, as in question 3) b). **So the number we keep is new.**

      However, the machine does not give the prime numbers in order: ~13~ comes after ~43~, and ~5~ has not appeared yet.

5.
   a. ~120~ is a multiple of ~2~, ~3~, ~4~ and ~5~. The sum of two multiples of the same number is a multiple of that number. So ~122=120+2~ is a multiple of ~2~, ~123=120+3~ of ~3~, ~124=120+4~ of ~4~ and ~125=120+5~ of ~5~. Each of them has a divisor other than ~1~ and itself: none of them is prime.
   b. The integer ~k~ is one of the factors of ~A~: there is an integer ~c~ such that ~A=k*c~. So ~A+k=k*c+k=k(c+1)~: ~A+k~ is a multiple of ~k~.

      Moreover, ~k>=2~ and ~A+k>k~. So ~k~ is a divisor of ~A+k~, other than ~1~ and ~A+k~. **~A+k~ is not prime.**

   c. The numbers go from ~A+2~ to ~A+101~: that makes **~100~ consecutive integers, none of which is prime**.

      There is no contradiction. Question 3) says that there is always a prime number further on; it does not say that it is close.

6.
   a. They are **~3~, ~7~, ~11~, ~19~ and ~23~**: ~3=4*0+3~, ~7=4*1+3~, ~11=4*2+3~, ~19=4*4+3~ and ~23=4*5+3~.
   b. We expand:

      $$\begin{align*} (4m+1)(4r+1) &= 16mr+4m+4r+1 \\ &= 4(4mr+m+r)+1 \end{align*}$$

      Since ~4mr+m+r~ is an integer, the product is a multiple of ~4~, plus ~1~.

   c. ~4(B-1)+3=4B-4+3=4B-1=C~.
   d. ~C=4(B-1)+3~ is odd, so its prime factors are odd: each of them is of the form ~4m+1~ or ~4m+3~.

      We use proof by contradiction. If they were all of the form ~4m+1~, their product would again be a multiple of ~4~, plus ~1~: we just apply question b) several times. The remainder when ~C~ is divided by ~4~ would be ~1~. But, by question c), this remainder is ~3~. This is impossible.

      **So ~C~ has at least one prime divisor of the form ~4m+3~.**

   e. Let ~p~ be this prime divisor. It is in the list, so it divides ~B~, and also ~4B~. It divides ~4B~ and ~C~, so it divides their difference ~4B-C=1~. This is impossible, since ~p>=2~.

      **So there are infinitely many prime numbers of the form ~4m+3~.**
