Everything depends on the last digit of the total: a code is valid when this total ends in ~0~. So we only need to see by how much an error changes the total.

1. The sum of the digits multiplied by ~1~ is ~2+4+1+5+0+2=14~. The sum of the digits multiplied by ~3~ is ~0+7+3+6+9+8=33~. So ~S=14+3*33=113~. Since ~120-113=7~, **the check digit is ~7~**.

2. The sum of the digits multiplied by ~1~ is ~2+0+4+3+5+1=15~. The sum of the digits multiplied by ~3~ is ~1+x+6+0+2+8=17+x~. With the check digit ~2~, the total is:

   $$\begin{align*} 15+3(17+x)+2 &= 15+51+3x+2 \\ &= 68+3x \end{align*}$$

   It must end in ~0~, so ~3x~ must end in ~2~. We work out ~3x~ for each digit:

   | $x$ | $0$ | $1$ | $2$ | $3$ | $4$ |
   | --- | --- | --- | --- | --- | --- |
   | $3x$ | $0$ | $3$ | $6$ | $9$ | $12$ |
   | Last digit | $0$ | $3$ | $6$ | $9$ | $2$ |

   | $x$ | $5$ | $6$ | $7$ | $8$ | $9$ |
   | --- | --- | --- | --- | --- | --- |
   | $3x$ | $15$ | $18$ | $21$ | $24$ | $27$ |
   | Last digit | $5$ | $8$ | $1$ | $4$ | $7$ |

   Only one value works: **the missing digit is ~4~**, and the total is ~80~.

   In the table, the ten last digits are all different. So, whatever the code, only one value of ~x~ gives a total ending in ~0~: **the missing digit can always be found.**

3.
   a. The number ~t~ is an integer between ~-9~ and ~9~. It is not zero, since the digit read is wrong. Depending on the position of the digit, the total changes by ~t~ (multiplier ~1~, or check digit) or by ~3t~ (multiplier ~3~).

      **Case of ~t~.** Between ~-9~ and ~9~, the only multiple of ~10~ is ~0~. But ~t~ is not zero, so ~t~ is not a multiple of ~10~.

      **Case of ~3t~.** This number is between ~-27~ and ~27~, and it is not zero. If it were a multiple of ~10~, it would be ~-20~, ~-10~, ~10~ or ~20~. None of these numbers is a multiple of ~3~. So ~3t~ is not a multiple of ~10~.

      The true total is a multiple of ~10~, and it changes by a number that is not a multiple of ~10~. So the new total is not a multiple of ~10~: **the error is always detected**.

   b. **No.** If a digit multiplied by ~2~ is ~1~ and it is read as ~6~, the total goes up by ~2*5=10~. It is still a multiple of ~10~: the error goes unnoticed.

4. **Working out the change.** There are two cases.

   - If ~a~ is multiplied by ~1~ and ~b~ by ~3~, the two digits contribute ~a+3b~, then ~b+3a~ after the swap. The total changes by ~2a-2b=2(a-b)~.
   - If ~a~ is multiplied by ~3~ and ~b~ by ~1~, they contribute ~3a+b~, then ~3b+a~ after the swap. The total changes by ~2b-2a=2(b-a)~.

   **Swaps that go unnoticed.** They are the ones for which this change is a multiple of ~10~. The two numbers are opposites, so we only need to study ~2(a-b)~.

   If ~2(a-b)~ is a multiple of ~10~, there is an integer ~k~ such that ~2(a-b)=10k~, so ~a-b=5k~. Since ~a-b~ is between ~-9~ and ~9~ and is not zero, ~a-b=5~ or ~a-b=-5~.

   Conversely, if the gap is ~5~, the total changes by ~10~ or by ~-10~: it is still a multiple of ~10~.

   **A swap goes unnoticed if and only if the gap between the two digits is ~5~.** For example, swapping ~1~ and ~6~ goes unnoticed. However, if ~4~ and ~7~ are swapped, the error is detected.
