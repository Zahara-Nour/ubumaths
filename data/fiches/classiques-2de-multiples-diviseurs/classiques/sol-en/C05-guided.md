We list the divisors, then add them up. For Euclid's rule, everything comes from a single sum: the sum of the powers of ~2~.

1.
   a. The proper divisors of ~28~ are ~1~, ~2~, ~4~, ~7~ and ~14~. Their sum is ~1+2+4+7+14=28~: **~28~ is perfect**.
   b. The proper divisors of ~8~ are ~1~, ~2~ and ~4~. Their sum is ~7<8~: **~8~ is deficient**.

      The proper divisors of ~12~ are ~1~, ~2~, ~3~, ~4~ and ~6~. Their sum is ~16>12~: **~12~ is abundant**.

   c. The only proper divisor of a prime number is ~1~, so the sum is ~1~. But a prime number is greater than or equal to ~2~. **A prime number is never perfect.** It is always deficient.

2.
   a. For ~k=3~, ~S=1+2+4+8=15~. For ~k=4~, ~S=1+2+4+8+16=31~.
   b. Doubling each term gives the next power of ~2~: $2S=2+4+8+\ldots+2^{k+1}$. We subtract:

      $$\begin{align*} 2S-S &= (2+4+\ldots+2^{k+1}) \\ &\ \ \ -(1+2+\ldots+2^k) \\ &= 2^{k+1}-1 \end{align*}$$

      The terms ~2~, ~4~, …, ~2^k~ are in both sums and cancel out. We are left with ~2^{k+1}~ on one side and ~1~ on the other. Since ~2S-S=S~, we do have **~S=2^{k+1}-1~**.

   c. For ~k=0~, the number ~1~ has no proper divisor: the sum is ~0~, so ~1~ is not perfect.

      For ~k>=1~, the proper divisors of ~2^k~ go from ~1~ to ~2^{k-1}~. By question b), with ~k-1~ instead of ~k~, their sum is ~2^k-1~. This is not ~2^k~: it is always ~1~ short. **A power of ~2~ is never perfect.**

3.
   a. We work out:

      - for ~k=1~: ~p=2^2-1=3~ and ~n=2*3=6~;
      - for ~k=2~: ~p=2^3-1=7~ and ~n=4*7=28~;
      - for ~k=4~: ~p=2^5-1=31~ and ~n=16*31=496~.

   b. The sum of the first list is $1+2+\ldots+2^k$. In the second, we take out the common factor ~p~: $p+2p+\ldots+2^kp=p(1+2+\ldots+2^k)$. Altogether:

      $$\begin{align*} &(1+2+\ldots+2^k)+p(1+2+\ldots+2^k) \\ &= (1+2+\ldots+2^k)(1+p) \end{align*}$$

   c. By question 2), $1+2+\ldots+2^k=2^{k+1}-1=p$. Moreover, ~1+p=2^{k+1}=2*2^k~. So the sum of all the divisors is:

      $$\begin{align*} p\times(1+p) &= p\times2\times2^k \\ &= 2n \end{align*}$$

      To get the proper divisors only, we take away ~n~: this leaves ~2n-n=n~. **The number ~n~ is perfect.**

   d. For ~k=3~, ~p=2^4-1=15=3*5~ is not prime: **the rule does not apply**. The number to study is ~8*15=120~. Its proper divisors are ~1~, ~2~, ~3~, ~4~, ~5~, ~6~, ~8~, ~10~, ~12~, ~15~, ~20~, ~24~, ~30~, ~40~ and ~60~. Their sum is ~240~, not ~120~: **~120~ is not perfect**, it is abundant.
   e. We study the three cases:

      - for ~k=5~: ~p=2^6-1=63=7*9~ is not prime, so the rule does not apply;
      - for ~k=6~: ~p=2^7-1=127~ is prime (it is not a multiple of ~2~, ~3~, ~5~, ~7~ or ~11~, and ~13^2=169>127~), so ~n=64*127=8128~;
      - for ~k=12~: ~p=2^13-1=8191~ is prime, so $n=4096\times8191=33\,550\,336$.

      **We find two new perfect numbers: ~8128~ and $33\,550\,336$.**

4.
   a. We write the sum in both directions:

      $$\begin{align*} T &= 1+2+3+\ldots+p \\ T &= p+(p-1)+(p-2)+\ldots+1 \end{align*}$$

      We add these two lines, column by column. Each column gives ~p+1~: ~1+p~, then ~2+(p-1)~, then ~3+(p-2)~… There are ~p~ columns, so ~2T=p(p+1)~. Hence $T=\dfrac{p(p+1)}{2}$.

   b. In Euclid's rule, ~p+1=2^{k+1}=2*2^k~. So:

      $$\begin{align*} T &= \dfrac{p\times2\times2^k}{2} \\ &= p\times2^k \\ &= n \end{align*}$$

      **The number ~n~ is the sum of the integers from ~1~ to ~p~.** For example, ~496~ is the sum of the integers from ~1~ to ~31~.

5.
   a. `d` is a divisor of `n` when the remainder `n % d` is zero. A number is perfect when it is equal to the sum of its proper divisors.

      ```python
      def somme_diviseurs(n):
          s = 0
          for d in range(1, n):
              if n % d == 0:
                  s = s + d
          return s


      for n in range(2, 1001):
          if somme_diviseurs(n) == n:
              print(n)
      ```

   b. The program prints **`6`, `28` and `496`**: these are the only perfect numbers up to ~1000~.

6. The proper divisors of ~220~ are ~1~, ~2~, ~4~, ~5~, ~10~, ~11~, ~20~, ~22~, ~44~, ~55~ and ~110~. Their sum is ~284~.

   The proper divisors of ~284~ are ~1~, ~2~, ~4~, ~71~ and ~142~. Their sum is ~220~.

   **So ~220~ and ~284~ are amicable numbers.**

Not everything is known about perfect numbers. Euler proved that all **even** perfect numbers come from Euclid's rule. But in 2026, no odd perfect number is known, and nobody knows whether one exists. Nobody knows either whether there are infinitely many perfect numbers.
