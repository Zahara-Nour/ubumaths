We list the divisors, then add them up. For Euclid's rule, everything comes from a single sum: the sum of the powers of ~2~.

1. The proper divisors of ~28~ are ~1~, ~2~, ~4~, ~7~ and ~14~, and ~1+2+4+7+14=28~.

   We have ~496=16*31~. Its proper divisors are ~1~, ~2~, ~4~, ~8~, ~16~, ~31~, ~62~, ~124~ and ~248~. We add them in two groups:

   $$\begin{align*} 1+2+4+8+16 &= 31 \\ 31+62+124+248 &= 465 \end{align*}$$

   Their sum is ~31+465=496~. **~28~ and ~496~ are perfect.**

2. Doubling each term gives the next power of ~2~: $2S=2+4+8+\ldots+2^{k+1}$. We subtract:

   $$\begin{align*} 2S-S &= (2+4+\ldots+2^{k+1}) \\ &\ \ \ -(1+2+\ldots+2^k) \\ &= 2^{k+1}-1 \end{align*}$$

   The terms ~2~, ~4~, …, ~2^k~ are in both sums and cancel out. Since ~2S-S=S~, we do have **~S=2^{k+1}-1~**. For example, ~1+2+4+8=15=2^4-1~.

3.
   a. We add all the divisors of ~n~. The sum of the first list is ~S~. The sum of the second is $p+2p+\ldots+2^kp=p\times S$. Altogether, we get ~S+p*S=S(1+p)~.

      By question 2), ~S=2^{k+1}-1=p~. Moreover, ~1+p=2^{k+1}=2*2^k~. So the sum of all the divisors is:

      $$\begin{align*} S(1+p) &= p\times2\times2^k \\ &= 2n \end{align*}$$

      To get the proper divisors only, we take away ~n~: this leaves ~2n-n=n~. **The number ~n~ is perfect.**

   b. We need ~p=2^{k+1}-1~ to be prime. For ~k=4~, we find ~496=16*31~ again. We try the next values.

      - For ~k=5~: ~p=63=7*9~ is not prime.
      - For ~k=6~: ~p=127~ is prime (it is not a multiple of ~2~, ~3~, ~5~, ~7~ or ~11~, and ~13^2=169>127~). We get ~n=64*127=8128~.
      - For ~k=12~: ~p=2^13-1=8191~ is prime. We get $n=4096\times8191=33\,550\,336$.

      **The numbers ~8128~ and $33\,550\,336$ are perfect.**

4. The proper divisors of ~220~ are ~1~, ~2~, ~4~, ~5~, ~10~, ~11~, ~20~, ~22~, ~44~, ~55~ and ~110~. Their sum is ~284~.

   The proper divisors of ~284~ are ~1~, ~2~, ~4~, ~71~ and ~142~. Their sum is ~220~.

   **So ~220~ and ~284~ are amicable numbers.**

Not everything is known about perfect numbers. Euler proved that all **even** perfect numbers come from Euclid's rule. But in 2026, no odd perfect number is known, and nobody knows whether one exists. Nobody knows either whether there are infinitely many perfect numbers.
