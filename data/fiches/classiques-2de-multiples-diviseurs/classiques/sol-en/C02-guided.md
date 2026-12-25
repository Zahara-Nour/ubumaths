Everything depends on the last digit of the total: a code is valid when this total ends in ~0~. So we only need to see by how much an error changes the total.

1.
   a. We separate the digits multiplied by ~1~ from those multiplied by ~3~:

      - multiplied by ~1~: ~2+4+1+5+0+2=14~;
      - multiplied by ~3~: ~0+7+3+6+9+8=33~, and ~3*33=99~.

      So ~S=14+99=113~. The first multiple of ~10~ from ~113~ onwards is ~120~, and ~120-113=7~. **The check digit is ~7~.**

   b. We do the same calculation:

      - multiplied by ~1~: ~2+4+2+5+0+2=15~;
      - multiplied by ~3~: ~0+7+3+6+9+8=33~, and ~3*33=99~.

      So ~S=114~, and the total is ~114+7=121~. This is not a multiple of ~10~: **the code is not valid**, there has been an error.

2.
   a. The digits multiplied by ~1~ are ~2~, ~0~, ~4~, ~3~, ~5~ and ~1~: their sum is ~15~. The digits multiplied by ~3~ are ~1~, ~x~, ~6~, ~0~, ~2~ and ~8~: their sum is ~17+x~. The check digit is ~2~. So the total is:

      $$\begin{align*} 15+3(17+x)+2 &= 15+51+3x+2 \\ &= 68+3x \end{align*}$$

   b. We find:

      | $x$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $3x$ | $0$ | $3$ | $6$ | $9$ | $12$ |
      | Last digit | $0$ | $3$ | $6$ | $9$ | $2$ |

      | $x$ | $5$ | $6$ | $7$ | $8$ | $9$ |
      | --- | --- | --- | --- | --- | --- |
      | $3x$ | $15$ | $18$ | $21$ | $24$ | $27$ |
      | Last digit | $5$ | $8$ | $1$ | $4$ | $7$ |

   c. The total ~68+3x~ must end in ~0~, so ~3x~ must end in ~2~. According to the table, only one value works: **~x=4~**. The total is then ~68+12=80~.

      In the table, the ten last digits are all different: each digit from ~0~ to ~9~ appears exactly once. So, whatever the code, only one value of ~x~ gives a total ending in ~0~. **The missing digit can always be found.**

3.
   a. Both digits are integers between ~0~ and ~9~, so their difference ~t~ is an integer between ~-9~ and ~9~. There is an error, so the two digits are different and ~t~ is not zero.
   b. A digit multiplied by ~1~ (or the check digit, which is added as it is) changes the total by ~t~. A digit multiplied by ~3~ changes the total by ~3t~.
   c. We study the two cases.

      **Case of ~t~.** Between ~-9~ and ~9~, the only multiple of ~10~ is ~0~. But ~t~ is not zero, so ~t~ is not a multiple of ~10~.

      **Case of ~3t~.** This number is between ~-27~ and ~27~, and it is not zero. If it were a multiple of ~10~, it would be ~-20~, ~-10~, ~10~ or ~20~. But none of these numbers is a multiple of ~3~. So ~3t~ is not a multiple of ~10~.

      The true total is a multiple of ~10~. If the new total were one too, their difference would be a multiple of ~10~, which is false in both cases. **So an error in a single digit is always detected.**

   d. **With ~2~.** If a digit multiplied by ~2~ is ~1~ and it is read as ~6~, then ~t=5~ and the total changes by ~2*5=10~. It is still a multiple of ~10~: the error goes unnoticed.

      **With ~5~.** If a digit multiplied by ~5~ is ~1~ and it is read as ~3~, then ~t=2~ and the total changes by ~5*2=10~. The error goes unnoticed.

      So the multiplier ~3~ is a better choice.

4.
   a. The third digit is ~4~ (multiplied by ~1~) and the fourth is ~7~ (multiplied by ~3~). They contribute ~4+3*7=25~ to the total. After the swap, they contribute ~7+3*4=19~. The total goes down by ~6~, from ~120~ to ~114~. This is not a multiple of ~10~, so **the error is detected**.
   b. **Case 1: ~a~ is multiplied by ~1~ and ~b~ by ~3~.** Before the swap, they contribute ~a+3b~. After the swap, they contribute ~b+3a~. The total changes by:

      $$\begin{align*} (b+3a)-(a+3b) &= 2a-2b \\ &= 2(a-b) \end{align*}$$

      **Case 2: ~a~ is multiplied by ~3~ and ~b~ by ~1~.** Before the swap, they contribute ~3a+b~. After the swap, they contribute ~3b+a~. The total changes by:

      $$\begin{align*} (3b+a)-(3a+b) &= 2b-2a \\ &= 2(b-a) \end{align*}$$

   c. The swap goes unnoticed if and only if the total changes by a multiple of ~10~. The numbers ~2(a-b)~ and ~2(b-a)~ are opposites, so we only need to study the first one.

      If ~2(a-b)~ is a multiple of ~10~, there is an integer ~k~ such that ~2(a-b)=10k~, so ~a-b=5k~: ~a-b~ is a multiple of ~5~. But ~a-b~ is between ~-9~ and ~9~, and it is not zero. So ~a-b=5~ or ~a-b=-5~: the gap is ~5~.

      Conversely, if the gap is ~5~, the total changes by ~10~ or by ~-10~: it is still a multiple of ~10~.

      **The swap goes unnoticed if and only if the gap between the two digits is ~5~.** For example, swapping ~1~ and ~6~, or ~2~ and ~7~, goes unnoticed.

5.
   a. The function starts with the digit on the right, that is, the twelfth. The digits in even positions are multiplied by ~3~, so `3` is the first multiplier used. Then ~4-3=1~ and ~4-1=3~: the line `coef = 4 - coef` makes the multiplier alternate between `3` and `1`.
   b. Once the last digit has been used, we remove it from the number with `n // 10`.

      ```python
      def cle(n):
          S = 0
          coef = 3
          while n > 0:
              S = S + coef * (n % 10)
              n = n // 10
              coef = 4 - coef
          return (10 - S % 10) % 10
      ```

   c. When `S` is `120`, `S % 10` is `0` and the function returns `10`, which is not a digit. But ~120~ is already a multiple of ~10~: the check digit must be ~0~. The last `% 10` turns `10` into `0`, and it does not change the numbers from `1` to `9`.
