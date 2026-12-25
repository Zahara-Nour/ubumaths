Everything rests on one idea: a whole number is a sum of powers of ~2~, and multiplying by a power of ~2~ means doubling several times.

1. We double ~37~:

   | Number of times | Result |
   | --- | --- |
   | $1$ | $37$ |
   | $2$ | $74$ |
   | $4$ | $148$ |
   | $8$ | $296$ |
   | $16$ | $592$ |

   Since ~23=16+4+2+1~, we add lines ~16~, ~4~, ~2~ and ~1~. The result is right thanks to the **distributive property**:

   $$\begin{align*} 23\times37 &= (16+4+2+1)\times37 \\ &= 16\times37+4\times37+2\times37+1\times37 \\ &= 592+148+74+37 \\ &= 851 \end{align*}$$

   Each product by a power of ~2~ is found by doubling ~37~ several times.

2.
   a. At each step, we take away the largest possible power of ~2~: ~100-64=36~, then ~36-32=4~, and ~4~ is a power of ~2~. So **~100=64+32+4~**.
   b. Let ~n~ be an integer with ~n>=1~. Let ~2^k~ be the largest power of ~2~ less than or equal to ~n~. The next power, ~2*2^k~, is greater than ~n~. So ~n<2^k+2^k~, and ~n-2^k<2^k~.

      What is left, ~n-2^k~, is strictly less than ~2^k~. If it is not zero, we start again with it. The new power of ~2~ is less than or equal to what is left, so it is strictly less than ~2^k~: it is different from the previous one.

      The numbers left are natural numbers that get smaller and smaller, so we eventually reach ~0~. Then ~n~ is the sum of the powers that were taken away. **Every integer ~n>=1~ is a sum of powers of ~2~ that are all different.**

3.
   a. We get:

      | Loops completed | `a` | `b` | `s` |
      | --- | --- | --- | --- |
      | $0$ | $13$ | $24$ | $0$ |
      | $1$ | $6$ | $48$ | $24$ |
      | $2$ | $3$ | $96$ | $24$ |
      | $3$ | $1$ | $192$ | $120$ |
      | $4$ | $0$ | $384$ | $312$ |

   b. **If ~a~ is even**, there is an integer ~m~ such that ~a=2m~. At the end of the loop, `a` is ~m~, `b` is ~2b~ and `s` has not changed. The number we are studying becomes:

      $$m\times2b+s=2mb+s=ab+s$$

      **If ~a~ is odd**, there is an integer ~m~ such that ~a=2m+1~. At the end of the loop, `a` is ~m~, `b` is ~2b~ and `s` is ~s+b~. The number we are studying becomes:

      $$\begin{align*} m\times2b+s+b &= 2mb+b+s \\ &= (2m+1)b+s \\ &= ab+s \end{align*}$$

      In both cases, **~ab+s~ has not changed**.

   c. At the beginning, `s` is ~0~, so ~ab+s~ is the product of the two starting numbers. This number never changes. The loop stops when `a` is ~0~, which always happens, because `a` is a natural number that gets smaller each time. At that moment, ~ab+s=0*b+s=s~. **So the value returned is the product we wanted.**

   d. At the start of each loop, `a` is ~1000~, ~500~, ~250~, ~125~, ~62~, ~31~, ~15~, ~7~, ~3~, then ~1~. After this last loop, `a` is ~0~. So the program goes round the loop **~10~ times**.
