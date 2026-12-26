The idea: when we move the stop a little, we count the houses we move away from and those we move closer to. The balance is found at the median, not at the mean.

1.
   a. The sum of the positions is ~1+2+4+9+14=30~, and ~30/5=6~. The data set is in order and has ~5~ values: the median is the third one. **The mean is ~6~ and the median is ~4~.**
   b. We work out the five distances, then their sum:

      $$\begin{align*} f(6) &= 5+4+2+3+8 = 22 \\ f(4) &= 3+2+0+5+10 = 20 \end{align*}$$

      The unit is ~100~ m. **The sum is $2\,200$ m for the stop placed at the mean and $2\,000$ m for the stop placed at the median.**

   c. **No**: the stop placed at the median gives a smaller sum.

2.
   a. From ~4~ to ~5~, the stop moves away by ~1~ from houses A, B and C. It moves closer by ~1~ to houses D and E. The sum changes by ~3-2=1~: **~f(5)=20+1=21~**.

      From ~4~ to ~3~, the stop moves away by ~1~ from houses C, D and E. It moves closer by ~1~ to houses A and B. The sum increases by ~1~ again: **~f(3)=20+1=21~**.

   b. If ~x~ is in $[2\,;4]$, houses A and B are before the stop, or at the same place. Houses C, D and E are after the stop, or at the same place. The sum of the distances to A and to B is ~(x-1)+(x-2)=2x-3~. The sum of the distances to C, D and E is ~(4-x)+(9-x)+(14-x)=27-3x~.

      $$f(x)=2x-3+27-3x=24-x$$

      If ~x~ is in $[4\,;9]$, houses A, B and C are before the stop. The sum of their distances is ~(x-1)+(x-2)+(x-4)=3x-7~. The sum of the distances to D and to E is ~(9-x)+(14-x)=23-2x~.

      $$f(x)=3x-7+23-2x=16+x$$

      **We find the two required expressions.**

   c. The gradients are ~-3~ on $[1\,;2]$, then ~-1~ on $[2\,;4]$: ~f~ is decreasing. They are then ~1~ on $[4\,;9]$ and ~3~ on $[9\,;14]$: ~f~ is increasing. Moreover, ~f(1)=28-3=25~ and ~f(14)=3*14-2=40~.

      ```variation
      variable: x
      domain: 1, 4, 14

      variation: f(x)
        1: 25, top
        4: 20, bottom
        14: 40, top
      ```

      Here is the graph of ~f~. It is made of four line segments. Its lowest point is $M(4\,;20)$.

      ```courbe
      x: 0 ; 15
      y: 0 ; 42
      grille: 1 ; 5
      axes: x = x ; y = f(x)
      f(x) = 28-3*x sur [1 ; 2]   bleu
      g(x) = 24-x sur [2 ; 4]   bleu
      h(x) = 16+x sur [4 ; 9]   bleu
      k(x) = 3*x-2 sur [9 ; 14]   bleu
      points: M(4 ; 20)
      taille: moyenne
      description: Broken line made of four segments. It goes down from the point (1 ; 25) to the point (2 ; 22), then to the point M(4 ; 20), the lowest one. It then goes up to the point (9 ; 25), then to the point (14 ; 40).
      ```

   d. **The minimum of ~f~ is ~20~. It is reached for ~x=4~, and only there**, that is at the median.

3.
   a. When the stop is between A and E, the sum of the two distances is the distance between A and E, that is ~14-1=13~. **It is ~13~ and does not depend on where the stop is.**
   b. **If the stop is between B and D, the sum is ~9-2=7~. Otherwise, it is strictly greater than ~7~**, because the stop is then outside: one of the two distances is already greater than the distance between B and D.
   c. The stop is always between A and E, and the distance to C is positive or zero.

      $$f(x)\geqslant13+7+0=20$$

      For equality, the distance to C must be zero, so ~x=4~. The stop is then indeed between B and D. **We have $f(x)\geqslant20$, with equality only for ~x=4~.**

   d. We group the houses in pairs, from the outside inwards. One house is left, the middle one. A stop placed in front of it is between the two houses of each pair, and at zero distance from the middle house. **The stop should be built in front of the middle house, at the median of the positions.** We only used the order of the houses.

4.
   a. The sum of the positions is ~1+2+4+9+140=156~, and ~156/5=31.2~. **The mean goes from ~6~ to ~31.2~, but the median is still ~4~.** By question 3) d), **the best stop is still at position ~4~**.
   b. Houses A, B, C and D are left, at positions ~1~, ~2~, ~4~ and ~9~. We group A and D, then B and C. If ~x~ is in $[2\,;4]$, the stop is between the two houses of each pair:

      $$(9-1)+(4-2)=8+2=10$$

      If ~x~ is not in $[2\,;4]$, the sum of the distances to B and to C is strictly greater than ~2~, and the sum of the distances to A and to D is at least ~8~. **All the points of $[2\,;4]$ give the sum ~10~, which is the smallest one.** The median is ~(2+4)/2=3~: **it is in the middle of this interval**.

   c. The data set of the nine positions is ~1~ ; ~2~ ; ~4~ ; ~9~ ; ~14~ ; ~14~ ; ~14~ ; ~14~ ; ~14~. **The median is the fifth value, ~14~.**

      We pair one person from the block of flats with each of the people in houses A, B, C and D. One person is left in the block of flats. The sums of the distances of each pair are at least:

      $$13+12+10+5=40$$

      For ~x=14~, the sum is equal to ~40~. For ~x<14~, the distance of the last person is not zero: the sum is greater. **The stop should be built in front of the block of flats. The sum is then ~40~, that is $4\,000$ m.**

5.
   a. We use the distances from question 1) b):

      $$\begin{align*} S(6) &= 25+16+4+9+64 = 118 \\ S(4) &= 9+4+0+25+100 = 138 \end{align*}$$

      **We get ~S(6)=118~ and ~S(4)=138~.** This time, the mean does better than the median.

   b. We expand the five squares:

      $$\begin{align*} (x-1)^2 &= x^2-2x+1 \\ (x-2)^2 &= x^2-4x+4 \\ (x-4)^2 &= x^2-8x+16 \\ (x-9)^2 &= x^2-18x+81 \\ (x-14)^2 &= x^2-28x+196 \end{align*}$$

      We add them up. The coefficient of ~x~ is ~-(2+4+8+18+28)=-60~, and ~1+4+16+81+196=298~. **We get ~S(x)=5x^2-60x+298~.**

   c. We expand the given expression:

      $$\begin{align*} 5(x-6)^2+118 &= 5(x^2-12x+36)+118 \\ &= 5x^2-60x+180+118 \\ &= 5x^2-60x+298 \end{align*}$$

      **This is indeed ~S(x)~.**

   d. A square is positive or zero, so $S(x)\geqslant118$. Equality holds if ~x-6=0~. **The minimum of ~S~ is ~118~. It is reached for ~x=6~: this is the mean of the positions.** With squares, a large distance weighs very heavily. Houses D and E, which are further away, pull the stop towards them.
   e. For ~x=6~, the five distances are the deviations from the mean. The mean of their squares is ~118/5=23.6~.

      $$\sqrt{23.6}\approx4.86$$

      **The standard deviation of the positions is about ~4.86~.**

6.
   a. The distances are ~5~, ~4~, ~2~, ~3~ and ~8~. **The greatest is ~8~**, for house E.
   b. The stop is between A and E, which are the two outermost houses. **The greatest distance is always that of A or that of E.** The sum of these two distances is ~13~: so one of them is at least ~13/2=6.5~. They are both equal to ~6.5~ in the middle, at position ~(1+14)/2=7.5~. **The best stop is at position ~7.5~, and the greatest distance there is ~6.5~, that is ~650~ m.** Anywhere else, one of the two distances is greater than ~6.5~.
   c. **The sum of the distances is minimal at the median, ~4~. The sum of the squares of the distances is minimal at the mean, ~6~. The greatest distance is minimal midway between A and E, ~7.5~.** The best place depends on what we decide to make small.
