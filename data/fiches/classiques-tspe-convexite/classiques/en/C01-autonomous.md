A train must move from a straight track onto another one, parallel to the first and ~4~ m away from it. In the figure, seen from above, lengths are in metres. Track 1 is made up of the points with ~y~-coordinate ~0~ and ~x~-coordinate ~x<=0~. Track 2 is made up of the points with ~y~-coordinate ~4~ and ~x~-coordinate ~x>=40~. Be careful: the two axes do not have the same scale.

```courbe
x: -20 ; 60
y: -1 ; 5
grille: 10 ; 1
u(x) = 0 sur [-20 ; 0]   bleu
w(x) = 4 sur [40 ; 60]   bleu
taille: grande
description: Track 1 is horizontal, at y-coordinate 0, and stops at x-coordinate 0. Track 2 is horizontal, at y-coordinate 4, and starts at x-coordinate 40. Nothing is drawn between them. The two axes do not have the same scale.
```

The two tracks are joined by the curve of a function ~f~ defined and differentiable on $[0\,;40]$. The complete path must have neither a break nor a corner.

1. Show that only one function of the form ~f(x)=a x^3+b x^2+c x+d~ is suitable, and find it.
2. Study the convexity of this function ~f~ and find the point of inflection ~I~ of its curve. Where is the gradient of the join greatest, and what is it equal to? Show that the curve crosses its tangent line at ~I~.
3. At time ~t~ (in s), the ~x~-coordinate of the train is ~x=10t~; we neglect the difference between ~x~ and the distance travelled along the join. So its lateral position is $y(t)=f(10t)$, and its lateral acceleration (in m/s²) is $y''(t)$. Calculate this acceleration at the start and at the end of the join. Why do the passengers feel a jolt at these two places?
4. We replace ~f~ by the function ~g~ defined on $[0\,;40]$ by $g(x)=4\left(10s^3-15s^4+6s^5\right)$, where $s=\dfrac{x}{40}$. Show that this join is also suitable and that it removes the jolt. Is the maximum lateral acceleration, in absolute value, greater than with ~f~?
