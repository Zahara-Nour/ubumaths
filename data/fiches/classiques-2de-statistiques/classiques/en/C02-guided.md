A straight road has a scale marked on it. The unit is ~100~ m. Five houses A, B, C, D and E are located at positions ~1~, ~2~, ~4~, ~9~ and ~14~. One person lives in each house.

```line
start: 0
end: 15
step: 1
labels: 0, 1, 2, 4, 9, 14
points: A=1 bleu, B=2 bleu, C=4 bleu, D=9 bleu, E=14 bleu
```

A single bus stop is built on the road, at position ~x~, with $1\leqslant x\leqslant14$. Let ~f(x)~ be the sum of the five distances between the stop and the houses. We want this sum to be as small as possible.

1. Two ideas.
   a. Work out the mean and the median of the five positions.
   b. The stop is placed at the mean, then at the median. Work out the sum of the five distances in each case. Give the results in metres too.
   c. Is the stop placed at the mean the best one?
2. Why the median?
   a. The stop is moved from ~4~ to ~5~. By how much does the distance to each house change? Deduce ~f(5)~. Do the same from ~4~ to ~3~.
   b. Show that ~f(x)=24-x~ on $[2\,;4]$, then that ~f(x)=16+x~ on $[4\,;9]$.
   c. We accept that ~f(x)=28-3x~ on $[1\,;2]$ and that ~f(x)=3x-2~ on $[9\,;14]$. Draw up the table of variations of ~f~ on $[1\,;14]$.
   d. What is the minimum of ~f~? For which value of ~x~ is it reached?
3. An explanation without functions. We group the houses in pairs, from the outside inwards: A and E, then B and D. House C is left on its own.
   a. The stop is between houses A and E. What is the sum of its distances to A and to E? Does it depend on where the stop is?
   b. What is the sum of its distances to B and to D if the stop is between B and D? And if it is not?
   c. Deduce that $f(x)\geqslant20$. When do we have equality?
   d. A road has an odd number of houses, all at different positions. Where should the stop be built?
4. Changing the houses. In each part, we start again from the five original houses.
   a. House E is replaced by a house at position ~140~. The stop can then be placed between ~1~ and ~140~. Work out the new mean and the new median. Where is the best stop?
   b. House E is removed. Show that all the points of $[2\,;4]$ give the same sum, and that it is the smallest one. Where is the median?
   c. At position ~14~, a block of flats with five people replaces house E. We now add up the distances for the nine people. What is the median of the nine positions? Where should the stop be built, and what is the sum then?
5. What about the mean? With the five original houses, let ~S(x)~ be the sum of the **squares** of the five distances.
   a. Work out ~S(6)~ and ~S(4)~.
   b. Show that ~S(x)=5x^2-60x+298~.
   c. Check that ~S(x)=5(x-6)^2+118~.
   d. What is the minimum of ~S~? Where is it reached? What do you recognise?
   e. The standard deviation is the square root of the mean of the squared deviations from the mean. Work out the standard deviation of the five positions, to two decimal places.
6. A third criterion. We now want the greatest of the five distances to be as small as possible.
   a. What is the greatest distance if the stop is at position ~6~?
   b. Which are the only two houses that matter? Deduce the best stop and the greatest distance.
   c. Sum up: what is the best place for each of the three criteria?
