A straight road has a scale marked on it. The unit is ~100~ m. Five houses A, B, C, D and E are located at positions ~1~, ~2~, ~4~, ~9~ and ~14~. One person lives in each house.

```line
start: 0
end: 15
step: 1
labels: 0, 1, 2, 4, 9, 14
points: A=1 bleu, B=2 bleu, C=4 bleu, D=9 bleu, E=14 bleu
```

A single bus stop is built on the road, at position ~x~, with $1\leqslant x\leqslant14$. Let ~f(x)~ be the sum of the five distances between the stop and the houses.

1. We hesitate between two places for the stop: the mean of the five positions, or their median. Which one gives the smaller sum of distances?
2. Prove that ~f(x)~ is minimal for ~x=4~, and only for this value. Any method is allowed. You may express ~f(x)~ on several intervals, or group the houses in pairs: A and E, then B and D.
3. In each part, we start again from the five original houses.
   a. House E is replaced by a house at position ~140~. The stop can then be placed between ~1~ and ~140~. Where is the best stop? Compare the effect on the mean and on the median of the positions.
   b. At position ~14~, a block of flats with five people replaces house E. We now add up the distances for the nine people. Where should the stop be built?
4. Two other criteria, with the five original houses.
   a. Let ~S(x)~ be the sum of the **squares** of the five distances. Prove that ~S(x)=5(x-6)^2+118~. For which value of ~x~ is this sum minimal? What do you recognise?
   b. We want the greatest of the five distances to be as small as possible. Where should the stop be built?
