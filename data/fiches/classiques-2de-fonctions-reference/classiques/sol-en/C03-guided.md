The idea is that the distance fallen depends on the square of the time, and not on the mass of the body.

1.
   a. The small stone holds back the large one: **the two together fall at a speed less than ~8~**.
   b. The two together are heavier than the large stone, so they should fall faster than it does: **at a speed greater than ~8~**.
   c. A speed cannot be both less than and greater than ~8~: this is a contradiction. **The assumption is false: a heavier body does not fall faster.** This is a **proof by contradiction**.

2.
   a. We add up the distances: ~1~, then ~1+3=4~, then ~4+5=9~, then ~9+7=16~. **We get the squares ~1^2~, ~2^2~, ~3^2~ and ~4^2~.**
   b. We expand:

      $$\begin{align*} (n+1)^2-n^2 &= n^2+2n+1-n^2 \\ &= 2n+1 \end{align*}$$

      After ~n~ periods, the total distance is ~n^2~. One period later, it is ~(n+1)^2~. So the ball covers ~2n+1~ units during this period. **This number is odd**: for ~n=0~, ~1~, ~2~, ~3~, we get ~1~, ~3~, ~5~, ~7~ again.

   c. Before the 10th period, ~9~ periods have gone by. We take ~n=9~: ~2*9+1=19~. **The ball covers ~19~ units during the 10th period.** The total distance is ~10^2=100~: **~100~ units**.

3.
   a. **~d(1)=4.9~**, then ~4.9*4=19.6~ and ~4.9*9=44.1~, so **~d(2)=19.6~ and ~d(3)=44.1~**.
   b. We factorise:

      $$\begin{align*} d(b)-d(a) &= 4.9b^2-4.9a^2 \\ &= 4.9(b^2-a^2) \\ &= 4.9(b-a)(b+a) \end{align*}$$

      Since ~0<=a<b~, we have ~b-a>0~ and ~b+a>0~. The product is strictly positive, so ~d(a)<d(b)~. **The function ~d~ is increasing on $[0\,;+\infty[$.**

   c. ~d(2t)=4.9*(2t)^2~, so ~d(2t)=4*4.9t^2~, that is ~d(2t)=4d(t)~. **When the time doubles, the distance is multiplied by ~4~.**

4.
   a. We solve ~4.9t^2=78.4~. We divide by ~4.9~: ~t^2=16~, so ~t=4~ or ~t=-4~. A time is positive. **The fall lasts ~4~ s.**
   b. ~4.9t^2=57~ is equivalent to $t^2=\dfrac{57}{4.9}$. Since ~t>=0~, $t=\sqrt{\dfrac{57}{4.9}}$, that is $t\approx3.4$. **The fall lasts about ~3.4~ s.**
   c. The function ~d~ is increasing on $[0\,;+\infty[$, so ~t<2.5~ is equivalent to ~d(t)<d(2.5)~. Now ~4.9*2.5^2=30.625~. **The fall lasts less than ~2.5~ s when the height is less than ~30.625~ m, that is about ~30.6~ m.**

5.
   a. The fall lasts ~4~ s and ~78.4/4=19.6~. **The average speed is ~19.6~ m/s.** We multiply by ~3.6~: ~19.6*3.6=70.56~, **that is about ~71~ km/h**.
   b. In ~3~ s, the body has fallen ~d(3)=44.1~ m. During the last second, it covers ~78.4-44.1=34.3~ m. **Its average speed during this second is ~34.3~ m/s.** Now ~34.3*3.6=123.48~, **that is about ~123~ km/h**.
   c. The average speed during the last second is much greater than over the whole fall. **The body goes faster and faster.**

6.
   a. On the Moon, ~0.81t^2=1.6~ with ~t>=0~, so $t=\sqrt{\dfrac{1.6}{0.81}}$, that is $t\approx1.4$. **The fall lasts about ~1.4~ s on the Moon.**

      On Earth, ~4.9t^2=1.6~ with ~t>=0~, so $t=\sqrt{\dfrac{1.6}{4.9}}$, that is $t\approx0.57$. **Without air, it would last about ~0.57~ s on Earth.**

   b. In the same time, a body falls a shorter distance on the Moon: the graph of ~m~ is below the graph of ~d~.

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

   c. The two falls have the same height, so ~0.81t^2=4.9s^2~. We divide both sides by ~0.81~, then by ~s^2~, which is not zero:

      $$\dfrac{t^2}{s^2}=\dfrac{4.9}{0.81}$$

      So $\left(\dfrac{t}{s}\right)^2=\dfrac{4.9}{0.81}$. The quotient is positive, so $\dfrac{t}{s}=\sqrt{\dfrac{4.9}{0.81}}$, that is about ~2.5~. This number does not depend on ~y~. **Whatever the height, the fall lasts about ~2.5~ times as long on the Moon.**
