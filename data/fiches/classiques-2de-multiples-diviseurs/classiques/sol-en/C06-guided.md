Everything rests on one idea: a whole number is a sum of powers of ~2~, and multiplying by a power of ~2~ means doubling several times.

1.
   a. We double ~37~:

      | Number of times | Result |
      | --- | --- |
      | $1$ | $37$ |
      | $2$ | $74$ |
      | $4$ | $148$ |
      | $8$ | $296$ |
      | $16$ | $592$ |

      Since ~23=16+4+2+1~, we add lines ~16~, ~4~, ~2~ and ~1~:

      $$\begin{align*} 23\times37 &= 592+148+74+37 \\ &= 851 \end{align*}$$

   b. It is the **distributive property** of multiplication over addition. On the example:

      $$\begin{align*} 13\times24 &= (8+4+1)\times24 \\ &= 8\times24+4\times24+1\times24 \\ &= 192+96+24 \\ &= 312 \end{align*}$$

      The products ~4*24~ and ~8*24~ are found by doubling ~24~ twice, then three times.

2.
   a. The largest power of ~2~ below ~100~ is ~64~, and ~100-64=36~. For ~36~, it is ~32~, and ~36-32=4~. Finally, ~4~ is a power of ~2~. So **~100=64+32+4~**.
   b. We know that ~n<2*2^k~, that is ~n<2^k+2^k~. We subtract ~2^k~ from both sides: ~n-2^k<2^k~.
   c. What is left, ~n-2^k~, is strictly less than ~2^k~. The next power of ~2~ is less than or equal to it, so it is strictly less than ~2^k~: **it is different**.

      At each step, we take away at least ~1~: the numbers left are natural numbers that get smaller and smaller. This cannot go on for ever, so we reach ~0~.

      We have proved that **every integer ~n>=1~ is a sum of powers of ~2~ that are all different**.

   d. ~13=8+4+1~: we use ~8~ and ~4~, not ~2~, then ~1~. **~13~ is written 1101.**

      ~100=64+32+4~: we use ~64~ and ~32~, not ~16~ or ~8~, then ~4~, and neither ~2~ nor ~1~. **~100~ is written 1100100.**

3.
   a. We double ~19~. The next line would give ~608~, which is more than ~437~.

      | Number of times | Result |
      | --- | --- |
      | $1$ | $19$ |
      | $2$ | $38$ |
      | $4$ | $76$ |
      | $8$ | $152$ |
      | $16$ | $304$ |

      Each time, we take away the largest possible result: ~437-304=133~, then ~133-76=57~, then ~57-38=19~, then ~19-19=0~. So **~437=304+76+38+19~**.

   b. These results are ~16~, ~4~, ~2~ and ~1~ times ~19~. So:

      $$\begin{align*} 437 &= (16+4+2+1)\times19 \\ &= 23\times19 \end{align*}$$

      **The quotient is ~23~**, and the division is exact.

   c. In the same way: ~450-304=146~, ~146-76=70~, ~70-38=32~ and ~32-19=13~. Nothing more can be taken away, since ~13<19~. We have used ~16+4+2+1=23~ times ~19~. So ~450=19*23+13~, with ~0<=13<19~: **the quotient is ~23~ and the remainder is ~13~**.

4.
   a. We get:

      | Left | Right | Left odd? |
      | --- | --- | --- |
      | $13$ | $24$ | yes |
      | $6$ | $48$ | no |
      | $3$ | $96$ | yes |
      | $1$ | $192$ | yes |

      We add the numbers on the right on the lines where the number on the left is odd: ~24+96+192=312~. We find ~13*24=312~ again.

   b. We get:

      | Left | Right | Left odd? |
      | --- | --- | --- |
      | $23$ | $37$ | yes |
      | $11$ | $74$ | yes |
      | $5$ | $148$ | yes |
      | $2$ | $296$ | no |
      | $1$ | $592$ | yes |

      So ~23*37=37+74+148+592=851~.

   c. The numbers on the left are ~1000~, ~500~, ~250~, ~125~, ~62~, ~31~, ~15~, ~7~, ~3~ and ~1~. There are only **~10~ lines**.

5.
   a. When `a` is odd, we add `b` to the sum. Then `b` is doubled.

      ```python
      def produit(a, b):
          s = 0
          while a > 0:
              if a % 2 == 1:
                  s = s + b
              a = a // 2
              b = 2 * b
          return s
      ```

   b. We get:

      | Loops completed | `a` | `b` | `s` |
      | --- | --- | --- | --- |
      | $0$ | $13$ | $24$ | $0$ |
      | $1$ | $6$ | $48$ | $24$ |
      | $2$ | $3$ | $96$ | $24$ |
      | $3$ | $1$ | $192$ | $120$ |
      | $4$ | $0$ | $384$ | $312$ |

   c. We compare the values at the start and at the end of the loop.

      **If ~a~ is even**, there is an integer ~m~ such that ~a=2m~. At the end of the loop, `a` is ~m~, `b` is ~2b~ and `s` is still ~s~. The number we are studying becomes:

      $$m\times2b+s=2mb+s=ab+s$$

      **If ~a~ is odd**, there is an integer ~m~ such that ~a=2m+1~. At the end of the loop, `a` is ~m~, `b` is ~2b~ and `s` is ~s+b~. The number we are studying becomes:

      $$\begin{align*} m\times2b+s+b &= 2mb+b+s \\ &= (2m+1)b+s \\ &= ab+s \end{align*}$$

      In both cases, **~ab+s~ has not changed**.

   d. At the beginning, `s` is ~0~, so ~ab+s~ is the product of the two starting numbers. This number never changes. The loop stops when `a` is ~0~, which always happens, because `a` is a natural number that gets smaller each time. At that moment, ~ab+s=0*b+s=s~. **So the value returned is the product we wanted.** On the example, we do find ~312~.

6.
   a. The first multiplication gives ~x^2~, the second gives ~x^3~, and so on: **~12~ multiplications** are needed to reach ~x^13~.
   b. Since ~13=8+4+1~, we have ~x^13=x^8*x^4*x~. It takes ~3~ multiplications to calculate ~x^2~, ~x^4~ and ~x^8~, then ~2~ for the final product: **~5~ multiplications** in all.
