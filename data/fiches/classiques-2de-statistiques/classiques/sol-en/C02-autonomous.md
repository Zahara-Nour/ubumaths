The idea: to make the sum of the distances small, only the order of the houses matters, and the median wins. With other criteria, the best place changes.

1. The sum of the positions is ~1+2+4+9+14=30~, so the mean is ~30/5=6~. The median is the third value, ~4~.

   $$\begin{align*} f(6) &= 5+4+2+3+8 = 22 \\ f(4) &= 3+2+0+5+10 = 20 \end{align*}$$

   **The median gives the smaller sum**: $2\,000$ m, instead of $2\,200$ m for the mean.

2. Here are two methods. One is enough.

   **With pairs.** The stop is always between houses A and E. So the sum of its distances to A and to E is the distance between A and E, ~14-1=13~. The sum of its distances to B and to D is ~9-2=7~ if the stop is between B and D, and it is greater otherwise. The distance to C is positive or zero.

   $$f(x)\geqslant13+7+0=20$$

   For equality, the distance to C must be zero, so ~x=4~. The stop is then indeed between B and D, and ~f(4)=20~. **The sum ~f(x)~ is minimal for ~x=4~, and only for this value.**

   **With a function.** On each interval between two neighbouring houses, we add up the five distances. For example, on $[2\,;4]$, the sum of the distances to A and to B is ~(x-1)+(x-2)=2x-3~. The sum of the distances to C, D and E is ~(4-x)+(9-x)+(14-x)=27-3x~.

   $$f(x)=2x-3+27-3x=24-x$$

   In the same way, ~f(x)=28-3x~ on $[1\,;2]$, ~f(x)=16+x~ on $[4\,;9]$ and ~f(x)=3x-2~ on $[9\,;14]$. The function ~f~ is decreasing on $[1\,;4]$, then increasing on $[4\,;14]$. So its minimum is ~f(4)=20~.

   The lowest point of the graph is $M(4\,;20)$.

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

3.
   a. We still group the houses in pairs: A and the new house, then B and D. House C is left in the middle. The sum of the distances is at least ~139+7+0=146~, with equality only for ~x=4~. **The best stop is still at position ~4~.**

      The median of the positions is still ~4~. The mean goes from ~6~ to ~156/5=31.2~. **A single very distant house changes the mean a lot, but not the median.**

   b. We pair one person from the block of flats with each of the people in houses A, B, C and D. One person is left in the block of flats. The sums of the distances of each pair are at least:

      $$13+12+10+5=40$$

      For ~x=14~, the sum is equal to ~40~. For ~x<14~, the distance of the last person is not zero: the sum is greater. **The stop should be built in front of the block of flats, at position ~14~.** This is the median of the nine positions ~1~ ; ~2~ ; ~4~ ; ~9~ ; ~14~ ; ~14~ ; ~14~ ; ~14~ ; ~14~.

4.
   a. We expand the five squares:

      $$\begin{align*} (x-1)^2 &= x^2-2x+1 \\ (x-2)^2 &= x^2-4x+4 \\ (x-4)^2 &= x^2-8x+16 \\ (x-9)^2 &= x^2-18x+81 \\ (x-14)^2 &= x^2-28x+196 \end{align*}$$

      By adding them up, we get ~S(x)=5x^2-60x+298~. We now expand the given expression:

      $$\begin{align*} 5(x-6)^2+118 &= 5(x^2-12x+36)+118 \\ &= 5x^2-60x+180+118 \\ &= 5x^2-60x+298 \end{align*}$$

      **So we do have ~S(x)=5(x-6)^2+118~.** A square is positive or zero, so $S(x)\geqslant118$, with equality if ~x-6=0~. **The sum of the squares is minimal for ~x=6~: this is the mean of the positions.**

   b. The stop is between A and E, which are the two outermost houses. So the greatest distance is that of A or that of E. The sum of these two distances is ~13~: one of them is at least ~13/2=6.5~. They are both equal to ~6.5~ in the middle, at position ~(1+14)/2=7.5~. **The stop should be built at position ~7.5~.** Then nobody lives more than ~650~ m away.

      So the best place depends on the criterion: the median ~4~, the mean ~6~ or the midpoint ~7.5~.
