A train is running on a straight track. It must move onto another track, parallel to the first one and ~4~ m away from it. In the figure, seen from above, lengths are in metres. Track 1 is made up of the points with ~y~-coordinate ~0~ and ~x~-coordinate ~x<=0~. Track 2 is made up of the points with ~y~-coordinate ~4~ and ~x~-coordinate ~x>=40~. Be careful: the two axes do not have the same scale.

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

1. A join of degree ~3~. We look for ~f~ in the form ~f(x)=a x^3+b x^2+c x+d~.
   a. Explain why we require ~f(0)=0~, ~f(40)=4~, ~f'(0)=0~ and ~f'(40)=0~.
   b. Show that ~c=0~, that ~d=0~, then that ~1600a+40b=0.1~ and ~60a+b=0~.
   c. Deduce that, for every ~x~ in $[0\,;40]$, $f(x)=\dfrac{x^2(60-x)}{8000}$.
2. The shape of the join.
   a. Calculate ~f'(x)~, then show that ~f~ is increasing on $[0\,;40]$.
   b. Calculate ~f''(x)~. Study the convexity of ~f~ and show that its curve has a unique point of inflection ~I~; give its coordinates.
   c. At which point is the gradient of the join greatest? Give this gradient as a percentage.
   d. Find an equation of the tangent line at ~I~. Show that, for every ~x~ in $[0\,;40]$, $f(x)-(0.15x-1)=-\dfrac{(x-20)^3}{8000}$. What can be deduced? Draw the two tracks, the tangent line at ~I~ and the join.
3. The comfort of the passengers. The train moves so that at time ~t~ (in s), its ~x~-coordinate is ~x=v t~, where ~v~ is a constant (in m/s). We neglect the difference between ~x~ and the distance travelled along the join. Its lateral position is $y(t)=f(vt)$; its lateral acceleration is $y''(t)$.
   a. Express $y'(t)$, then $y''(t)$, in terms of ~v~ and the derivatives of ~f~.
   b. Take ~v=10~. Calculate the lateral acceleration at the start of the join (~x=0~), then at the end (~x=40~). What is it equal to on tracks 1 and 2? What do the passengers feel?
   c. The length ~40~ is replaced by a length ~L>0~. The join becomes the curve of the function defined on $[0\,;L]$ by $f_L(x)=\dfrac{12x^2}{L^2}-\dfrac{8x^3}{L^3}$. Check that this join has neither a break nor a corner.
   d. Show that the greatest value of $\left|f_L''(x)\right|$ on $[0\,;L]$ is $\dfrac{24}{L^2}$. Still with ~v=10~, what length ~L~, rounded up to the next metre, is needed for the lateral acceleration never to exceed ~1~ m/s² in absolute value?
4. Removing the jolt. We return to the length ~40~. We replace ~f~ by the function ~g~ defined on $[0\,;40]$ by $g(x)=4\left(10s^3-15s^4+6s^5\right)$, where $s=\dfrac{x}{40}$.
   a. Show that $g'(x)=3s^2(1-s)^2$, then that ~g~ satisfies the four conditions of question 1) a).
   b. Show that $g''(x)=\dfrac{3}{20}s(1-s)(1-2s)$. Has the jolt disappeared? Where is the point of inflection of the curve of ~g~?
   c. Study on $[0\,;1]$ the variations of the function ~q~ defined by ~q(s)=s-3s^2+2s^3~. Deduce the greatest value of $\left|g''(x)\right|$ on $[0\,;40]$. Compare it with that of $\left|f''(x)\right|$ and conclude.
