During an epidemic, $N(t)$ denotes the total number of people who have fallen ill since the start of the epidemic, ~t~ being the time in days, for ~t~ in $[0\,;20]$. We assume that $N'(t)$ represents the number of new cases per day at time ~t~.

The curve of ~N~ is drawn below.

```courbe
x: 0 ; 20
y: 0 ; 1000
grille: 2 ; 100
N(x) = 1000/(1+exp(-0.5*(x-10)))   bleu   nom=C_N
axes: x = t (days) ; y = N(t)
taille: grande
description: Curve of the total number of cases N against time t, on a grid, t from 0 to 20 days (step 2) and N from 0 to 1000 (step 100).
```

1. Is the function ~N~ increasing on $[0\,;20]$? Why is this always the case for a total number of cases?
2. Read the intervals where ~N~ is convex, those where it is concave, and the coordinates of the point of inflection of the curve.
3.
   a. What does this point of inflection represent for the number of new cases per day?
   b. We assume that the tangent to the curve of ~N~ at the point with ~x~-coordinate ~10~ passes through the point $(6\,;0)$. Deduce $N'(10)$.
4. On day ~14~, a newspaper headline reads: "The epidemic is in retreat!". Discuss this headline, then suggest an accurate one.
5. In the coordinate grid below, sketch the shape of the curve of $N'$.

```courbe
x: 0 ; 20
y: 0 ; 140
grille: 2 ; 20
axes: x = t (days) ; y = N'(t)
taille: grande
description: Empty grid, t from 0 to 20 days (step 2) and from 0 to 140 (step 20) on the vertical axis, to sketch the curve of N'.
```
