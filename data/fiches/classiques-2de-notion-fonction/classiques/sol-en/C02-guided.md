The idea is to count the time slots that have begun: the price stays constant during a slot, then it jumps.

1.
   a. We count the new hours that have begun since entry.

      - ~40~ min: no new hour has begun. We pay **€~3~**.
      - ~1~ h: the second hour has just begun. We pay ~3+2=5~, that is **€~5~**.
      - ~2~ h ~30~ min: two new hours have begun. We pay ~3+2*2=7~, that is **€~7~**.
      - ~3~ h ~59~ min: three new hours have begun. We pay ~3+3*2=9~, that is **€~9~**.

   b. **~P~ is a function, because each duration has exactly one price.** Several durations can have the same price; this is not a problem.

      On $[0\,;1[$, the price is €~3~; on $[1\,;2[$, it is €~5~; and so on. The graph is made of horizontal pieces, the **steps**: it is called a step function. The left end of each step belongs to the graph (filled circle). The right end does not (open circle), because the price has already changed.

      ```courbe
      x: 0 ; 5.4
      y: 0 ; 12
      grille: 1 ; 1
      axes: x = t (h) ; y = P(t) (€)
      f(x) = 3 sur [0 ; 1[   bleu
      g(x) = 5 sur [1 ; 2[   bleu
      h(x) = 7 sur [2 ; 3[   bleu
      k(x) = 9 sur [3 ; 4[   bleu
      m(x) = 11 sur [4 ; 5[   bleu
      taille: moyenne
      description: Step graph: five horizontal steps of length 1, at heights 3, 5, 7, 9 and 11. Each step has a filled circle on the left and an open circle on the right.
      ```

   c. We read that the step at height ~7~ is above the interval $[2\,;3[$. **The values whose image is ~7~ are all the numbers in $[2\,;3[$.** The possible prices are ~3~, ~5~, ~7~, ~9~, and so on: we always add ~2~ to an odd number, so the price is odd. **No value has the image ~6~.**
   d. We look for the durations such that ~P(t)<=10~. The €~9~ step stops just before ~4~ h, and at ~4~ h the price becomes €~11~. The solution set is $[0\,;4[$: **we can park for less than ~4~ hours.**

2.
   a. We place each number between two consecutive integers.

      - ~3<=3.7<4~, so **~E(3.7)=3~**.
      - ~5<=5<6~, so **~E(5)=5~**.
      - ~-2<=-1.2< -1~, so **~E(-1.2)=-2~**. It is not ~-1~, because ~-1~ is greater than ~-1.2~.
      - $3\leqslant\pi<4$, so **$E(\pi)=3$**.
      - ~7^2=49~ and ~8^2=64~, so $7\leqslant\sqrt{50}<8$ and **$E(\sqrt{50})=7$**.

   b. When ~t~ is in $[n\,;n+1[$, the new hours began at times ~1~, ~2~, …, ~n~. **So €~2~ has been added ~n~ times**, and ~P(t)=3+2n~. Now ~n<=t<n+1~, so ~n=E(t)~. Therefore **~P(t)=3+2E(t)~**. Every positive number ~t~ is in one of these intervals: the formula is true for all ~t>=0~.
   c. We work out:

      - for ~x=3.2~: ~E(3.7)=3~;
      - for ~x=3.7~: ~E(4.2)=4~;
      - for ~x=3.5~: ~E(4)=4~.

      We get the integer closest to ~x~, and the integer above when ~x~ is exactly in the middle. **This calculation rounds ~x~ to the nearest integer.**

3.
   a. **True.** Let ~n=E(x)~. Then ~n<=x<n+1~. We add ~1~ to each part: ~n+1<=x+1<n+2~. As ~n+1~ is an integer, this means that ~E(x+1)=n+1~, that is ~E(x+1)=E(x)+1~.
   b. **False.** One counterexample is enough. For ~x=0.5~, we have ~E(2x)=E(1)=1~, but ~2E(x)=2E(0.5)=0~.

4.
   a. A duration of ~t~ hours is a duration of ~2t~ half-hours. So the number of new half-hours that have begun is ~E(2t)~. Each one costs €~1.50~, and we paid €~1.50~ on entry: **~Q(t)=1.5+1.5E(2t)~**.
   b. For car park B, we add ~1.5~ from one column to the next.

      | $t$ | $[0\,;0.5[$ | $[0.5\,;1[$ | $[1\,;1.5[$ | $[1.5\,;2[$ |
      | --- | --- | --- | --- | --- |
      | $P(t)$ | $3$ | $3$ | $5$ | $5$ |
      | $Q(t)$ | $1.5$ | $3$ | $4.5$ | $6$ |

      | $t$ | $[2\,;2.5[$ | $[2.5\,;3[$ | $[3\,;3.5[$ | $[3.5\,;4[$ |
      | --- | --- | --- | --- | --- |
      | $P(t)$ | $7$ | $7$ | $9$ | $9$ |
      | $Q(t)$ | $7.5$ | $9$ | $10.5$ | $12$ |

   c. We compare the two rows. The solution set of ~Q(t)<P(t)~ on $[0\,;4[$ is **$[0\,;0.5[\,\cup\,[1\,;1.5[$**. The prices are equal on $[0.5\,;1[$. **Car park A is the cheaper one on $[1.5\,;4[$.**
   d. We have ~n<=t~, so ~2n<=2t~. Now ~2n~ is an integer and ~E(2t)~ is the greatest integer less than or equal to ~2t~. So **~E(2t)>=2n~**. It follows that:

      $$\begin{align*} Q(t) &= 1.5+1.5E(2t) \\ &\geqslant 1.5+1.5\times2n \\ &= 1.5+3n \end{align*}$$

      Moreover, ~P(t)=3+2n~. We compare these two numbers: ~1.5+3n>3+2n~ is equivalent to ~n>1.5~. Now ~t>=2~, so ~n>=2~: the inequality is true. Therefore ~Q(t)>P(t)~: **from ~2~ h onwards, car park A is always cheaper than car park B.**

5.
   a. We count the hours started: **~R(0.5)=2~, ~R(1)=2~, ~R(1.5)=4~ and ~R(2)=4~**. For ~t=1~, the formula ~2+2E(t)~ gives ~2+2*1=4~, whereas the price is €~2~. **It is not suitable.**
   b. We first work out ~E(-t)~:

      - ~E(-0.5)=-1~ and ~-2*(-1)=2~;
      - ~E(-1)=-1~ and ~-2*(-1)=2~;
      - ~E(-1.5)=-2~ and ~-2*(-2)=4~;
      - ~E(-2)=-2~ and ~-2*(-2)=4~.

      **We do find ~2~, ~2~, ~4~ and ~4~.**

   c. We have ~n-1<t<=n~. We multiply by ~-1~, which is negative, so the order is reversed: ~-n<=-t< -n+1~. As ~-n~ is an integer, **~E(-t)=-n~**.

      When ~t~ is in $]n-1\,;n]$, ~n~ hours have been started, so ~R(t)=2n~. Now ~-2E(-t)=-2*(-n)=2n~. Therefore **~R(t)=-2E(-t)~**. Every number ~t>0~ is in one of these intervals: the formula is always true.

6.
   a. We increase ~n~ by ~1~ as long as the next integer is not greater than ~x~.

      ```python
      def E(x):
          n = 0
          while n + 1 <= x:
              n = n + 1
          return n
      ```

      When the loop ends, ~n+1>x~ and ~n<=x~: `n` is indeed the floor of `x`.

   b. We use the formula from question 2) b).

      ```python
      def prix(t):
          return 3 + 2 * E(t)
      ```

      For example, `prix(2.5)` returns `7`.

   c. **No.** We have seen that ~E(-1.2)=-2~, whereas `int(-1.2)` returns `-1`. The function `int` removes the decimal part. For a positive number, this is the floor. For a negative number that is not an integer, it is not the floor.
