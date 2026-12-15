Consider the sequence ~(u_n)~ defined by ~u_0=0~ and, for every natural number ~n~, ~u_{n+1}=sqrt(2+u_n)~.

Let ~f~ be the function defined on $[-2\,;+\infty[$ by ~f(x)=sqrt(2+x)~, so that ~u_{n+1}=f(u_n)~. We assume that ~f~ is continuous on $[-2\,;+\infty[$.

The graph below shows the curve ~C_f~ of ~f~ and the line ~d~ with equation ~y=x~.

```courbe
x: -0.25 ; 2.5
y: -0.25 ; 2.5
grille: 0.5 ; 0.5
taille: grande
f(x) = sqrt(2+x)   bleu   nom=C_f
d(x) = x   noir   nom=d
description: Curve of the square root of 2 + x, increasing, and the line with equation y = x; they meet at the point (2 ; 2).
```

1. Study the function ~f~ on $[0\,;2]$.
   a. Explain why ~f~ is increasing on $[0\,;2]$.
   b. Work out ~f(0)~ and ~f(2)~. Deduce that, for every ~x~ in $[0\,;2]$, ~f(x)~ belongs to $[0\,;2]$.
2. On the graph, construct the terms ~u_0~, ~u_1~, ~u_2~ and ~u_3~ on the x-axis, without calculating them, using the curve ~C_f~ and the line ~d~. What can you conjecture about whether the sequence ~(u_n)~ increases or decreases, and about its limit?
3. Prove by induction that, for every natural number ~n~: ~0<=u_n<=u_{n+1}<=2~.
4. Limit of the sequence.
   a. Deduce that the sequence ~(u_n)~ converges. Let $\ell$ be its limit; explain why $\ell$ belongs to $[0\,;2]$.
   b. Using the continuity of ~f~, explain why $\ell=f(\ell)$.
   c. Solve this equation and deduce the value of $\ell$.
