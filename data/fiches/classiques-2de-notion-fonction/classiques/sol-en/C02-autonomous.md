The idea is to count the time slots that have begun: the price stays constant during a slot, then it jumps. The floor function does this counting.

1. On $[0\,;1[$, the price is €~3~; on $[1\,;2[$, it is €~5~; and so on. The graph is made of horizontal steps: ~P~ is a step function. The left end of each step belongs to the graph (filled circle), the right end does not (open circle).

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

   The step at height ~7~ is above $[2\,;3[$: **the values whose image is ~7~ are all the numbers in $[2\,;3[$.** The possible prices are the odd numbers ~3~, ~5~, ~7~, ~9~, and so on: **no value has the image ~6~.**

   Let ~t>=0~ and ~n=E(t)~, so ~n<=t<n+1~. The new hours began at times ~1~, ~2~, …, ~n~: €~2~ has been added ~n~ times. So ~P(t)=3+2n~, that is **~P(t)=3+2E(t)~**.

2. **The first equality is true.** Let ~n=E(x)~, so ~n<=x<n+1~. We add ~1~: ~n+1<=x+1<n+2~. As ~n+1~ is an integer, ~E(x+1)=n+1~, that is ~E(x+1)=E(x)+1~.

   **The second one is false.** For ~x=0.5~, we have ~E(2x)=E(1)=1~, but ~2E(x)=2E(0.5)=0~.

   For the last question, we let ~n=E(x)~ again and we cut the interval $[n\,;n+1[$ in two.

   - If ~n<=x<n+0.5~, then ~2n<=2x<2n+1~. As ~2n~ is an integer, ~E(2x)=2n~, so ~E(2x)=2E(x)~.
   - If ~n+0.5<=x<n+1~, then ~2n+1<=2x<2n+2~. As ~2n+1~ is an integer, ~E(2x)=2n+1~, so ~E(2x)=2E(x)+1~.

   **In all cases, ~E(2x)~ is equal to ~2E(x)~ or to ~2E(x)+1~.**

3. A duration of ~t~ hours is a duration of ~2t~ half-hours. So the number of new half-hours that have begun is ~E(2t)~, and **~Q(t)=1.5+1.5E(2t)~**. We work out the prices for each half-hour.

   | $t$ | $[0\,;0.5[$ | $[0.5\,;1[$ | $[1\,;1.5[$ | $[1.5\,;2[$ |
   | --- | --- | --- | --- | --- |
   | $P(t)$ | $3$ | $3$ | $5$ | $5$ |
   | $Q(t)$ | $1.5$ | $3$ | $4.5$ | $6$ |

   | $t$ | $[2\,;2.5[$ | $[2.5\,;3[$ | $[3\,;3.5[$ | $[3.5\,;4[$ |
   | --- | --- | --- | --- | --- |
   | $P(t)$ | $7$ | $7$ | $9$ | $9$ |
   | $Q(t)$ | $7.5$ | $9$ | $10.5$ | $12$ |

   The solution set of ~Q(t)<P(t)~ on $[0\,;4[$ is **$[0\,;0.5[\,\cup\,[1\,;1.5[$**.

   Now suppose that ~t>=2~ and let ~n=E(t)~, so ~n>=2~. By question 2), ~E(2t)~ is ~2n~ or ~2n+1~, so ~E(2t)>=2n~. Then:

   $$\begin{align*} Q(t) &= 1.5+1.5E(2t) \\ &\geqslant 1.5+1.5\times2n \\ &= 1.5+3n \end{align*}$$

   Now ~P(t)=3+2n~, and ~1.5+3n>3+2n~ is equivalent to ~n>1.5~, which is true. So ~Q(t)>P(t)~: **from ~2~ h onwards, car park A is always cheaper.**

4. For ~t=1~, the price is €~2~, but the formula gives ~2+2*1=4~. **It is not suitable** when the duration is a whole number of hours.

   We try ~-2E(-t)~:

   - for ~t=0.5~: ~E(-0.5)=-1~, we get ~2~;
   - for ~t=1~: ~E(-1)=-1~, we get ~2~;
   - for ~t=1.5~: ~E(-1.5)=-2~, we get ~4~;
   - for ~t=2~: ~E(-2)=-2~, we get ~4~.

   These are the prices of car park C. **We conjecture that ~R(t)=-2E(-t)~ for all ~t>0~.**

   Proof. Let ~t>0~ and let ~n~ be the number of hours started: ~n~ is an integer and ~n-1<t<=n~. The price is ~R(t)=2n~. We multiply by ~-1~, which is negative, so the order is reversed: ~-n<=-t< -n+1~. As ~-n~ is an integer, ~E(-t)=-n~. So ~-2E(-t)=-2*(-n)=2n~, and **~R(t)=-2E(-t)~**.
