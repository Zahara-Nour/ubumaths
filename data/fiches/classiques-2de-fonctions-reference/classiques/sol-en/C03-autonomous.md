The idea is that the distance fallen depends on the square of the time, and not on the mass of the body.

1. The small stone holds back the large one, so the two together fall at a speed less than ~8~. But the two together are heavier than the large stone. So, according to the assumption, they fall at a speed greater than ~8~. This is a contradiction. **By contradiction, the assumption is false: a heavier body does not fall faster.**

2. The total distances are ~1~, ~1+3=4~, ~4+5=9~ and ~9+7=16~. **These are the squares ~1^2~, ~2^2~, ~3^2~ and ~4^2~.**

   After ~n~ periods, the total distance is ~n^2~. One period later, it is ~(n+1)^2~. During this period, the ball covers:

   $$\begin{align*} (n+1)^2-n^2 &= n^2+2n+1-n^2 \\ &= 2n+1 \end{align*}$$

   **It covers ~2n+1~ units.** Before the 10th period, ~9~ periods have gone by. We take ~n=9~: ~2*9+1=19~. **The ball covers ~19~ units during the 10th period**, and ~10^2=100~ units in all.

3. Let ~a~ and ~b~ be two numbers such that ~0<=a<b~.

   $$\begin{align*} d(b)-d(a) &= 4.9b^2-4.9a^2 \\ &= 4.9(b-a)(b+a) \end{align*}$$

   Since ~b-a>0~ and ~b+a>0~, this product is strictly positive, so ~d(a)<d(b)~. **The function ~d~ is increasing on $[0\,;+\infty[$.**

   ~4.9t^2=78.4~ is equivalent to ~t^2=16~, so ~t=4~ or ~t=-4~. A time is positive. **The fall of ~78.4~ m lasts ~4~ s.**

   Since ~d~ is increasing, ~t<2.5~ is equivalent to ~d(t)<d(2.5)~. Now ~4.9*2.5^2=30.625~. **The fall lasts less than ~2.5~ s when the height is less than ~30.625~ m, that is about ~30.6~ m.**

   Over the whole fall, ~78.4/4=19.6~ and ~19.6*3.6=70.56~. **The average speed is ~19.6~ m/s, that is about ~71~ km/h.**

   In ~3~ s, the body has fallen ~4.9*9=44.1~ m. During the last second, it covers ~78.4-44.1=34.3~ m, and ~34.3*3.6=123.48~. **Its average speed during this second is ~34.3~ m/s, that is about ~123~ km/h.** The body goes faster and faster.

4. On the Moon, ~0.81t^2=1.6~ with ~t>=0~, so $t=\sqrt{\dfrac{1.6}{0.81}}$, that is $t\approx1.4$. On Earth, ~4.9t^2=1.6~ with ~t>=0~, so $t=\sqrt{\dfrac{1.6}{4.9}}$, that is $t\approx0.57$. **The fall lasts about ~1.4~ s on the Moon and ~0.57~ s on Earth.**

   For any height, let ~s~ be the time of the fall on Earth and ~t~ the time on the Moon, with ~s>0~ and ~t>0~. The height is the same, so ~0.81t^2=4.9s^2~. We deduce:

   $$\left(\dfrac{t}{s}\right)^2=\dfrac{4.9}{0.81}$$

   The quotient is positive, so $\dfrac{t}{s}=\sqrt{\dfrac{4.9}{0.81}}$, that is about ~2.5~. This number does not depend on the height. **The fall always lasts about ~2.5~ times as long on the Moon.**

   ```courbe
   x: 0 ; 3.5
   y: 0 ; 50
   grille: 0.5 ; 5
   axes: x = t (s) ; y = distance (m)
   d(x) = 4.9*x^2 sur [0 ; 3]   bleu   nom=C_d
   m(x) = 0.81*x^2 sur [0 ; 3]   orange   nom=C_m
   taille: moyenne
   description: Graphs of the functions d and m on the interval [0 ; 3]. They start at the origin and go up. The graph of d goes up much faster than the graph of m.
   ```
